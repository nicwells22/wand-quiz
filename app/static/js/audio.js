/* Whispering Wands - optional audio layer.
 *
 * Design rules (see wand_discovery_design_document.md, section 14):
 *   - Sound enriches the "best" experience but is NEVER required.
 *   - No autoplay before a user gesture; the first "Begin" click unlocks audio.
 *   - A discreet mute control is always available and its state is remembered.
 *   - If a file is missing, blocked, or fails, everything stays silent + usable.
 *
 * Public API (all no-ops until unlocked, all safe to call blindly):
 *   WandAudio.unlock()          - call on the first user gesture (e.g. "Begin")
 *   WandAudio.play(name)        - play a one-shot cue by name (see MANIFEST)
 *   WandAudio.startAmbience()   - begin the looping atmosphere
 *   WandAudio.stopAmbience()    - stop the looping atmosphere
 *   WandAudio.toggle()          - flip mute
 *   WandAudio.isMuted()         - boolean
 */
window.WandAudio = (function () {
  "use strict";

  const BASE = "/static/audio/";

  // The set of sounds the experience will look for. Drop matching files into
  // app/static/audio/ using these exact names. Missing files simply stay silent.
  const MANIFEST = {
    "page-turn": { file: "page-turn.mp3", volume: 0.5 },
    ink: { file: "ink.mp3", volume: 0.4 },
    chime: { file: "chime.mp3", volume: 0.5 },
    send: { file: "send.mp3", volume: 0.5 },
    ambience: { file: "ambience.mp3", volume: 0.16, loop: true },
  };

  const MUTE_KEY = "ww-audio-muted";
  const UNLOCK_KEY = "ww-audio-unlocked"; // per-session, lets /complete resume

  let unlocked = false;
  let muted = false;
  try {
    muted = localStorage.getItem(MUTE_KEY) === "1";
  } catch (e) {}

  const cache = {}; // name -> template HTMLAudioElement
  let ambienceEl = null;
  let btn = null;

  function load(name) {
    const spec = MANIFEST[name];
    if (!spec) return null;
    if (!cache[name]) {
      const a = new Audio(BASE + spec.file);
      a.preload = "auto";
      a.volume = spec.volume == null ? 0.5 : spec.volume;
      if (spec.loop) a.loop = true;
      // Missing/failed files must never throw or log noisily.
      a.addEventListener("error", function () {}, { once: true });
      cache[name] = a;
    }
    return cache[name];
  }

  function unlock() {
    if (unlocked) return;
    unlocked = true;
    try {
      sessionStorage.setItem(UNLOCK_KEY, "1");
    } catch (e) {}
    // Warm up the files so the first cue plays without delay.
    Object.keys(MANIFEST).forEach(load);
  }

  function play(name) {
    if (muted || !unlocked) return;
    const spec = MANIFEST[name];
    if (!spec || spec.loop) return; // loops go through the ambience controls
    const tmpl = load(name);
    if (!tmpl) return;
    try {
      const node = tmpl.cloneNode(true); // allow overlapping one-shots
      node.volume = spec.volume == null ? 0.5 : spec.volume;
      const p = node.play();
      if (p && p.catch) p.catch(function () {});
    } catch (e) {}
  }

  function startAmbience() {
    if (muted || !unlocked) return;
    ambienceEl = load("ambience");
    if (!ambienceEl) return;
    try {
      const p = ambienceEl.play();
      if (p && p.catch) p.catch(function () {});
    } catch (e) {}
  }

  function stopAmbience() {
    if (!ambienceEl) return;
    try {
      ambienceEl.pause();
    } catch (e) {}
  }

  function setMuted(next) {
    muted = !!next;
    try {
      localStorage.setItem(MUTE_KEY, muted ? "1" : "0");
    } catch (e) {}
    if (muted) stopAmbience();
    else if (unlocked) startAmbience();
    updateButton();
  }

  function toggle() {
    // A click on the control is itself a valid gesture to unlock audio.
    unlock();
    setMuted(!muted);
  }

  // ---- Discreet mute control ---------------------------------------------
  const ICON_ON =
    '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">' +
    '<path fill="currentColor" d="M4 9v6h4l5 5V4L8 9H4z"/>' +
    '<path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M16.5 8.5a5 5 0 0 1 0 7M18.8 6.2a8 8 0 0 1 0 11.6"/>' +
    "</svg>";
  const ICON_OFF =
    '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">' +
    '<path fill="currentColor" d="M4 9v6h4l5 5V4L8 9H4z"/>' +
    '<path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" d="M16.5 9.5l5 5M21.5 9.5l-5 5"/>' +
    "</svg>";

  function updateButton() {
    if (!btn) return;
    btn.dataset.muted = muted ? "1" : "0";
    btn.setAttribute("aria-pressed", (!muted).toString());
    btn.setAttribute("aria-label", muted ? "Turn sound on" : "Turn sound off");
    btn.title = muted ? "Sound off" : "Sound on";
    btn.innerHTML = muted ? ICON_OFF : ICON_ON;
  }

  function mountButton() {
    // The admin area has no soundscape; skip the control there.
    if (location.pathname.indexOf("/admin") === 0) return;
    btn = document.createElement("button");
    btn.type = "button";
    btn.className = "audio-toggle";
    btn.addEventListener("click", toggle);
    document.body.appendChild(btn);
    updateButton();
  }

  function onReady() {
    mountButton();
    // If the visitor already unlocked audio earlier this session (e.g. during
    // the quiz) and then landed on /complete, try to resume the atmosphere.
    let wasUnlocked = false;
    try {
      wasUnlocked = sessionStorage.getItem(UNLOCK_KEY) === "1";
    } catch (e) {}
    if (wasUnlocked) {
      unlocked = true;
      if (!muted) startAmbience();
    }
    // A page can request a one-off cue on load via <body data-audio="chime">.
    const cue = document.body && document.body.getAttribute("data-audio");
    if (cue && unlocked && !muted) play(cue);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", onReady);
  } else {
    onReady();
  }

  return {
    unlock: unlock,
    play: play,
    startAmbience: startAmbience,
    stopAmbience: stopAmbience,
    setMuted: setMuted,
    toggle: toggle,
    isMuted: function () {
      return muted;
    },
  };
})();
