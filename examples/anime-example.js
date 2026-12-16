// anime.js example — tested with anime.js 4.5.0 (PASS, see ../tested-repos.md)
// Lightweight staggers: word reveal, animated counter and checklist pops.
//
// Usage in a page (ES module build):
//   import { animate, stagger } from 'https://cdn.jsdelivr.net/npm/animejs@4.5.0/dist/modules/index.js';
//
// HTML sketch:
//   <h2 class="words"><span>Dark</span> <span>luxury</span> <span>design</span></h2>
//   <div class="counter">0</div>
//   <ul class="checks"><li>Hook</li><li>Captions</li><li>Sound</li></ul>

import { animate, stagger } from 'animejs';

export function wordReveal() {
  return animate('.words span', {
    y: [40, 0],
    opacity: [0, 1],
    rotate: [-2, 0],
    duration: 650,
    delay: stagger(90),
    ease: 'outExpo',
  });
}

export function countTo(target, el) {
  const state = { value: 0 };
  return animate(state, {
    value: target,
    duration: 1400,
    ease: 'outExpo',
    onUpdate: () => {
      el.textContent = Math.round(state.value).toLocaleString();
    },
    onComplete: () => animate(el, { scale: [1, 1.12, 1], duration: 320, ease: 'outBack' }),
  });
}

export function checklistPops() {
  return animate('.checks li', {
    x: [-24, 0],
    opacity: [0, 1],
    scale: [0.92, 1],
    duration: 480,
    delay: stagger(160),
    ease: 'outBack(1.7)',
  });
}

// Gold caption highlight, one word at a time (pairs with ../skills/captions.md):
export function captionHighlight(words, msPerWord = 320) {
  words.forEach((word, i) => {
    animate(word, {
      color: ['#ffffff', '#d4af6a', '#ffffff'],
      opacity: [0.4, 1, 1],
      duration: msPerWord * 2,
      delay: i * msPerWord,
      ease: 'linear',
    });
  });
}
