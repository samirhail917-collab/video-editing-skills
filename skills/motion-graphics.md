# Motion Graphics

Tested tools: **GSAP 3.15.1**, **anime.js 4.5.0**, **Three.js**. Build scenes as HTML/canvas, animate deterministically, render frames at a fixed fps, and finish with ffmpeg.

## Choose the right library

- **GSAP** — orchestrated timelines: intros, zoom punches, multi-element reveals, scroll-style sequences. Default choice.
- **anime.js** — lightweight staggers: letter/word reveals, counters, icon pops, SVG line draws.
- **Three.js** — real 3D: product spins, depth backgrounds, camera fly-throughs. Use sparingly; one 3D hero beats five weak ones.

## Core moves

### Zoom punch

Scale the frame or subject 1.0 → 1.12 in about 0.18s with `power3.out`, hold a beat, settle to 1.04. Land the punch on the key word and pair it with a soft thump. One punch per idea.

### Text reveal

Split into words or lines. Rise + fade with a 40–70ms stagger. The highlighted word turns gold (#D4AF6A) as it is spoken (see `captions.md`).

### Card / panel entrance

Translate Y +24px → 0, opacity 0 → 1, slight rotation (−1deg → 0) for energy. `power3.out`, 0.45–0.6s.

### Counter

Animate the number, not just its container. Ease out over 1–1.5s and land exactly on the final value; add a tiny scale pop at the end.

### Parallax drift

Background moves at 0.3× the foreground speed. Slow, constant, never seasick. Stop drifting during reading-heavy captions.

## Easing rules

- Entrances: `power2.out` or `power3.out`.
- Exits: `power2.in`, faster than the entrance.
- Moves between states: `power2.inOut`.
- Playful pops: `back.out(1.7)` — once per scene, not everywhere.
- Never linear, except constant rotations and progress bars.

## Timing rules

- A new visual beat every 2–4 seconds in shorts.
- Animations finish before the sentence ends; viewers read the end state.
- Leave 4–8 frames of stillness after a reveal so the eye can land.
- Match motion direction to reading direction (left → right) unless reversing for a deliberate effect.

## Deterministic rendering

- Fixed fps (30 or 60), fixed duration, seeded randomness.
- Drive animation from a timeline you can seek frame by frame, not from wall-clock timers.
- Render at final resolution; downscale only at export.
- See `examples/gsap-timeline.js`, `examples/anime-example.js` and `examples/render-frame.py`.

## Common failures

- **Everything moves:** pick one hero motion per scene; support it, do not compete with it.
- **Text too small:** if it is not readable on a phone at arm's length, it is decoration, not communication.
- **Motion over faces:** keep graphics in safe areas; never cover eyes or the product.
- **Random easing soup:** one easing family per video.
