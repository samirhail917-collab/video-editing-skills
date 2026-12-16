# Captions

Most short-form viewers start muted. Captions are not accessibility garnish; they are the script, on screen, timed to the voice.

## The house style: word-by-word gold highlight

- Show **3–6 words** at a time.
- The word being spoken is **gold (#D4AF6A)**, full opacity, slight glow.
- Upcoming words are white at ~40% opacity; spoken words stay white.
- Bold, rounded, high-contrast type with a soft shadow or dark backing plate.
- One caption block, one position, for the whole video. Jumping captions lose readers.

## Timing

- Time from the transcript or script, never by guessing equal slices.
- Natural speech is roughly 130–175 words per minute; measure the actual voiceover.
- A caption chunk should stay on screen at least ~0.9s and never flash for a single frame.
- Cut captions on phrase boundaries, not mid-thought: "in the next / thirty seconds" beats "in the next thirty / seconds".
- Generate `.srt` for long-form and platform uploads; burn in for shorts. See `examples/captions-srt.py`.

## Placement and safe areas

- Shorts (9:16): centre-lower third, above the platform UI (title, buttons, progress bar). Keep clear of the bottom ~18% and right-side action rail.
- Long-form (16:9): lower third, centred, clear of lower-third name graphics.
- Never cover eyes, mouths, hands demonstrating something, or the product.
- Test on a phone at arm's length, in daylight brightness.

## Writing captions

- Caption what is said, cleaned of filler only when it does not change meaning.
- Numbers as digits ("18 projects" reads faster than "eighteen projects").
- Emphasise one keyword per chunk with the gold highlight or a scale pop.
- No ALL-CAPS walls; sentence case with strong keywords wins.
- Punctuation is pacing: commas and full stops tell the eye where to breathe.

## Burn-in with ffmpeg

- Style once (font, size, colours, outline, position), reuse for the series.
- Burn at final resolution so text stays crisp.
- Keep the `.srt` sidecar as well; platforms index caption text.
- Check a frame with the longest caption chunk before rendering the whole video.

## Checklist

- [ ] 3–6 words per chunk, phrase-boundary cuts
- [ ] Gold highlight tracks the spoken word
- [ ] Inside safe areas on the target platform
- [ ] Readable on a phone, muted, at arm's length
- [ ] `.srt` exported and burned version checked
