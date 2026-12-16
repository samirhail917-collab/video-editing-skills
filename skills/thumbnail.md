# Thumbnails

The thumbnail and title are one unit. Together they must create a question the video answers.

## The formula

- **One idea.** If you need "and" to explain it, split the video.
- **Three words or fewer** on the image. The title carries the detail.
- **One subject:** a face with a clear emotion, a bold object, or a before/after split.
- **One accent colour** against a dark or clean background. Gold on dark is this channel's signature.
- **Readable at postage-stamp size.** Shrink it to 10% and check; if you cannot read it, simplify.

## Composition

- Subject on one third, text on the other. Do not centre everything.
- Faces look toward the text or the object, guiding the eye.
- Leave the bottom-right corner clear; platforms put the duration badge there.
- Strong silhouette beats fine detail. Blur the background, keep the subject sharp.
- Contrast is king: light text on dark, dark text on light, never mid-on-mid.

## Text rules

- Huge, bold, tight line spacing. Two lines maximum.
- Numbers and power words earn their place: "18 FREE", "STOP", "SECRET", "7 DAYS".
- Do not repeat the title word for word; thumbnail + title should complete each other.
- A small badge (FREE, NEW, DAY 1) adds a reason to click now.

## Making it with the tested stack

- **Pillow (PIL):** exact 1280×720 canvas, gradient backgrounds, shapes, text with shadow, badge pill. See `examples/render-frame.py` for the frame pattern.
- **Canvas/HTML:** design interactively, export PNG at 1280×720.
- Keep a template per series: same layout, colours and type, new words and subject.

## Testing

- Make two or three variants that differ in one thing (words, colour, expression).
- Judge at small size, next to competing videos, not alone at full screen.
- After publishing, compare click-through honestly and keep the winner's pattern.

## Checklist

- [ ] One idea, three words or fewer
- [ ] Readable at 10% size
- [ ] Bottom-right corner clear
- [ ] Thumbnail and title complete, not repeat, each other
- [ ] Exported 1280×720 PNG
