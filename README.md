# Video Editing Skills

**Video editing & motion graphics skills for AI agents and editors — tested libraries, hooks, captions, sound, thumbnails.**

A practical, open-source skill pack for making videos that hold attention: a master workflow for AI agents, detailed topic guides, and small working examples that only use libraries actually tested in this workflow.

![Open Source](https://img.shields.io/badge/Open%20Source-MIT-d4af6a) ![For AI Agents](https://img.shields.io/badge/For-AI%20Agents%20%26%20Editors-111827) ![Tested Stack](https://img.shields.io/badge/Stack-GSAP%20%C2%B7%20anime.js%20%C2%B7%20ffmpeg-7c3aed)

## Start here

- **[SKILL.md](SKILL.md)** — the master workflow: 20-second hook, word-by-word gold captions, zoom punch, whoosh timing, voice-over-music mix, ffmpeg render checks and the quality checklist.
- **[tested-repos.md](tested-repos.md)** — what was tested (PASS) and what was deliberately not used, and why.

## Skills

| File | Covers |
| --- | --- |
| [skills/motion-graphics.md](skills/motion-graphics.md) | GSAP, anime.js, Three.js patterns, easing, zoom punch, deterministic rendering |
| [skills/captions.md](skills/captions.md) | Word-by-word gold highlight, timing, safe areas, .srt and burn-in |
| [skills/sound-design.md](skills/sound-design.md) | Voice clear on top, music low, whoosh timing, loudness |
| [skills/thumbnail.md](skills/thumbnail.md) | One idea, three words, composition, 1280×720 export |
| [skills/shorts.md](skills/shorts.md) | Short-form structure, pacing and retention |

## Examples (tested libraries only)

| File | What it does |
| --- | --- |
| [examples/gsap-timeline.js](examples/gsap-timeline.js) | Seekable GSAP 3.15.1 hook scene: reveal, zoom punch, gold captions |
| [examples/anime-example.js](examples/anime-example.js) | anime.js 4.5.0 staggers, counter, checklist pops, caption highlight |
| [examples/render-frame.py](examples/render-frame.py) | Deterministic Pillow title-card frames for ffmpeg assembly |
| [examples/captions-srt.py](examples/captions-srt.py) | Script → timed .srt captions, no dependencies |

## Tested stack

| Tool | Version | Status |
| --- | --- | --- |
| GSAP | 3.15.1 | PASS |
| anime.js | 4.5.0 | PASS |
| Three.js | current | PASS |
| ffmpeg | 8.1.2 | PASS |
| Pillow (PIL) | current | PASS |

Not used here: Motion Canvas, MoviePy, Manim and Editly — they need extra build steps or heavy dependencies, and the tested stack already covers the workflow. Details in [tested-repos.md](tested-repos.md).

## How to use

**For AI agents:** load `SKILL.md` as the entry point, then pull in the one topic file for the stage you are working on. Follow the quality checklist before rendering.

**For editors:** read the topic guides, steal the patterns, and run the examples:

```bash
python examples/captions-srt.py --demo
python examples/render-frame.py --frames 90
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
```

## Licence

Open source under the **MIT Licence** — free to use, learn from and build on, with credit. See [LICENSE](LICENSE).

Made by **Samir Hail**, web designer and video editor. More free designs and tools: https://github.com/samirhail917-collab
