/* Whispering Wands — quiz experience conductor.
   JavaScript manages state + sequencing; CSS owns the look. */
(function () {
  "use strict";

  const data = JSON.parse(document.getElementById("quiz-data").textContent);
  const sceneEl = document.getElementById("scene");
  const progressEl = document.getElementById("progress");

  const state = {
    recipient: { name: "", street: "", city: "", state: "", zip: "" },
    answers: {}, // q1..q7, final_answer, final_question_id
    stepIndex: 0,
  };

  // The scored questions that decide which final question is asked. As soon as
  // they are all answered the final question is fetched in the background, so
  // the last hand-off feels identical to every other question.
  const SCORED_IDS = ["q1", "q2", "q3", "q4", "q5", "q6"];
  let finalRequest = null;

  // Ordered plan of the visible steps (10 total: name, address, q1-q7, final).
  const plan = [];
  plan.push({ type: "name" });
  plan.push({ type: "address" });
  data.coreQuestions.forEach((q) => plan.push({ type: "question", question: q }));
  plan.push({ type: "final" }); // resolved from server after core questions
  const TOTAL = plan.length;

  buildProgress();
  renderIntro();

  function buildProgress() {
    progressEl.innerHTML = "";
    for (let i = 0; i < TOTAL; i++) {
      const d = document.createElement("span");
      d.className = "dot";
      progressEl.appendChild(d);
    }
  }

  function updateProgress(activeIndex) {
    const dots = progressEl.querySelectorAll(".dot");
    dots.forEach((d, i) => {
      d.classList.toggle("done", i < activeIndex);
      d.classList.toggle("current", i === activeIndex);
    });
  }

  const audio = window.WandAudio || null;

  function transition(renderNext) {
    if (audio) audio.play("page-turn");
    sceneEl.classList.add("leaving");
    window.setTimeout(() => {
      renderNext();
      sceneEl.classList.remove("leaving");
      sceneEl.classList.add("entering");
      requestAnimationFrame(() => {
        window.setTimeout(() => sceneEl.classList.remove("entering"), 20);
      });
      animateIn();
      sceneEl.scrollIntoView({ behavior: "smooth", block: "center" });
    }, 460);
  }

  function animateIn() {
    sceneEl.querySelectorAll(".writein").forEach((el, i) => {
      el.style.animationDelay = i * 0.12 + "s";
      // restart animation
      el.classList.remove("in");
      // force reflow
      void el.offsetWidth;
      el.classList.add("in");
    });
  }

  function setScene(html, activeIndex) {
    sceneEl.innerHTML = html;
    if (typeof activeIndex === "number") updateProgress(activeIndex);
    animateIn();
  }

  // ---- Intro -------------------------------------------------------------
  function renderIntro() {
    const paras = data.intro.map((p) => `<p class="writein">${escapeHtml(p)}</p>`).join("");
    setScene(
      `<div class="center prose">
        <span class="mark writein" aria-hidden="true"></span>
        <p class="eyebrow writein">Welcome, witch or wizard</p>
        ${paras}
        <div class="actions"><button class="btn writein" id="begin">Begin your fitting</button></div>
      </div>`,
      -1
    );
    document.getElementById("begin").addEventListener("click", () => {
      if (audio) {
        audio.unlock();
        audio.startAmbience();
      }
      state.stepIndex = 0;
      transition(() => renderStep());
    });
  }

  // ---- Step router -------------------------------------------------------
  function renderStep() {
    const step = plan[state.stepIndex];
    if (step.type === "name") return renderName();
    if (step.type === "address") return renderAddress();
    if (step.type === "question") return renderQuestion(step.question);
  }

  function goNext() {
    state.stepIndex += 1;
    if (state.stepIndex >= TOTAL) return submit();
    const step = plan[state.stepIndex];
    // The final question is fetched from the server, but should read exactly
    // like any other question -- no separate "deciding" interstitial.
    if (step.type === "final") return loadFinal();
    transition(() => renderStep());
  }

  // ---- Name --------------------------------------------------------------
  function renderName() {
    setScene(
      `<div class="center">
        <p class="eyebrow writein">Before we begin</p>
        <h2 class="question-text writein">What shall we call you?</h2>
        <div class="field writein">
          <label for="name">Your name</label>
          <input id="name" type="text" autocomplete="name" value="${escapeAttr(state.recipient.name)}" />
          <div class="field-error" id="name-error"></div>
        </div>
        <div class="actions"><button class="btn writein" id="continue">Continue</button></div>
      </div>`,
      state.stepIndex
    );
    const input = document.getElementById("name");
    input.focus();
    const submitName = () => {
      const v = input.value.trim();
      if (!v) return showError("name-error", "Please tell us your name.");
      state.recipient.name = v;
      goNext();
    };
    document.getElementById("continue").addEventListener("click", submitName);
    input.addEventListener("keydown", (e) => { if (e.key === "Enter") submitName(); });
  }

  // ---- Address -----------------------------------------------------------
  function renderAddress() {
    const r = state.recipient;
    setScene(
      `<div class="center">
        <p class="eyebrow writein">${escapeHtml(r.name)},</p>
        <h2 class="question-text writein">Where shall the postal service deliver your wand?</h2>
        <div class="field writein">
          <label for="street">Street address</label>
          <input id="street" type="text" autocomplete="address-line1" value="${escapeAttr(r.street)}" />
        </div>
        <div class="field writein">
          <label for="city">City / town</label>
          <input id="city" type="text" autocomplete="address-level2" value="${escapeAttr(r.city)}" />
        </div>
        <div class="field-row writein">
          <div class="field">
            <label for="state">State</label>
            <input id="state" type="text" autocomplete="address-level1" value="${escapeAttr(r.state)}" />
          </div>
          <div class="field">
            <label for="zip">ZIP</label>
            <input id="zip" type="text" autocomplete="postal-code" value="${escapeAttr(r.zip)}" />
          </div>
        </div>
        <div class="field-error center" id="addr-error"></div>
        <div class="actions"><button class="btn writein" id="continue">Continue</button></div>
      </div>`,
      state.stepIndex
    );
    document.getElementById("street").focus();
    document.getElementById("continue").addEventListener("click", () => {
      const street = val("street"), city = val("city"), st = val("state"), zip = val("zip");
      if (!street || !city || !st || !zip) {
        return showError("addr-error", "Please complete your full mailing address.");
      }
      Object.assign(state.recipient, { street, city, state: st, zip });
      goNext();
    });
  }

  // ---- Question (core + final) ------------------------------------------
  function renderQuestion(q, isFinal) {
    const items = q.answers
      .map(
        (a) =>
          `<li><button class="answer writein" data-key="${a.key}">${escapeHtml(a.text)}</button></li>`
      )
      .join("");
    setScene(
      `<div>
        <p class="eyebrow center writein">${escapeHtml(q.chapter || "")}</p>
        <h2 class="question-text writein">${escapeHtml(q.text)}</h2>
        <ul class="answers">${items}</ul>
      </div>`,
      state.stepIndex
    );
    sceneEl.querySelectorAll(".answer").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (sceneEl.dataset.locked === "1") return;
        sceneEl.dataset.locked = "1";
        sceneEl.querySelectorAll(".answer").forEach((b) => (b.disabled = true));
        btn.classList.add("selected");
        if (audio) audio.play("ink");
        const key = btn.getAttribute("data-key");
        if (isFinal) {
          state.answers.final_answer = key;
        } else {
          state.answers[q.id] = key;
          maybeRequestFinal();
        }
        window.setTimeout(() => {
          sceneEl.dataset.locked = "";
          goNext();
        }, 650);
      });
    });
  }

  // ---- Final question ----------------------------------------------------
  // Requested in the background the moment Q1-Q6 are answered, so by the time
  // the visitor finishes the question before it the data is already in hand and
  // the step advances exactly like every other question.
  function maybeRequestFinal() {
    if (finalRequest) return;
    if (!SCORED_IDS.every((id) => state.answers[id])) return;
    const coreAnswers = {};
    SCORED_IDS.forEach((id) => (coreAnswers[id] = state.answers[id]));
    finalRequest = fetch("/api/next-question", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ answers: coreAnswers }),
    })
      .then((res) => res.json())
      .then((payload) => {
        if (payload.error) throw new Error(payload.error);
        return payload;
      });
  }

  function loadFinal() {
    maybeRequestFinal();
    finalRequest
      .then((payload) => {
        state.answers.final_question_id = payload.final_question_id;
        transition(() => renderQuestion(payload.question, true));
      })
      .catch(() => {
        finalRequest = null;
        setScene(
          `<div class="center prose">
            <p class="lede">Something interrupted the magic. Please try again.</p>
            <div class="actions"><button class="btn" id="retry">Retry</button></div>
          </div>`,
          state.stepIndex
        );
        document.getElementById("retry").addEventListener("click", () => loadFinal());
      });
  }

  // ---- Submit ------------------------------------------------------------
  function submit() {
    const startMs = Date.now();
    const MIN_SENDING_MS = 2000; // keep the sending message visible briefly
    if (audio) audio.play("send");
    setScene(
      `<div class="center prose">
        <span class="mark writein" aria-hidden="true"></span>
        <p class="lede writein">Sending your answers to the wandmakers...</p>
      </div>`,
      TOTAL
    );
    const body = {
      name: state.recipient.name,
      street: state.recipient.street,
      city: state.recipient.city,
      state: state.recipient.state,
      zip: state.recipient.zip,
      answers: state.answers,
    };
    fetch("/api/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    })
      .then((res) => res.json())
      .then((payload) => {
        if (payload.error) throw new Error(payload.error);
        const wait = Math.max(0, MIN_SENDING_MS - (Date.now() - startMs));
        window.setTimeout(() => {
          window.location.href = payload.redirect || "/complete";
        }, wait);
      })
      .catch(() => {
        setScene(
          `<div class="center prose">
            <p class="lede">We couldn't send your answers just now. Please try again.</p>
            <div class="actions"><button class="btn" id="retry">Try again</button></div>
          </div>`,
          TOTAL
        );
        document.getElementById("retry").addEventListener("click", () => submit());
      });
  }

  // ---- helpers -----------------------------------------------------------
  function val(id) { return document.getElementById(id).value.trim(); }
  function showError(id, msg) {
    const el = document.getElementById(id);
    if (el) el.textContent = msg;
  }
  function escapeHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function escapeAttr(s) { return escapeHtml(s); }
})();
