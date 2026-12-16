# Tested Libraries and Tools

Every tool in the PASS list was actually run in this workflow. Anything not listed as PASS should be treated as untested here, however good it may be elsewhere.

## PASS — tested and used

| Tool | Version | What was tested | Verdict |
| --- | --- | --- | --- |
| GSAP | 3.15.1 | Timelines, zoom punch, staggered text reveal, easing | PASS |
| anime.js | 4.5.0 | Staggered DOM/SVG motion, counters, easing | PASS |
| Three.js | current | 3D scene render, camera moves, product-style spin | PASS |
| ffmpeg | 8.1.2 | Cut, concat, audio mix/duck, caption burn-in, probe, final render | PASS |
| Pillow (PIL) | current | Thumbnail frames, title cards, image resize/composite | PASS |

### Why these five cover the workflow

- **Motion:** GSAP for orchestrated timelines; anime.js for lightweight staggers.
- **3D:** Three.js when a scene needs real depth.
- **Picture and sound finishing:** ffmpeg for everything from trimming to loudness to burn-in.
- **Stills:** Pillow for thumbnails and title cards at exact pixel sizes.

No build step is required: the JavaScript libraries load from a CDN or a local file, and ffmpeg/Pillow run as plain command-line tools. That keeps renders reproducible for AI agents and humans alike.

## NOT used — and why

| Tool | Status | Reason |
| --- | --- | --- |
| Motion Canvas | NOT used | Needs a build pipeline; GSAP/anime.js cover the same shots without it |
| MoviePy | NOT used | Heavy dependency chain; ffmpeg does the finishing faster and directly |
| Manim | NOT used | Maths-animation focus and heavy deps; not needed for creator video |
| Editly | NOT used | Extra Node/render dependencies; ffmpeg + tested JS libs already cover it |

"NOT used" is not a quality judgement on those projects. It means this skill set deliberately stays on a small, tested, no-build stack so an agent can reproduce a render anywhere.

## Rules for agents

1. Reach for the PASS list first.
2. If a shot seems to need an untested tool, first try to express it with GSAP/anime.js/Three.js + ffmpeg.
3. Record exact versions in render notes; re-test before upgrading a pinned version.
4. Keep examples in this repository on tested libraries only.
