# Wand Discovery Experience — Design Document

## 1. Purpose

This document defines the design direction and experience principles for a small, highly polished web experience in which a visitor answers a sequence of questions that quietly determine a wand chosen for them.

The experience is part of the **Wizardry Wand Fundraiser** (raising money for band fees, supplies, and a school trip). The website does **not** sell wands, quote prices, or take payment. Donations and logistics are arranged separately: a supporter messages the organizer, donates (e.g., via Venmo), and is then given the quiz link.

Crucially, **the wand is never revealed on screen**. After answering, the visitor is told their wand is being chosen and will arrive by post. The program computes the wand's four attributes and generates a personalized letter that is printed and mailed **with the physical wand**. The true reveal is therefore a physical, real-world moment: the arrival of the parcel.

The online site exists to create the **anticipation of discovery**, not the discovery itself. It should not explain or promote fundraiser logistics; those are handled elsewhere (see the flyer).

In-world, the wandmaker is **Whispering Wands** — tagline *"Crafted by Hand, Chosen by Magic."* This name and tagline may appear in story copy and in the mailed letter.

The experience should feel:

> **Like a beautiful, handmade storybook that is quietly writing a story specifically for you.**

The design combines the restraint and polish of premium modern web design with the warmth, imperfection, and atmosphere of an illustrated storybook.

---

## 2. Experience Flow

1. Landing page
2. Begin experience
3. Provide name and mailing address (woven into the story)
4. Answer the quiz questions
5. Closing / sending page — their answers travel to the wandmakers
6. (No online result) The wand and a personalized letter arrive by post

The visitor can exit at any point.

The emotional progression is:

> **Curiosity → participation → immersion → mystery → anticipation**

The discovery itself is deliberately deferred to the physical arrival of the wand.

---

## 3. Design North Star

### Storybook magic, not franchise imitation

The experience should evoke **storybook magic** rather than imitate any particular fictional franchise.

Avoid relying on obvious fantasy clichés such as:

- Franchise-specific typography
- Familiar franchise symbols
- Lightning-bolt motifs
- Excessive parchment
- Generic wizard imagery
- Overly theatrical "magic" effects

Instead, create an original visual world using:

- Beautiful literary typography
- Hand-lettered or calligraphic details
- Warm paper
- Ink
- Botanical and natural motifs
- Subtle illustration
- Handmade imperfections
- Forest, burgundy, and antique-gold accents
- Quiet mystery
- Restrained animation
- Physical-feeling sound

The result should feel **original, intimate, handmade, and beautiful**.

---

## 4. Core Experience Principles

### 4.1 The visitor is not taking a quiz

The interface should not feel like a standard questionnaire.

Avoid emphasizing:

- "Question 3 of 10"
- Progress bars
- Completion percentages
- Gamification
- Points
- Streaks
- Correct/incorrect feedback
- Conventional form UI

The visitor should feel as though they are **discovering something**.

The questions should create curiosity:

> "Why are they asking me this?"

Eventually:

> "What is this leading toward?"

And finally:

> "Ah. So that's what all of those questions were for."

### 4.2 Savor each question

The quiz should prioritize immersion over efficiency.

Each question should have room to breathe. The visitor should be able to read, consider, choose, pause, experience the transition, and continue.

The interface should not rush from one question to the next.

### 4.3 Mystery over gamification

The experience should build suspense rather than reward progress.

The user should not understand exactly how their answers determine the wand — and the wand is never revealed on screen at all. The satisfaction of discovery is intentionally saved for the moment the physical wand and its letter arrive by post.

### 4.4 The magic happens in transitions

The design should not depend on constant visual effects.

Avoid:

- Excessive sparkles
- Floating particles everywhere
- Glowing buttons
- Bouncing UI
- Aggressive scaling
- Game-like effects

Instead, the world itself should seem to respond:

- Words appear as though written by hand
- Ink responds to choices
- Pages turn
- Illustrations subtly emerge
- Sound corresponds to physical actions
- The final reveal is deliberate

Guiding principle:

> **Animation should feel like something happening in the story world, never like an interface showing off.**

---

## 5. The Book Metaphor

The experience uses a **storybook metaphor**, but should not literally simulate a physical book.

The browser viewport becomes the "page."

The site should feel like a beautifully designed storybook page without presenting a fake book with:

- A permanent book border
- A literal two-page spread
- Fake page corners
- Heavy parchment effects
- Excessive 3D book simulation

The metaphor is suggested through:

- Warm paper
- Generous margins
- Typography
- Decorative elements
- Chapter headings
- Illustrations
- Page-turn transitions
- Ink/writing animations
- Sound

### Desktop

Desktop should provide a spacious, editorial composition with generous empty space.

### Mobile

The phone itself becomes the storybook page.

Mobile should not be a shrunken desktop version or a two-page book.

---

## 6. Typography

Typography should have three distinct voices.

### 6.1 Story / display voice

A distinctive:

- Hand-lettered
- Calligraphic
- Slightly irregular
- Human-feeling

typeface or lettering treatment.

Use it for:

- Major titles
- Special moments
- Wand reveal
- Select chapter elements

It should feel special because it is used sparingly.

It must not look like a generic "Harry Potter" or fantasy font.

### 6.2 Reading voice

A beautiful literary serif should handle:

- Questions
- Descriptions
- Supporting copy
- Longer text

It should be highly readable while maintaining a classic storybook feeling.

### 6.3 Utility voice

A restrained sans-serif should handle:

- Buttons
- Small labels
- Order/fulfillment information
- Functional UI
- Supporting controls

This prevents the entire experience from becoming overly decorative.

---

## 7. Color System

The primary color direction is **Warm Storybook**.

The visual world should resemble:

> **A beautifully illustrated book sitting on a wooden desk.**

The palette should be muted and natural rather than bright fantasy colors.

Core color families:

- Warm ivory / paper — primary background
- Ink brown — primary text instead of harsh black
- Muted forest green — major accent
- Deep burgundy — secondary accent
- Antique gold / ochre — rare highlight
- Natural wood tones — especially around wand imagery

The palette should generally follow:

> **paper → ink → forest → wine → aged gold**

The primary experience should remain light and warm.

Dark pages may be used selectively for a dramatic moment, but the site should not primarily use dark fantasy styling.

---

## 8. Imagery and Illustration

Imagery should create **the world around the wand** rather than constantly showing the wand itself.

Preferred visual sources:

1. Custom illustrations
2. Carefully selected appropriately licensed/public-domain historical illustrations
3. Purpose-created artwork

Avoid generic stock imagery.

Potential motifs include:

- Botanical drawings
- Constellations
- Keys
- Moths
- Birds
- Forest elements
- Trees
- Moon imagery
- Small natural-history illustrations
- Hand-drawn symbols
- Decorative marginalia
- Maps or diagram fragments
- Wax-seal-like marks

Illustration should establish a coherent visual language.

For example, illustrations could share an old naturalist field-journal aesthetic with ink lines and occasional watercolor washes.

### Wand imagery

Because the chosen wand is **never revealed online**, the site does not display the visitor's specific wand at all.

Wand-related imagery should therefore be used only atmospherically — generic, non-specific wand illustrations or motifs that set the mood without hinting at any particular result.

The site must **not depend on wand photography**, and must never show a photograph or name of the wand a visitor has been matched to. That surprise belongs to the mailed parcel and letter.

---

## 9. Layout and Composition

The overall layout should resemble an **illustrated storybook page**.

It should not literally look like a book.

A typical page may include:

1. Decorative mark
2. Chapter indicator
3. Chapter title
4. Question
5. Typographic answer choices
6. Optional illustration
7. Subtle decorative elements

Use generous whitespace.

The influence of premium modern websites should remain visible through:

- Strong hierarchy
- Clean composition
- Responsive spacing
- Excellent typography
- Visual restraint

The storybook aesthetic should be layered onto this strong modern foundation.

---

## 10. Chapters

The quiz should be organized conceptually into chapters rather than presenting conventional question numbering.

The underlying flow is now fixed: an opening that gathers the visitor's name and mailing address, seven core questions (Q1–Q7), and a single final question (one of Q8–Q13) chosen automatically based on the earlier answers. To the visitor this should still read as one continuous, ten-part story — not "10 questions." The chapters below are an illustrative grouping of that flow.

Potential structure:

- Chapter I — The Beginning
- Chapter II — The Things You Love
- Chapter III — The Path You Choose
- Chapter IV — What Lies Within
- Chapter V — The Wand

Chapter titles should create intrigue rather than explain the scoring system.

A normal question-to-question transition is relatively subtle.

A chapter transition can be more significant:

1. Page turns
2. Brief quiet/blank space
3. Chapter number appears
4. Chapter title appears
5. Optional illustration develops
6. New question begins writing

---

## 11. Quiz Interaction

### Answer presentation

Answer choices should be **large typographic options**, not cards.

Example:

> **The Forest**
>
> **The Sea**
>
> **The Mountain**

Avoid conventional card-based quiz UI.

This keeps the page literary and elegant.

### Answer behavior

On desktop, hovering over an answer may cause a subtle response:

- Ink becomes darker
- A delicate underline appears
- A small flourish emerges
- A tiny illustration appears
- Another restrained visual response

On mobile, hover must never be required.

Touch should produce an equivalent subtle response.

The clickable/touchable area should be generous even though the visible answer remains typographic.

The principle is:

> **The interface should respond, not perform.**

---

## 12. Motion and Animation

Motion is a core part of the experience.

The motion vocabulary consists primarily of:

- Writing
- Turning
- Ink
- Breathing

### 12.1 Writing

Questions and important text should appear as though written onto the page.

Avoid a conventional typewriter effect if possible.

Prefer a reveal that feels like ink being uncovered or written by an invisible hand.

The effect should be slow enough to feel intentional, approximately 1.5–2.5 seconds depending on text length.

### 12.2 Answer entrance

Answer choices may appear sequentially with a small delay between them.

Once they settle, they should remain mostly still.

### 12.3 Selection

Selecting an answer can produce a slightly stronger response:

- Darkening ink
- A subtle flourish
- A small mark
- A restrained sound

Then pause briefly before the page transition.

### 12.4 Page turn

The page transition should feel like a physical page turning, but should not be a cheesy 3D book animation.

Avoid making the browser visibly rotate around a book hinge.

Instead, the current page should visually move away while the next page emerges beneath it.

Use subtle paper depth/shadow if useful.

Approximate target duration:

- Desktop: 800–1,000ms
- Mobile: 600–800ms

These are starting points, not hard requirements.

### 12.5 Ambient movement

Use extremely subtle motion to make the world feel alive.

Potential examples:

- Slight movement in an illustrated leaf
- Tiny candle flicker
- Almost imperceptible background movement
- A small illustration shifting subtly
- A gold detail catching light

Avoid obvious or continuous visual activity.

### 12.6 Chapter transitions

Chapter transitions can be more elaborate than normal question transitions.

They should establish rhythm and make major sections feel meaningful.

---

## 13. The Sending (Closing Moment)

The closing moment is the emotional climax of the online experience — but it is a moment of **anticipation, not revelation**.

The wand itself is **never shown on screen**. The visitor's answers are gathered and "sent" to the wandmakers, who will choose the wand and send it by post.

It should not feel like:

> Quiz finished → result card

It should feel like:

> **The book has quietly decided something about you — and is keeping the secret until your wand arrives.**

The closing should deliberately break the established rhythm.

Possible sequence:

1. User answers the final question
2. Current page turns
3. New page is initially blank
4. Pause
5. A small ink mark or wax-seal-like mark appears
6. A line of hand-written text confirms their answers have been received
7. Copy reassures them their wand is being chosen and will travel to them by post
8. A quiet, satisfying final flourish settles the page

The closing should be slower and more deliberate than ordinary transitions.

Silence is an intentional part of the suspense.

The sensation should be: **something has been set in motion for you.** The reveal happens later, in the real world, when the parcel and its letter arrive.

---

## 14. Sound Design

Sound is part of the **intended best experience**, but must never be required for functionality.

The site should remain fully usable if:

- Audio is muted
- Browser blocks audio
- Audio files fail
- The user has no speakers
- The user disables sound

### Sound palette

**Paper**
- Page turns
- Subtle paper movement
- Page settling

**Ink**
- Pen/brush movement
- Very subtle writing sounds

**World**
- Extremely quiet atmospheric ambience
- Potentially environmental ambience matching the visual world

**Magic**
- Rare, restrained tonal sounds
- Soft chimes
- Subtle shimmer
- Mysterious rather than theatrical

**Reveal**
The reveal gets the most carefully composed audio sequence.

Sound should often mirror the physical metaphor:

> writing → ink sound  
> page turn → paper sound  
> magical event → subtle magical sound

### Audio activation

Do not attempt to force autoplay before user interaction.

The initial "Begin" action can initialize the audio experience.

The first click can therefore simultaneously:

- Start the story
- Enable sound
- Transition into the book

A discreet sound control should be available, without becoming prominent UI.

No large "SOUND ON" treatment is necessary.

---

## 15. Landing Page

The landing page should act like the **cover/opening page** of the experience.

It should not explain the fundraiser.

It should not describe the quiz in conventional terms.

It should not contain a traditional navigation bar.

It should create curiosity.

The conceptual hierarchy is:

1. Small magical mark
2. Main title
3. Very short invitation
4. Single primary action

Potential conceptual copy:

> **Your wand is waiting.**
>
> *Perhaps it has been waiting for you for some time.*
>
> **Begin**

or:

> **There is a wand meant for you.**
>
> **Discover it.**

Exact copy remains to be finalized.

The primary action may be phrased as:

> **Open the Book**

This is currently a preferred interaction metaphor.

### Landing animation

The landing page should initially be mostly still.

Potential sequence:

- Background settles
- Decorative mark appears
- Title is revealed
- Supporting text appears
- "Open the Book" becomes available

When clicked:

1. Selection sound
2. Audio begins
3. Page-turn transition
4. New page appears
5. Chapter/title appears
6. First question begins writing

---

## 16. Name and Address Entry

Both the visitor's **name** and their **mailing address** are collected, and both must remain inside the story rather than feeling like a shipping form.

They are collected **at the beginning**, before the questions, because the wand is mailed as a surprise and there is no later checkout step in which to gather them.

Instead of:

> Enter your name:
> Shipping address:

Prefer language such as:

> **Before we begin...**
>
> *What shall we call you?*
>
> *And where shall the postal service deliver your wand?*

The exact wording remains to be finalized.

The name personalizes the experience and the mailed letter. The mailing address is required so the physical wand and its letter can be sent. Address fields should map cleanly to what the letter needs: recipient name, street address, and city/state/ZIP.

---

## 17. Payment and Logistics (Handled Off-Site)

The website does **not** handle payment, pricing, or a "claim/checkout" step.

By the time a supporter reaches the quiz, they have already:

1. Messaged the organizer (via text or Facebook) to express interest
2. Donated (e.g., via Venmo)
3. Received the private quiz link

Because commitment and payment happen **before** the quiz, the experience must never:

- Show a price
- Ask the user to "buy" or "claim" a wand
- Present a checkout or order form
- Explain donation tiers, shipping fees, or fundraiser logistics

The only real-world data the site collects is the **name and mailing address** gathered up front (Section 16). Everything else about the transaction lives on the flyer and in the organizer's direct conversation with the supporter.

---

## 18. Closing / Thank-You Page

The closing page should remain visually consistent with the storybook experience while being simpler.

It should:

- Confirm that their answers have been received
- Reassure them that their wand is being chosen and will arrive by post
- Set a gentle expectation of anticipation rather than instant gratification

It must **not** display the chosen wand, its attributes, or any result — those are a surprise reserved for the mailed letter.

The user may simply leave the site.

---

## 19. Navigation Philosophy

The experience should avoid conventional website navigation during the discovery portion.

Do not use a standard navigation bar such as:

> Home | About | Wands | Contact

The quiz should feel like a contained experience.

The user should have a clear path forward without unnecessary interface chrome.

---

## 20. Mobile / Responsive Design

Mobile is a first-class design target.

The mobile experience should not be a compressed desktop layout.

The core principle is:

> **On mobile, the phone becomes the storybook page.**

### Mobile layout

Use:

- Generous margins
- Strong typography
- One-page composition
- Minimal UI
- No persistent sidebar/header
- Large touch targets
- Plenty of whitespace

### Safe areas

Support:

- Notches
- Dynamic islands
- Home indicators
- Browser UI
- Landscape orientation

Use safe-area-aware padding.

### Viewport

Use modern dynamic viewport units where appropriate, such as `100dvh`, but allow content to grow naturally.

Do not force every page into a rigid viewport height.

Long questions should be allowed to scroll rather than becoming cramped.

### Responsive typography

Typography should scale fluidly using techniques such as CSS `clamp()`.

Decorative/display fonts require special attention at small sizes.

### Touch

Hover must never be required.

All interactions should work through touch.

Answer touch targets should be generous while the visible answer remains elegant typography.

### Mobile page turns

Page turns may be somewhat shorter on mobile.

They should remain physical-feeling without taking over the entire small screen.

### Mobile reveal

The wand reveal can be nearly full-screen and more immersive than ordinary question pages.

If a wand photograph exists, it can occupy a large central visual area.

### Landscape

Landscape should be supported but does not need to be the primary experience.

---

## 21. Accessibility

Accessibility should be part of the design from the beginning.

Requirements include:

- Semantic HTML
- Keyboard navigation
- Visible focus states
- Proper buttons/controls
- Screen-reader-friendly questions and answers
- Sufficient contrast
- Adequate touch targets
- Audio never being required
- Reduced-motion support

Support `prefers-reduced-motion`.

Reduced-motion mode should:

- Remove or greatly shorten page turns
- Avoid continuous ambient movement
- Show text quickly
- Avoid unnecessary animation

The content and experience remain fully usable.

---

## 22. Overall Design System Summary

| Category | Direction |
|---|---|
| Personality | Storybook magic |
| Emotional goal | Immersive, mysterious, intimate |
| Quiz feeling | Discovery rather than quiz-taking |
| Closing | Quiet anticipation (no on-screen result) |
| Typography | Hand-lettered + literary serif + utility sans |
| Colors | Warm storybook |
| Background | Warm ivory/paper |
| Accents | Forest, burgundy, antique gold |
| Imagery | Illustrations create the world |
| Wand imagery | Atmospheric only; never shows the matched wand |
| Layout | Illustrated storybook page |
| Book metaphor | Suggested, not literal |
| Answer UI | Large typographic choices |
| Motion | Writing, turning, ink, breathing |
| Sound | Intended part of best experience |
| Navigation | Minimal |
| Mobile | First-class, phone-as-page |
| Accessibility | Built in from beginning |
| Overall feeling | Handmade, elegant, mysterious, human |

---

## 23. Design North Star

When making future design decisions, prefer the option that makes the visitor feel:

> **"This book is doing something specifically for me."**

rather than:

> **"This website has a lot of fancy effects."**
