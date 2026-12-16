// GSAP timeline example — tested with GSAP 3.15.1 (PASS, see ../tested-repos.md)
// A 5-second hook scene: title reveal, zoom punch on the key word,
// gold caption highlight, and a clean exit. Seekable frame by frame,
// so it can be rendered deterministically (fixed fps) for video.
//
// Usage in a page:
//   <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js"></script>
//   <div class="stage"><h1 class="title">I built <span class="key">18 free</span> websites</h1>
//   <p class="caption"><span>Every</span> <span>one</span> <span>is</span> <span>live</span></p></div>

function buildHookTimeline() {
  const tl = gsap.timeline({ paused: true, defaults: { ease: 'power3.out' } });

  // 0.0s — title words rise in with a stagger
  tl.from('.title', { y: 60, opacity: 0, duration: 0.7 })

    // 0.7s — zoom punch on the key phrase (land it on the spoken word,
    // pair with a soft thump in the sound mix)
    .to('.key', { scale: 1.18, color: '#d4af6a', duration: 0.18, ease: 'power3.out' }, 0.7)
    .to('.key', { scale: 1.04, duration: 0.35, ease: 'power2.out' }, 0.95)

    // 1.4s — caption words appear dim, then highlight gold one by one
    .from('.caption span', { opacity: 0.35, duration: 0.01, stagger: 0 }, 1.4);

  document.querySelectorAll('.caption span').forEach((word, i) => {
    tl.to(word, { opacity: 1, color: '#d4af6a', duration: 0.12 }, 1.5 + i * 0.32)
      .to(word, { color: '#ffffff', duration: 0.2 }, 1.82 + i * 0.32);
  });

  // 3.6s — gentle push-in while the payoff line is read
  tl.to('.stage', { scale: 1.06, duration: 1.2, ease: 'power2.inOut' }, 3.6)

    // 4.8s — clean exit, faster than the entrance
    .to('.stage', { opacity: 0, y: -30, duration: 0.35, ease: 'power2.in' }, 4.8);

  return tl;
}

// Play in the browser:
// buildHookTimeline().play();
//
// Render frame N at 30fps (deterministic, for ffmpeg assembly):
// const tl = buildHookTimeline();
// tl.seek(frame / 30);
