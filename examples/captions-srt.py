"""Turn a script into timed .srt captions (no dependencies).

Pairs with ../skills/captions.md: 3-6 words per chunk, phrase-boundary
cuts, timing from speaking speed. Burn in or sidecar with ffmpeg 8.1.2
(PASS, see ../tested-repos.md):

    ffmpeg -i in.mp4 -vf subtitles=captions.srt -c:a copy out.mp4

Usage:
    python captions-srt.py script.txt --words 6 --wpm 156 -o captions.srt
    python captions-srt.py --demo
"""

import argparse
import re
import sys


def srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def chunk_script(script: str, words_per_chunk: int, wpm: float):
    """Yield (start, end, text) cues timed by speaking speed."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", script.strip()) if s.strip()]
    t = 0.0
    for sentence in sentences:
        words = sentence.split()
        for i in range(0, len(words), words_per_chunk):
            chunk = " ".join(words[i:i + words_per_chunk])
            duration = max(1.1, len(chunk.split()) / (wpm / 60))
            yield t, t + duration, chunk
            t += duration + 0.12  # small breath between cues


def to_srt(cues) -> str:
    blocks = []
    for i, (start, end, text) in enumerate(cues, 1):
        blocks.append(f"{i}\n{srt_time(start)} --> {srt_time(end)}\n{text}")
    return "\n\n".join(blocks) + "\n"


DEMO = (
    "Stop scrolling. I built 18 free open-source web projects, "
    "and every single one is live. Dark luxury design, smooth animation, "
    "and tools you can use today. The link is in the description."
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", nargs="?", help="text file with the script")
    parser.add_argument("--words", type=int, default=6, help="words per caption")
    parser.add_argument("--wpm", type=float, default=156, help="speaking speed")
    parser.add_argument("-o", "--out", help="output .srt path (default: stdout)")
    parser.add_argument("--demo", action="store_true", help="use the demo script")
    args = parser.parse_args()

    if args.demo:
        script = DEMO
    elif args.script:
        with open(args.script, encoding="utf-8") as fh:
            script = fh.read()
    else:
        parser.error("give a script file or --demo")

    srt = to_srt(chunk_script(script, args.words, args.wpm))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(srt)
        print(f"Wrote {args.out}", file=sys.stderr)
    else:
        print(srt, end="")


if __name__ == "__main__":
    main()
