/* The shelf of books on the home page. Without this script it is a row of covers that scrolls sideways.
   With it, one cover stands in front and its neighbours behind it, and the buttons, the dots, the arrow keys
   and a swipe bring another forward. The books also take turns in front, every few seconds, until the reader
   presses Pause or picks a book. They wait while the pointer or the keyboard focus is on the shelf and while the
   page is hidden, and they do not take turns at all for a reader who asks for less motion. */
(() => {
  'use strict';
  const carousel = document.querySelector('.carousel');
  const slides = carousel ? [...carousel.querySelectorAll('.shelf-books > li')] : [];
  if (slides.length < 2) return;

  const shelf = carousel.querySelector('.shelf-books');
  const controls = carousel.querySelector('.carousel-controls');
  const status = carousel.querySelector('[aria-live]');
  const titleOf = slide => slide.querySelector('a').dataset.title;
  const TURN_SECONDS = 6;
  const lessMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0;
  let paused = false;      // by the reader: the Pause button, or picking a book
  let asked = false;       // the reader pressed Play, so the pointer and the focus no longer hold the books
  let timer;

  const dots = slides.map((slide, index) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.setAttribute('aria-label', `Show ${titleOf(slide)}`);
    dot.addEventListener('click', () => show(index, true));
    controls.querySelector('.dots').append(dot);
    return dot;
  });

  /* Puts one book in front: its neighbours stand at -1 and 1, and the rest are away. */
  function show(index, announce) {
    if (announce) setPaused(true);   // the reader picked a book: it stays
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, position) => {
      let place = position - current;
      if (place > slides.length / 2) place -= slides.length;
      if (place < -slides.length / 2) place += slides.length;
      slide.dataset.place = Math.abs(place) <= 1 ? place : 'away';
      if (position === current) dots[position].setAttribute('aria-current', 'true');
      else dots[position].removeAttribute('aria-current');
    });
    if (announce) status.textContent = `${titleOf(slides[current])}, book ${current + 1} of ${slides.length}`;
  }

  const slideOf = target => slides.indexOf(target.closest('.shelf-books > li'));

  controls.querySelector('.previous').addEventListener('click', () => show(current - 1, true));
  controls.querySelector('.next').addEventListener('click', () => show(current + 1, true));

  carousel.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    const onBook = slideOf(document.activeElement) >= 0;
    show(current + (event.key === 'ArrowRight' ? 1 : -1), true);
    if (onBook) slides[current].querySelector('a').focus({ preventScroll: true });
    event.preventDefault();
  });

  /* A book reached with the Tab key comes to the front. */
  shelf.addEventListener('focusin', event => {
    const index = slideOf(event.target);
    if (index >= 0 && index !== current && event.target.matches(':focus-visible')) show(index, false);
  });

  /* A swipe or a drag sideways brings the next book forward. */
  let start = null, swiped = false;
  shelf.addEventListener('dragstart', event => event.preventDefault());
  shelf.addEventListener('pointerdown', event => { start = { x: event.clientX, y: event.clientY }; swiped = false; });
  shelf.addEventListener('pointerup', event => {
    if (!start) return;
    const across = event.clientX - start.x, down = event.clientY - start.y;
    start = null;
    if (Math.abs(across) < 40 || Math.abs(across) < Math.abs(down)) return;
    swiped = true;
    show(current + (across < 0 ? 1 : -1), true);
  });
  shelf.addEventListener('pointercancel', () => { start = null; });

  /* A pointer's click on a book behind brings it forward; a click on the one in front opens its page.
     A click made from the keyboard or by a screen reader (detail 0) always opens the page. */
  shelf.addEventListener('click', event => {
    const index = slideOf(event.target);
    if (swiped) event.preventDefault();
    else if (index >= 0 && index !== current && event.detail > 0) { event.preventDefault(); show(index, true); }
    swiped = false;
  });

  /* Taking turns. A turn is not announced: a screen reader's user did not ask for it. */
  const pause = document.createElement('button');
  pause.type = 'button';
  pause.className = 'pause';
  controls.append(pause);

  function setPaused(value, byButton) {
    paused = value;
    asked = !value && Boolean(byButton);
    pause.textContent = paused ? 'Play' : 'Pause';
    pause.setAttribute('aria-label', paused ? 'Play: let the books take turns' : 'Pause: stop the books taking turns');
    wait();
  }

  function wait() {
    clearInterval(timer);
    timer = setInterval(() => {
      const held = !asked && (carousel.matches(':hover') || carousel.contains(document.activeElement));
      if (!paused && !held && !lessMotion.matches && !document.hidden) show(current + 1, false);
    }, TURN_SECONDS * 1000);
  }

  const followMotion = () => { pause.hidden = lessMotion.matches; };
  lessMotion.addEventListener('change', followMotion);
  pause.addEventListener('click', () => setPaused(!paused, true));
  carousel.addEventListener('pointerleave', wait);   // a full turn's time after the reader lets go
  carousel.addEventListener('focusout', wait);

  carousel.classList.add('deck');
  controls.hidden = false;
  followMotion();
  setPaused(false);
  show(0, false);
})();
