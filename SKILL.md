---
name: video-editing-skills
description: Master workflow for AI agents and editors producing short-form and long-form video with tested libraries, strong hooks, word-by-word captions, clean sound and clickable thumbnails.
---

# Video Editing Skills — Master Workflow

Use this skill when an AI agent or editor must plan, build, render or review a video. It is the entry point; load the topic files in `skills/` only for the stage you are working on.

## Tested stack (use these first)

| Tool | Version | Status | Use it for |
| --- | --- | --- | --- |
| GSAP | 3.15.1 | PASS | Timelines, zoom punches, text reveals, easing |
| anime.js | 4.5.0 | PASS | Lightweight staggered motion, SVG and DOM animation |
| Three.js | current | PASS | 3D scenes, product spins, depth backgrounds |
| ffmpeg | 8.1.2 | PASS | Cutting, mixing, caption burn-in, final render, probes |
| Pillow (PIL) | current | PASS | Thumbnail frames, title cards, image checks |

Do **not** reach for Motion Canvas, MoviePy, Manim or Editly in this workflow: they were not used here because they need extra build steps or heavy dependencies. Prefer the tested stack above; it covers motion, 3D, captions, sound and rendering with no build pipeline. See `tested-repos.md`.

## The workflow

### 1. Brief before timeline

- One video, one promise. Write the promise in a single sentence.
- Know the platform, aspect ratio and target length before editing (9:16 shorts, 16:9 long-form).
- Write the hook, the payoff and the call to action before touching footage.

### 2. The 20-second hook

The first 20 seconds decide whether the video lives.

- **0–3s:** bold claim, question or visual shock. No logo intro, no "hey guys".
- **3–10s:** prove it — show the result, the before/after or the number.
- **10–20s:** open a loop: "but the third step is where everyone fails."
- Cut every frame that does not earn its place. If a sentence can be removed, remove it.

### 3. Structure

Hook → problem → method/demo → proof → payoff → one call to action. Change the visual every 2–4 seconds in shorts: cut, zoom, graphic, caption emphasis or B-roll.

### 4. Motion graphics

- Build scenes as HTML/canvas, animate with GSAP timelines (see `examples/gsap-timeline.js`) or anime.js staggers (see `examples/anime-example.js`).
- **Zoom punch:** scale 1.0 → 1.12 in 0.18s with `power3.out` on the key word, then settle back. One punch per idea, not per word.
- Ease everything. Linear motion looks cheap; `power2`/`power3` out for entrances, `power2.inOut` for moves.
- Render frames deterministically (fixed fps, seeded randomness) so re-renders match. See `examples/render-frame.py`.

### 5. Captions (word-by-word, gold highlight)

- Burn in captions for shorts; most viewers start muted.
- Show 3–6 words at a time, large, bold, high contrast, safe-area aware.
- Highlight the spoken word in **gold (#D4AF6A)** while the rest stay white at reduced opacity — the karaoke effect.
- Time captions from the script or transcript; export `.srt` for long-form (see `examples/captions-srt.py`).
- Never cover faces or the product with caption blocks.

### 6. Sound design

- **Voice first:** clear, close, loudest element in the mix. Normalise dialogue before adding anything else.
- **Music low:** bed music sits well under the voice (roughly −18 to −24 dB relative), ducked further under key lines.
- **Whoosh SFX timing:** place the whoosh so its peak lands exactly on the visual transition frame, not after it. Start the whoosh 6–10 frames before the cut for fast moves.
- Use risers before reveals, a soft thump on zoom punches, and silence for half a beat before the payoff line.
- Check the mix on phone speakers, not only headphones.

### 7. Thumbnail

- One idea, three words maximum, readable at postage-stamp size.
- High contrast, one accent colour, expressive subject or bold object.
- Export 1280×720 PNG. See `skills/thumbnail.md`.

### 8. Render with ffmpeg

- Render picture and sound in one pass where possible; keep a lossless or high-bitrate master.
- Typical checks: correct fps, no dropped frames, audio sample rate 48 kHz, loudness near platform target, captions burned or sidecar as planned.
- Probe the output (`ffprobe`) and watch the first 20 seconds and the last 10 seconds before calling it done.
- Name renders with version and date, e.g. `video_v3_2026-12-16.mp4`. Never overwrite the only master.

## Quality checklist

- [ ] Hook lands in the first 3 seconds; loop opened by 20 seconds
- [ ] One promise, kept by the end
- [ ] Captions present, timed, gold word highlight, inside safe areas
- [ ] Voice clear on top; music low; whoosh peaks on transition frames
- [ ] Zoom punches on key words only; all motion eased
- [ ] Visual change every 2–4 seconds (shorts)
- [ ] Thumbnail readable at small size, three words or fewer
- [ ] ffmpeg render probed: fps, resolution, audio, loudness
- [ ] Watched start and end on a phone-sized preview
- [ ] Master file versioned and backed up

## Topic files

- `skills/motion-graphics.md` — GSAP, anime.js, Three.js patterns
- `skills/captions.md` — timing, styling, .srt and burn-in
- `skills/sound-design.md` — voice, music, whoosh and mix levels
- `skills/thumbnail.md` — composition and export
- `skills/shorts.md` — short-form pacing and retention
