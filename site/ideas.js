/* The idea bank on the ideas page. Without this script the page shows its text, the reviewed ideas and the
   categories. With it, ideas.json is read once and ranked here in the browser: category tiles, a search box,
   filters, a slider for each factor's weight, and each idea opens to show how its score adds up.
   Each idea has its own address, ideas.html#<its reference>: opening it scrolls to that idea and opens it.
   Nothing is sent anywhere and nothing is stored.
   The ideas hold text that was partly read from the web, so every value is written with textContent, never
   as HTML, and a link is made only from an http or https address. */
(() => {
  'use strict';
  const FIRST_PAGE = 25, NEXT_PAGE = 50, HIGH_SCORE = 70, QUICK_EASE = 4, SEARCH_FIELDS = ['title', 'software', 'kind', 'original', 'reader', 'licence'];
  const $ = id => document.getElementById(id);
  const make = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const finder = $('finder');
  if (!finder) return;

  let ideas = [], factors = [], categories = [], weights = {}, ranked = [];
  let category = '', limit = FIRST_PAGE;
  const open = new Set();   // the ids of the ideas the reader has opened

  const totalWeight = () => factors.reduce((sum, factor) => sum + weights[factor.key], 0);
  /* A factor's part of the 0 to 100: a score of 1 gives nothing, a 5 gives the factor's whole share. */
  const points = (idea, factor, total) => total ? weights[factor.key] * (idea[factor.key] - 1) * 100 / (4 * total) : 0;
  const share = (factor, total) => total ? weights[factor.key] * 100 / total : 0;
  const oneDecimal = number => (Math.round(number * 10) / 10).toFixed(1).replace(/\.0$/, '');

  function rank() {
    const total = totalWeight();
    for (const idea of ideas) {
      idea.score = total ? Math.round(factors.reduce((sum, factor) => sum + weights[factor.key] * (idea[factor.key] - 1), 0) * 100 / (4 * total)) : 0;
    }
    ranked = [...ideas].sort((a, b) => b.score - a.score || a.title.localeCompare(b.title));
    ranked.forEach((idea, index) => { idea.rank = index + 1; });
  }

  function webLink(address) {
    let url;
    try { url = new URL(address); } catch { return null; }
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return null;
    const link = make('a', '', address);
    link.href = url.href;
    link.rel = 'noopener noreferrer nofollow';
    link.target = '_blank';
    return link;
  }

  /* How the score adds up, and the reasons given for it. */
  function details(idea) {
    const box = make('div', 'idea-more'), sum = make('div', 'sum'), total = totalWeight();
    box.append(make('h4', '', 'How this score adds up'));
    for (const factor of factors) {
      const meter = make('div', 'meter'), fill = make('i');
      fill.style.width = (idea[factor.key] - 1) * 25 + '%';
      meter.append(fill);
      sum.append(make('span', '', `${factor.label}: ${idea[factor.key]} of 5`),
        make('span', 'points', oneDecimal(points(idea, factor, total))), make('span', 'of', 'of ' + oneDecimal(share(factor, total))), meter);
    }
    sum.append(make('span', 'total', 'Viability'), make('span', 'points', String(idea.score)));
    box.append(sum);

    const facts = make('dl');
    const fact = (label, value) => { if (value) { const dd = make('dd'); dd.append(value); facts.append(make('dt', '', label), dd); } };
    fact('Why', idea.why);
    fact('Main risk', idea.risk);
    fact('Reader', idea.reader);
    fact('A port of', idea.original);
    fact(idea.checked ? 'Licence of the original' : 'Licence of the original (not verified)', idea.licence);
    fact('Looked at', idea.url && webLink(idea.url));
    fact('Title reads like', idea.like);
    const own = make('a', '', idea.id);
    own.href = '#' + encodeURIComponent(idea.id);
    own.title = 'The address of this idea';
    fact('Reference', own);
    box.append(facts, make('p', 'caution', idea.checked
      ? 'Checked: the rival or the original was looked up on the web, briefly. The scores are still an AI\u2019s judgement.'
      : 'Not checked: this is from an AI\u2019s own knowledge. Nothing here was looked up, the licence included.'));
    return box;
  }

  function row(idea) {
    const item = make('li'), head = make('button', 'idea-head'), text = make('span', 'text'), chips = make('span', 'chips');
    head.type = 'button';
    item.id = idea.id;
    chips.append(make('span', 'chip', idea.kind === 'port' ? 'port' : 'new software'), make('span', 'chip', idea.categoryLabel));
    if (idea.checked) chips.append(make('span', 'chip checked', 'checked'));
    text.append(make('span', 'name', idea.title), make('span', 'software', idea.software), chips);
    const rankLabel = make('span', 'rank', '#' + idea.rank), turn = make('span', 'turn');
    rankLabel.title = `Number ${idea.rank} of ${ideas.length}`;
    const score = make('span', 'score', String(idea.score));
    score.title = `Viability ${idea.score} of 100`;
    turn.setAttribute('aria-hidden', 'true');
    head.append(rankLabel, score, text, turn);
    const show = shown => {
      item.classList.toggle('open', shown);
      head.setAttribute('aria-expanded', String(shown));
      turn.textContent = shown ? '\u2212' : '+';
      if (shown && !item.querySelector('.idea-more')) item.append(details(idea));
      if (!shown) item.querySelector('.idea-more')?.remove();
    };
    head.addEventListener('click', () => {
      const shown = !open.has(idea.id);
      if (shown) open.add(idea.id); else open.delete(idea.id);
      show(shown);
    });
    item.append(head);
    show(open.has(idea.id));
    return item;
  }

  function drawTiles() {
    const tile = (key, label, mine) => {
      const button = make('button', 'tile');
      button.type = 'button';
      button.setAttribute('aria-pressed', String(key === category));
      button.append(make('b', '', label),
        make('span', '', `${mine.length.toLocaleString('en')} ideas, ${mine.filter(idea => idea.score >= HIGH_SCORE).length} score ${HIGH_SCORE} or more`),
        make('span', 'best', mine.length ? 'Best: ' + mine[0].title : ''));
      button.addEventListener('click', () => { category = key; limit = FIRST_PAGE; drawTiles(); drawList(); });
      return button;
    };
    $('tiles').replaceChildren(tile('', 'Everything', ranked), ...categories.map(c => tile(c.key, c.label, ranked.filter(idea => idea.category === c.key))));
  }

  /* The ideas that pass the category, the search and the filters, best first. */
  function matching() {
    const words = $('idea-search').value.toLowerCase().split(/\s+/).filter(Boolean);
    const kind = $('idea-kind').value, checked = $('idea-checked').checked, quick = $('idea-quick').checked;
    return ranked.filter(idea => (!category || idea.category === category) && (!kind || idea.kind === kind)
      && (!checked || idea.checked) && (!quick || idea.ease >= QUICK_EASE) && words.every(word => idea.words.includes(word)));
  }

  function clearFilters() {
    $('idea-search').value = ''; $('idea-kind').value = ''; $('idea-checked').checked = false; $('idea-quick').checked = false;
    category = ''; limit = FIRST_PAGE;
  }

  function drawList() {
    const found = matching();
    const shown = Math.min(limit, found.length);
    $('idea-list').replaceChildren(...found.slice(0, shown).map(row));
    const where = category ? ' in ' + categories.find(c => c.key === category).label : '';
    $('idea-count').textContent = found.length
      ? `Showing ${shown} of ${found.length.toLocaleString('en')} ideas${where}, best first. The number beside each is its place among all ${ideas.length.toLocaleString('en')}.`
      : `No idea${where} matches. Try fewer words, or clear the filters.`;
    $('idea-more').hidden = found.length <= limit;
    $('idea-more').textContent = `Show ${Math.min(NEXT_PAGE, found.length - shown)} more`;
  }

  function redraw() { rank(); drawTiles(); drawList(); }

  /* ideas.html#<reference>: shows that idea, opened, wherever it is in the list. The filters are cleared only when
     they hide it. Any other address after the # is left to the browser. */
  function showAddressed() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const idea = ideas.find(one => one.id === id);
    if (!idea) return;
    if (!matching().includes(idea)) clearFilters();
    limit = Math.max(limit, matching().indexOf(idea) + 1);
    open.add(id);
    drawTiles(); drawList();
    const item = document.getElementById(id);
    item.scrollIntoView();
    item.querySelector('.idea-head').focus({ preventScroll: true });
  }

  /* A slider beside each factor's meaning. The weights are relative: only their proportions matter. */
  function addSliders() {
    for (const factor of factors) {
      const line = document.querySelector(`.factor-row[data-factor="${factor.key}"]`);
      if (!line) continue;
      const slider = make('input'), label = line.querySelector('.weight');
      Object.assign(slider, { type: 'range', min: 0, max: 50, step: 1, value: factor.weight });
      slider.setAttribute('aria-label', `Weight of ${factor.label}`);
      slider.addEventListener('input', () => {
        weights[factor.key] = Number(slider.value);
        label.textContent = 'weight ' + slider.value;
        redraw();
      });
      factor.reset = () => { slider.value = factor.weight; label.textContent = 'weight ' + factor.weight; };
      line.firstElementChild.append(slider);
    }
    $('weights-reset').addEventListener('click', () => {
      for (const factor of factors) { weights[factor.key] = factor.weight; factor.reset?.(); }
      redraw();
    });
    $('weights-note').hidden = false;
  }

  function start(bank) {
    ({ factors, categories } = bank);
    const labels = Object.fromEntries(categories.map(c => [c.key, c.label]));
    ideas = bank.ideas.map(idea => ({ ...idea, categoryLabel: labels[idea.category] || idea.category }));
    for (const idea of ideas) {
      idea.words = [...SEARCH_FIELDS.map(field => idea[field]), idea.categoryLabel, idea.checked ? 'checked' : ''].join(' ').toLowerCase();
    }
    weights = Object.fromEntries(factors.map(factor => [factor.key, factor.weight]));
    addSliders();
    for (const id of ['idea-search', 'idea-kind', 'idea-checked', 'idea-quick']) {
      $(id).addEventListener('input', () => { limit = FIRST_PAGE; drawList(); });
    }
    $('idea-clear').addEventListener('click', () => { clearFilters(); drawTiles(); drawList(); });
    $('idea-more').addEventListener('click', () => { limit += NEXT_PAGE; drawList(); });
    redraw();
    finder.hidden = false;
    showAddressed();
    addEventListener('hashchange', showAddressed);
  }

  fetch('ideas.json').then(reply => reply.ok ? reply.json() : Promise.reject(new Error(reply.status)))
    .then(start)
    .catch(() => { $('idea-problem').hidden = false; });
})();
