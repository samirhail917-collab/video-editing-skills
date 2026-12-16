# Sound Design

Viewers forgive soft picture. They do not forgive bad sound. The order is always: **voice clear on top, music low underneath, effects timed to the frame.**

## Voice first

- Record close and dry; treat echo before reaching for plugins.
- Clean order: noise reduction (gentle) → EQ (cut rumble, tame harshness) → compression (even levels) → loudness normalise.
- The voice is the loudest element in every second it speaks. If a word fights the music, the music loses.
- Cut breaths and dead air in shorts; keep natural breaths in long-form storytelling.

## Music low

- Bed music sits roughly **−18 to −24 dB relative to the voice** while speaking.
- Duck music a further 3–6 dB under key lines, hooks and payoffs.
- Let music breathe in gaps: intros, transitions, B-roll moments.
- Choose music for energy, not melody; busy lyrics under speech create two competing voices.
- Fade music in under the hook, never start at full volume on frame one.

## Effects and whoosh timing

- **Whoosh:** the peak of the whoosh lands **exactly on the transition frame**. Start it 6–10 frames before a fast cut so the peak meets the visual change.
- **Riser:** builds into a reveal; end it on the reveal frame, then cut to a beat of silence or a thump.
- **Thump/pop:** pairs with zoom punches and graphic landings. Low, short, felt more than heard.
- **Clicks/ticks:** for counters, checklists and UI moments. Quiet and consistent.
- One effect per event. Layering three whooshes does not make a transition three times better.

## Silence is an effect

Half a beat of silence before the payoff line makes the line land harder. Drop music and effects, keep only the voice, then bring energy back.

## Mixing with ffmpeg

- Mix voice, music and effects as separate stems; keep the stems with the project.
- Sidechain/duck music under voice rather than riding volume by hand for long videos.
- Export audio at 48 kHz. Check integrated loudness against the platform target (around −14 LUFS for many platforms) and true peak below −1 dB.
- Probe the final file and listen to the hook and outro on phone speakers.

## Checklist

- [ ] Voice clear and loudest throughout
- [ ] Music low, ducked under key lines
- [ ] Whoosh peaks on transition frames
- [ ] Silence beat before the payoff
- [ ] Loudness and true peak checked
- [ ] Phone-speaker test passed
