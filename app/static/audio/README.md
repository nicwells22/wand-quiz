# Audio assets

Drop the sound files here using the **exact filenames** below. The audio layer
(`app/static/js/audio.js`) looks for these; any that are missing simply stay
silent — the experience always works without them.

| Filename        | Cue / when it plays                                   | Character                                        | Suggested length |
|-----------------|-------------------------------------------------------|--------------------------------------------------|------------------|
| `page-turn.mp3` | Every scene change (Begin + each question transition) | Soft paper page turn / parchment rustle          | 0.4-0.9 s        |
| `ink.mp3`       | When an answer is selected                            | Quick pen/quill ink scratch                      | 0.2-0.6 s        |
| `chime.mp3`     | When the final question appears; closing page reveal  | Gentle, mysterious magical chime (not theatrical)| 0.8-1.5 s        |
| `send.mp3`      | When answers are sent ("on their way")                | Soft shimmer / whoosh of magic departing         | 0.8-1.5 s        |
| `ambience.mp3`  | Loops quietly throughout the quiz                     | Extremely subtle, warm room/forest atmosphere    | 20-60 s, seamless loop |

## Guidance (from the design doc, section 14)
- **Restrained and physical**, never loud or theatrical. Sound mirrors the
  metaphor: *writing -> ink*, *page turn -> paper*, *magic -> subtle chime*.
- `ambience.mp3` should be **seamlessly loopable** and very quiet (it plays at
  ~16% volume; the one-shots play at ~40-50%). Tune per-file levels in the
  `MANIFEST` at the top of `app/static/js/audio.js` if needed.
- Keep files small for fast mobile loading (mono, ~96-128 kbps MP3 is plenty).

## Format
- **MP3** is expected by the filenames above (broadest browser support). If you
  prefer `.ogg`/`.m4a`, just update the `file` names in the `MANIFEST`.

## Behavior notes
- Audio does **not** autoplay. It unlocks on the first "Begin your fitting"
  click, then ambience starts and cues fire.
- A discreet mute button sits in the bottom corner; its state is remembered
  (localStorage). Muting is respected everywhere; the admin area has no audio.
