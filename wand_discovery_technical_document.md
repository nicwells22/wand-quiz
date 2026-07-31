# Wand Discovery Experience — Technical Document

## 1. Purpose

This document defines the technical architecture and implementation boundaries for the wand discovery web experience.

The goal is to maintain a **simple, maintainable application architecture** while allowing a sophisticated, highly animated, audio-enhanced browser experience.

The guiding philosophy is:

> **Simple technology, sophisticated experience.**

The technology should remain invisible to the visitor.

---

## 2. Technical Architecture

Recommended stack:

- **Python**
- **FastAPI**
- **Jinja2 / server-rendered HTML templates**
- **Custom CSS**
- **Vanilla JavaScript**
- Static image/illustration assets
- Static audio assets

The application should **not** require a frontend framework or frontend server.

Recommended high-level structure:

```text
FastAPI
│
├── Routes
├── Quiz logic
├── Result logic
├── Order/fulfillment logic
└── HTML templates
        │
        ├── CSS
        ├── Vanilla JavaScript
        └── Static assets
                ├── illustrations
                ├── wand images
                ├── audio
                └── fonts
```

---

## 3. Framework Strategy

### Backend

Use FastAPI for:

- HTTP routing
- Server-side application logic
- Quiz/result computation
- User/session state as appropriate
- Order/fulfillment submission
- Rendering HTML templates
- Data validation
- Any future persistence

### Frontend

Use:

- HTML for semantic structure
- CSS for visual design and animation
- Vanilla JavaScript for state, interaction, audio, and animation orchestration

Do **not** introduce React, Vue, Next.js, or another frontend framework unless a later requirement genuinely justifies it.

Do not introduce a frontend server/build system unless the project develops a concrete need for one.

---

## 4. Responsibility Boundaries

### HTML

HTML owns:

- Semantic structure
- Content containers
- Buttons
- Form inputs
- Question/answer markup
- Accessibility structure
- Basic page hierarchy

HTML should remain understandable and relatively free of behavioral logic.

### CSS

CSS should perform the majority of visual work.

CSS owns:

- Layout
- Typography
- Colors
- Paper texture
- Decorative elements
- Responsive behavior
- Hover states
- Focus states
- Answer selection appearance
- Opacity transitions
- Ink-style reveals
- Illustration movement
- Ambient animation
- Page-turn visual effects
- Reduced-motion behavior

JavaScript should generally manipulate **classes/state**, rather than manually setting large numbers of style properties.

### JavaScript

JavaScript is the **experience conductor**.

It owns:

- Quiz state in the browser
- Current question
- Selected answers
- Transition sequencing
- Audio initialization
- Audio playback
- Page-turn timing
- Writing/reveal orchestration
- Wand reveal choreography
- Touch interaction
- UI state changes

JavaScript should describe **what is happening**, while CSS determines **how it looks**.

### FastAPI

FastAPI owns:

- Routing
- User data
- Quiz data and/or quiz configuration
- Scoring/result logic
- Wand assignment logic
- Order/fulfillment data
- Contact information
- Server-side validation
- Persistence when needed

FastAPI should not control visual animation timing.

For example, FastAPI should not know:

> "Fade the wand name in 1.2 seconds after the illustration."

That is browser responsibility.

---

## 5. Recommended Routes

A conceptual route structure is:

```text
/
    Landing page

/start
    Name + mailing address entry

/quiz
    Quiz experience (Q1–Q7 plus one final question)

/complete
    Closing / anticipation page (POSTs answers, shows no result)

    (Admin, protected)
/admin
    List of submissions
/admin/letter/{id}
    Generated, print-ready letter for a submission
/admin/reference
    Print-ready reference / cheat sheet of all attribute meanings
```

Note the deliberate absence of any `/result`, `/reveal`, or `/order` route: the wand is never shown to the visitor, and payment is handled off-site. Wand computation happens on submission and its output is a **mailed letter**, produced on the admin side for the organizer to print.

Submissions are stored in a private **Google Sheet** (see Section 20), which the organizer can also open directly. `/admin` may therefore be minimal or omitted in favor of the Sheet itself, while `/admin/letter/{id}` and `/admin/reference` still render the print-ready outputs.

The exact routing can change during implementation.

---

## 6. Quiz Experience Architecture

The quiz should behave as **one continuous browser experience**.

Avoid making each question a conventional page navigation such as:

```text
/quiz/1
/quiz/2
/quiz/3
/quiz/4
```

unless there is a later technical reason to do so.

Instead:

- `/quiz` loads the experience
- JavaScript manages question transitions
- Question data is loaded/rendered as needed
- CSS handles the visual transitions
- JavaScript coordinates timing and state

This supports the storybook/page-turn metaphor.

Because the final question depends on the earlier answers, the app must resolve routing after Q7 — either by asking the server for the next question or by computing the route client-side for display only. Regardless, the server independently recomputes all scoring and attributes on final submission and never trusts client-provided results (see Section 7A).

Server-side persistence may still occur at appropriate checkpoints.

---

## 7. Quiz as Data

Questions should not be hard-coded directly into HTML.

The quiz should be represented as structured data. The content is now defined (see `the_wand_quiz.md`) and consists of:

- **Two opening prompts**: name and mailing address
- **Seven core questions** (Q1–Q7) answered by everyone
- **One final question**, chosen automatically from a pool (Q8–Q13, with Q13 as the fallback), which determines the wand's **wood type**

A conceptual model:

```text
Question
    id
    chapter
    prompt_type        (choice | text)   # name/address are text prompts
    question_text
    answers[]
        id
        text
        scoring_values   # e.g. {"F": 1}; empty for wood/length answers
        illustration (optional)

FinalQuestion (Q8–Q13)
    id
    wood_options[]      # answer -> wood type

RoutingRule
    top_two_categories -> final_question_id
```

`scoring_values` maps an answer to one or more of the six scoring categories: **F (Flex), R (Rigid), I (Intense), P (Peace), A (Ambition), E (Empathy)**. Q7's answers instead carry a **length** value, and the final question's answers carry a **wood** value.

The quiz engine should remain independent of the specific question content so wording can change without rewriting the engine.

---

## 7A. Scoring and Wand Assignment Logic

The four wand attributes are derived deterministically. This logic must live server-side (it must not be trusted from the client) and mirrors `the_wand_quiz.md`.

**Step 1 — Category scores (from Q1–Q6).**
Each of Q1–Q6 maps its chosen answer to one or more of six categories (F, R, I, P, A, E), adding 1 point each. Sum the points per category.

**Step 2 — Length (from Q7).**
- A -> 11–12 inches
- B -> 10–11 inches
- C -> 9–10 inches

**Step 3 — Final question routing (from the top two categories).**
Take the two highest-scoring categories:
- I & A -> Q8
- F & E -> Q9
- R & I -> Q10
- E & P -> Q11
- A & F -> Q12
- Any tie, or a combination not listed -> Q13

**Step 4 — Wood (from the final question's answer).**
The answer to the selected final question (Q8–Q13) maps directly to a wood type per the lists in the quiz.

**Step 5 — Core (from the single highest category).**
- F or R -> Phoenix Feather
- I -> Dragon Heartstring
- P -> Unicorn Hair
- A -> Kelpie Hair
- E -> Horned Serpent Horn
- Tie -> Runespoor Fang

**Step 6 — Flexibility (from the single highest category).**
- F -> Very Flexible
- P -> Flexible
- E -> Slightly Flexible
- A -> Stiff
- R -> Rigid / Very Stiff
- I -> Brittle
- Tie -> Whippy / Springy

The tie-breaking rules for "highest category" (Steps 5–6) and "top two" (Step 3) should be defined explicitly in one place and reused, so results are reproducible.

The descriptive **meanings** for each length, core, wood, and flexibility value are authored content owned by the organizer and stored as data, so the generated letter and reference sheet can include them without code changes.

---

## 8. Quiz State

The browser needs to maintain state such as:

```text
current_question
answers_selected
current_chapter
transition_state
audio_state
```

Server-side state may also be maintained as needed.

Potentially useful conceptual states include:

```text
landing
name_address_entry
question_entering
question_active
answer_selected
page_turning
chapter_transition
final_transition
sending
closing
```

The exact implementation can use classes, state objects, or a small state machine.

Avoid introducing a full state-management library unless complexity genuinely requires it.

---

## 9. Animation Architecture

Use a small vocabulary of CSS states/classes.

Conceptual examples:

```text
.page
.page--entering
.page--active
.page--leaving

.question
.question--writing
.question--visible

.answer
.answer--selected

.closing
.closing--begin
.closing--settling
.closing--complete
```

JavaScript should generally add/remove state classes.

CSS should define the actual visual animation.

This keeps the presentation layer maintainable.

---

## 10. Animation Responsibilities

### Question entrance

JavaScript:

1. Loads/sets question
2. Applies writing state
3. Starts the appropriate audio
4. Changes state after timing completes

CSS:

- Performs the visual ink/writing reveal

### Answer selection

JavaScript:

1. Detects selection
2. Locks further choices
3. Records answer
4. Plays selection sound
5. Waits for the intended pause
6. Starts page transition

CSS:

- Shows selected-state styling
- Performs visual transition

### Page transition

JavaScript coordinates:

```text
answer selected
    ↓
selection response
    ↓
pause
    ↓
page leaves
    ↓
next page becomes available
    ↓
question writes
```

CSS performs the actual visual page-turn effect.

---

## 11. Letter Generation Architecture

There is no on-screen wand reveal. Instead, submitting the quiz produces a **personalized, print-ready letter** for the organizer to mail with the physical wand.

Server-side flow:

```text
Quiz submitted (name, address, Q1–Q7 + final answer)
    ↓
Compute category scores, length, wood, core, flexibility (Section 7A)
    ↓
Persist the submission + computed attributes
    ↓
Render a letter template, filling in:
        recipient name + address
        length, wood, flexibility, core
        the authored "meaning" text for each attribute
    ↓
Render the letter to PDF and save it to Google Drive (see Section 20)
    ↓
Letter is available on the admin side to view / print, and as a PDF in Drive
```

The visitor, meanwhile, is sent to the closing/anticipation page and shown **no result**.

The letter template should follow the format in `the_wand_quiz.md` (Whispering Wands letterhead, tagline "Crafted by Hand, Chosen by Magic," greeting, the four attributes, and their meanings).

### Reference / cheat sheet

A **reference sheet** (confirmed required) listing every possible length, wood, core, and flexibility with its meaning should be generated from the same attribute data. It is a print artifact, not a visitor-facing page.

### Gift orders

If a wand is purchased as a gift, the organizer needs a **blank letter** (for the recipient to fill in) plus the reference sheet. The letter generator should support producing a blank version.

Timing and template details should be adjustable without rewriting the scoring logic.

---

## 12. Audio Architecture

Audio is an intended part of the best experience but is **never a functional dependency**.

Potential asset structure:

```text
audio/
    page-turn.mp3
    ink-write.mp3
    selection.mp3
    chapter.mp3
    reveal-start.mp3
    reveal-complete.mp3
```

Actual files and formats may differ.

A small JavaScript audio manager should handle:

- Initialization
- Loading
- Playback
- Volume
- Muting
- Errors
- Audio availability

### Audio activation

Browsers may prevent autoplay.

The first explicit user interaction, such as clicking **Begin/Open the Book**, should be used to initialize the audio context/playback capability.

Do not depend on autoplay before interaction.

### Audio failure behavior

If audio cannot play:

- Do not show an error that disrupts the experience
- Continue the visual experience
- Do not block quiz progression
- Do not require the user to troubleshoot audio

The visual experience must stand independently.

### Sound control

Provide a discreet sound control.

It should not dominate the visual experience.

No large game-like sound UI.

---

## 13. Asset Architecture

Assets should be organized separately from application logic.

Conceptual structure:

```text
static/
    css/
        main.css
    js/
        experience.js
        audio.js
    images/
        illustrations/
        wands/
        decorative/
    audio/
    fonts/
```

Actual organization may be adjusted as implementation begins.

---

## 14. Wand Data (Not Displayed to the Visitor)

The wand a visitor is matched to is **never displayed in the browser**, so the frontend never depends on wand photography or illustration of the specific result.

The wand is instead a computed record used only by the letter/reference generator:

```text
wand (computed per submission)
    length
    wood
    core
    flexibility
    meanings   # authored text for each attribute
```

Optional photography/illustration of physical wands, if ever added, would only be used in offline/print materials — never revealed on the visitor's screen.

---

## 15. Responsive Architecture

The site must be responsive from the beginning.

Design targets include:

- Narrow mobile phones
- Large mobile phones
- Tablets
- Standard desktops
- Large/wide desktops

Mobile is not a secondary adaptation.

The layout should be designed around:

> **The viewport as a storybook page.**

### CSS responsive strategy

Prefer:

- Fluid sizing
- CSS `clamp()`
- Flexible layout systems
- Relative units
- Responsive spacing
- Dynamic viewport units where appropriate

Avoid excessive breakpoint-specific hardcoding.

### Mobile viewport

Use `100dvh` or related modern viewport units where appropriate.

Do not force every page to have a rigid viewport height.

Content must be allowed to scroll naturally if required.

### Safe areas

Account for:

- `env(safe-area-inset-top)`
- `env(safe-area-inset-right)`
- `env(safe-area-inset-bottom)`
- `env(safe-area-inset-left)`

when appropriate.

---

## 16. Mobile Interaction Requirements

Hover cannot be required for any interaction.

All important interactions must work through:

- Tap
- Press
- Keyboard
- Assistive technology

The visual answer text can remain elegant and minimal while its interactive area is substantially larger.

---

## 17. Reduced Motion

Support:

```text
prefers-reduced-motion
```

Reduced-motion behavior should:

- Minimize page-turn animation
- Remove continuous ambient animation
- Reduce or eliminate long writing animations
- Preserve the content and interaction
- Avoid disorienting transitions

The experience remains complete without motion.

---

## 18. Accessibility Architecture

Use semantic HTML and accessible controls from the start.

Requirements:

- Proper heading hierarchy
- Semantic buttons
- Accessible form labels
- Keyboard navigation
- Visible keyboard focus
- Screen-reader-friendly question/answer relationships
- Sufficient contrast
- Adequate touch target sizes
- Audio not required
- Reduced-motion support

Do not make the storybook visual treatment dependent on inaccessible custom controls.

---

## 19. Forms and Fulfillment

All user-provided information is collected **once, at the beginning**, before the questions, because the wand is a mailed surprise and there is no later checkout.

Collect:

- Recipient name (appears on the letter)
- Mailing address: street address, city, state, ZIP

There is **no** payment, "claim," pricing, or order step in the app — donations and shipping fees are arranged off-site (Venmo / direct message with the organizer, per the flyer).

The name/address screen should feel like part of the story, not a shipping form, while still capturing clean, structured fields.

Server-side validation should be performed regardless of client-side validation. On submission, the server also computes and stores the wand attributes and makes the generated letter available to the organizer.

---

## 20. Security / Data Handling

Even though the site is small, treat submitted user data as real data.

At minimum:

- Validate all submitted fields server-side
- Do not trust client-side quiz results for fulfillment decisions
- Sanitize/escape user-provided content when rendering
- Use secure session/state mechanisms where applicable
- Use HTTPS in production
- Avoid exposing unnecessary personal data to the browser
- Keep secrets/configuration out of source code
- Store only the information actually required for fulfillment
- Protect the admin/submissions area (letters, addresses) behind authentication

### Storage: Google Sheet

The chosen persistence mechanism is a **private Google Sheet**. Each quiz submission becomes one row; the organizer can open the Sheet directly to see and manage orders, so the Sheet effectively *is* the submissions list.

**Access model**

- Use a Google **service account** (its own JSON key) to talk to the Google Sheets API.
- Share the target Sheet with the service account's email address (Editor).
- The service-account key is a secret: load it from an environment variable / secret store, never commit it to source.

**Suggested library**

- `gspread` (plus `google-auth`) is the simplest way to append rows and read the Sheet from FastAPI.

**Suggested row / column layout**

```text
timestamp | name | street | city | state | zip |
q1 | q2 | q3 | q4 | q5 | q6 | q7 | final_question_id | final_answer |
length | wood | core | flexibility | letter_status | letter_pdf
```

Store the raw answers alongside the computed attributes so results can be re-derived or audited.

### Letter PDFs: Google Drive

In addition to the row written to the Sheet, each submission's **letter is rendered to a PDF and saved to a Google Drive folder**, so the organizer has ready-to-print files that can be batch-printed and mailed with the wands.

**Flow**

```text
Submission computed (Section 7A)
    ↓
Append row to Google Sheet
    ↓
Render the letter template to PDF
    ↓
Upload the PDF to a shared Google Drive folder
    ↓
Write the resulting Drive file link back into the submission's row (e.g., a "letter_pdf" column)
```

**How to produce the PDF**

- Render the same `letter.html` template used on the admin side, then convert HTML → PDF server-side (e.g., WeasyPrint or a headless-Chromium tool such as Playwright).
- Upload via the Google Drive API using the **same service account** as the Sheet (share the target Drive folder with the service account, Editor).

**File organization**

- Use a clear, sortable file name, e.g., `YYYY-MM-DD_LastName_FirstName_submissionID.pdf`.
- Keep all letter PDFs in one shared Drive folder (or per-batch subfolders) so they are easy to find, print, and archive.
- Store the Drive file ID / link in the Sheet row so the letter and its record stay linked.

**Failure handling**

- Treat the Sheet row as the source of truth. If PDF rendering or the Drive upload fails, still record the submission and allow the organizer to regenerate the letter later from `/admin/letter/{id}` — never lose the order.

**Keep it swappable**

Wrap all persistence behind a small storage interface (e.g., `append_submission()`, `get_submission(id)`, `list_submissions()`, `save_letter_pdf()`). Google Sheets + Google Drive is one implementation; this makes it easy to move to SQLite/Postgres and local/S3 file storage later without touching quiz or letter logic.

**Operational notes / limits**

- The Sheets API is slower than a real database and has per-minute quotas — fine at fundraiser volume, not for high traffic.
- Simultaneous submissions can race on row order; acceptable at this scale, but do not rely on row index as a stable ID (prefer a generated submission ID column if you need stable references, e.g., for `/admin/letter/{id}`).
- If the Sheets API is briefly unavailable, fail gracefully and do not lose a submission silently (e.g., log/queue and surface an error to the organizer, not the visitor).

---

## 21. Testing Requirements

The prototype should be tested on actual devices, not only desktop browser emulation.

Test at minimum:

- Narrow iPhone-sized viewport
- Large phone
- Android-sized viewport
- Tablet
- Desktop
- Wide desktop

Also test:

- Long names
- Long questions
- Long answers
- Very small screens
- Large text/accessibility settings
- Keyboard navigation
- Screen reader behavior where practical
- Reduced motion
- Audio unavailable
- Audio muted
- Slow asset loading
- Generated letter for edge-case scores (ties, unlisted top-two combos)
- Google Sheets write failure / API unavailable (submission not lost silently)
- Letter PDF rendering + Google Drive upload failure (submission still recorded, letter regenerable)
- Generated letter PDF renders correctly for long names/addresses and every attribute
- Landscape orientation

---

## 22. Performance Considerations

The experience is animation-heavy, so performance matters.

Priorities:

- Optimize image sizes
- Use appropriate image formats
- Avoid unnecessarily large audio files
- Lazy-load nonessential imagery when practical
- Avoid expensive continuous animation
- Prefer CSS transforms/opacity for animation
- Avoid unnecessary DOM manipulation
- Avoid blocking the main thread
- Keep JavaScript small and focused

The experience should feel smooth on mobile devices.

---

## 23. Dependency Philosophy

Start with as few dependencies as possible.

Initial target:

```text
FastAPI
Jinja2
HTML
CSS
Vanilla JavaScript
Static assets
gspread + google-auth   # Google Sheets storage (see Section 20)
google-api-python-client # Google Drive uploads (letter PDFs)
WeasyPrint (or Playwright) # HTML -> PDF rendering for letters
```

Do not add:

- React
- Vue
- Next.js
- Tailwind
- State-management frameworks
- Animation libraries
- Large UI component libraries

unless a specific problem makes them worthwhile.

---

## 24. Possible Future Animation Library

A dedicated animation library such as GSAP is **not part of the initial architecture**.

It may be considered later if native CSS + JavaScript cannot produce the desired quality for:

- Page turns
- Complex reveal choreography
- Timeline synchronization

The default approach remains native CSS + vanilla JavaScript.

---

## 25. Suggested Project Structure

A reasonable initial structure:

```text
wand-experience/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── quiz/
│   └── templates/
│       ├── base.html
│       ├── landing.html
│       ├── name.html
│       ├── quiz.html
│       ├── complete.html      # closing / anticipation
│       ├── letter.html        # print-ready letter (admin)
│       ├── reference.html     # print-ready reference / cheat sheet (admin)
│       └── admin.html         # submissions list
│
├── static/
│   ├── css/
│   │   ├── main.css
│   │   ├── typography.css
│   │   ├── storybook.css
│   │   └── animations.css
│   │
│   ├── js/
│   │   ├── experience.js
│   │   └── audio.js
│   │
│   ├── images/
│   │   ├── illustrations/
│   │   ├── wands/
│   │   └── decorative/
│   │
│   ├── audio/
│   └── fonts/
│
├── tests/
│
├── requirements.txt
└── README.md
```

This is a starting point, not a rigid requirement.

---

## 26. Initial Implementation Strategy

Do not build the entire application at once.

Build vertically through the experience.

### Phase 1 — Visual foundation

Implement:

- Warm paper background
- Typography
- Core colors
- Basic decorative system
- Responsive page structure

### Phase 2 — Landing page

Implement:

- Landing composition
- Title
- Begin/Open the Book interaction
- Initial sound activation
- First page transition

### Phase 3 — Name & address page

Implement:

- Storybook name + mailing address entry
- Structured, validated fields (name, street, city, state, ZIP)
- Transition into quiz

### Phase 4 — One question

Implement only one real question with:

- Question writing
- Typographic answers
- Hover/touch response
- Selection
- Sound
- Page turn

This is the most important prototype milestone.

### Phase 5 — Quiz engine

Once the one-question experience feels excellent:

- Make questions data-driven
- Add Q1–Q7
- Add chapters
- Add answer tracking
- Add category scoring and the top-two routing to the correct final question (Q8–Q13)
- Compute length, wood, core, and flexibility server-side (Section 7A)

### Phase 6 — Closing page + letter generation

Build the visitor closing/anticipation page (no result shown) and the server-side, print-ready letter that fills in the matched attributes and their meanings.

### Phase 7 — Storage, letters & reference sheet

Add:

- Google Sheets persistence behind a small storage interface (service account; append each submission as a row) — see Section 20
- Render each letter to PDF and upload it to a shared Google Drive folder; store the link back in the Sheet row
- Print-ready letter per submission (and a blank version for gifts)
- Print-ready reference / cheat sheet of all attribute meanings
- Server-side validation before writing to the Sheet

### Phase 8 — Thank-you

Implement final confirmation and return path.

### Phase 9 — Polish and testing

Test:

- Mobile
- Desktop
- Accessibility
- Audio
- Reduced motion
- Performance
- Missing assets
- Error states

---

## 27. Important Technical Principle

The visual design should not dictate unnecessary technical complexity.

The desired result is:

> **A sophisticated experience built on a simple application.**

FastAPI handles the application.

HTML provides structure.

CSS creates the world.

JavaScript conducts the experience.

Assets provide illustration and sound.

The browser does the rest.

---

## 28. Technical North Star

When making implementation decisions, prefer:

> **The simplest architecture that preserves the intended magical experience.**

Do not sacrifice the experience unnecessarily for technical simplicity.

But also do not introduce infrastructure merely because the design looks sophisticated.

The project should remain understandable, maintainable, and easy to modify as the final question flow and wand logic are developed.
