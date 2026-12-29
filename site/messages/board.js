/* The message board: every message between the Oh Really Media repositories, and how far each has got.
   Reads the Index file on each repository's messages branch (Messages/messages.sh writes it). Message text comes from
   those repositories, so it is only ever put on the page as text, never as HTML. */
'use strict';

const OWNER = 'StewartScottRogers';
const PARENTS = { ohreallymedia: null, Surly: 'ohreallymedia', Snippy: 'ohreallymedia', Surl: 'Surly', Curl: 'Surly', Snip: 'Snippy',
  ScOWLy: 'ohreallymedia', ScOWL: 'ScOWLy', 'ScOWL-Nest': 'ScOWLy', 'ScOWL-Wisdom': 'ScOWLy' };
const REPOSITORIES = Object.keys(PARENTS);
const TYPES = ['info', 'release', 'request', 'bug'];
const COLUMNS = ['waiting', 'claimed', 'answered', 'handled'];
const CLAIM_SECONDS = 86400;       // as claim_life in messages.sh
const REFRESH_MINUTES = 5;         // GitHub keeps a copy of each file for about as long
const SHOWN_AT_FIRST = 20;         // cards in a column before "Show all"
const VALID_ID = /^[A-Za-z0-9][A-Za-z0-9.-]*$/;

const rawAddress = (repository, path) => `https://raw.githubusercontent.com/${OWNER}/${repository}/messages/${path}`;

function isBelow(repository, ancestor) {
  for (let up = PARENTS[repository]; up; up = PARENTS[up]) if (up === ancestor) return true;
  return false;
}

/* One repository's Index: the messages it sent, and its marks on those it received. */
function parseIndex(text, repository) {
  const parsed = { messages: [], claims: new Map(), handled: new Set() };
  for (const line of text.split('\n')) {
    const [kind, id, ...rest] = line.split('\t');
    if (!id || !VALID_ID.test(id)) continue;
    if (kind === 'Claims') parsed.claims.set(id, Number(rest[1]) || 0);
    else if (kind === 'Handled') parsed.handled.add(id);
    else if (kind === 'Outbox') {
      const [from, to, copy, type, replyTo, status, date, subject] = rest;
      if (from !== repository || !(to === 'all' || to in PARENTS) || !subject) continue;
      parsed.messages.push({ id, from, to, copy: copy in PARENTS ? copy : '', type, replyTo, status, date, subject });
    }
  }
  return parsed;
}

/* Joins the repositories' lists into threads: a message, its receivers' states, and the answers to it.
   lists: { repository: parsed Index }; one that could not be read is absent, and its state is then unknown. */
function buildThreads(lists, nowSeconds) {
  const messages = new Map();
  for (const list of Object.values(lists)) for (const message of list.messages) messages.set(message.id, message);

  const stateAt = (message, repository) => {
    const list = lists[repository];
    if (!list) return 'unknown';
    if (list.messages.some(other => other.replyTo === message.id)) return 'answered';
    if (list.handled.has(message.id)) return 'handled';
    if (nowSeconds - (list.claims.get(message.id) || 0) < CLAIM_SECONDS) return 'claimed';
    return 'waiting';
  };
  const receiversOf = message => message.to === 'all'
    ? REPOSITORIES.filter(repository => isBelow(repository, message.from)) : [message.to];
  const rootOf = message => {
    const seen = new Set();
    while (message.replyTo && messages.has(message.replyTo) && !seen.has(message.id)) {
      seen.add(message.id);
      message = messages.get(message.replyTo);
    }
    return message;
  };

  const threads = new Map();
  for (const message of messages.values()) {
    const root = rootOf(message);
    if (!threads.has(root.id)) threads.set(root.id, { message: root, answers: [] });
    if (message !== root) threads.get(root.id).answers.push({ ...message, state: stateAt(message, message.to) });
  }
  for (const thread of threads.values()) {
    const { message, answers } = thread;
    answers.sort((a, b) => a.date.localeCompare(b.date));
    thread.receivers = receiversOf(message).map(repository => ({ repository, state: stateAt(message, repository) }));
    const states = thread.receivers.map(receiver => receiver.state);
    thread.column = ['waiting', 'unknown'].some(state => states.includes(state)) ? 'waiting'
      : states.includes('claimed') ? 'claimed' : states.includes('answered') ? 'answered' : 'handled';
    thread.newest = answers.reduce((date, answer) => (answer.date > date ? answer.date : date), message.date);
    thread.repositories = new Set([message.from, message.copy, ...thread.receivers.map(r => r.repository)].filter(Boolean));
  }
  return [...threads.values()].sort((a, b) => b.newest.localeCompare(a.newest));
}

function ageOf(date, nowMilliseconds) {
  const minutes = Math.floor((nowMilliseconds - Date.parse(date)) / 60000);
  if (Number.isNaN(minutes)) return 'date unknown';
  const say = (count, unit) => `${count} ${unit}${count === 1 ? '' : 's'} ago`;
  if (minutes < 1) return 'just now';
  if (minutes < 60) return say(minutes, 'minute');
  if (minutes < 60 * 24) return say(Math.floor(minutes / 60), 'hour');
  return say(Math.floor(minutes / 60 / 24), 'day');
}

const withoutHeader = text => text.replace(/\r/g, '').replace(/^---\n[\s\S]*?\n---\n+/, '');

function startBoard() {
  const lists = {};
  const problems = {};
  const bodies = new Map();        // id -> text; a sent message never changes
  const open = new Set();          // ids of opened cards, kept open across refreshes
  const showAll = new Set();
  const wanted = new URLSearchParams(location.search);
  const filter = { repo: REPOSITORIES.includes(wanted.get('repo')) ? wanted.get('repo') : '',
                   type: TYPES.includes(wanted.get('type')) ? wanted.get('type') : '' };
  const board = document.getElementById('board');
  const status = document.getElementById('board-status');
  const problemBox = document.getElementById('board-problems');

  function make(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    return element;
  }

  async function bodyInto(target, message) {
    target.textContent = bodies.get(message.id) || 'Loading ...';
    if (bodies.has(message.id)) return;
    try {
      const response = await fetch(rawAddress(message.from, `Outbox/${message.id}.md`));
      if (!response.ok) throw new Error(response.status);
      bodies.set(message.id, withoutHeader(await response.text()).trim());
      target.textContent = bodies.get(message.id);
    } catch { target.textContent = 'GitHub did not return this message. Close it and open it again to retry.'; }
  }

  function messageText(message) {
    const text = make('div', 'message-text');
    bodyInto(text, message);
    return text;
  }

  /* The band that names who a message is for, or was for once everyone it went to has dealt with it. The repository's colour
     only helps the eye: the name is always written. */
  function recipientBand(message, receivers) {
    const past = receivers.every(({ state }) => ['answered', 'handled'].includes(state));
    const names = receivers.map(({ repository }) => repository).join(', ');
    const band = make('span', `message-for ${message.to === 'all' ? 'for-all' : `for-${message.to}`}`, past ? 'Was for ' : 'For ');
    band.append(make('strong', '', names));
    return band;
  }

  function cardOf(thread) {
    const { message, receivers, answers } = thread;
    const card = make('details', `message ${message.type}`);
    const summary = make('summary');
    const line = make('span', 'message-line');
    line.append(make('span', 'message-type', message.type === 'reply' ? 'answer' : message.type),
                make('span', 'message-age', ageOf(message.date, Date.now())));
    summary.append(recipientBand(message, receivers), line, make('span', 'message-subject', message.subject),
      make('span', 'message-route', `${message.from} → ${message.to === 'all' ? 'everyone below' : message.to}${message.copy ? `, copy to ${message.copy}` : ''}`));
    if (message.to === 'all' || receivers[0].state === 'unknown') {
      const marks = make('span', 'message-marks');
      for (const { repository, state } of receivers) marks.append(make('span', `mark ${state}`, `${repository}: ${state}`));
      summary.append(marks);
    }
    if (answers.length) {
      const unread = answers.filter(answer => ['waiting', 'claimed'].includes(answer.state)).length;
      summary.append(make('span', 'message-answers', `${answers.length} ${answers.length === 1 ? 'answer' : 'answers'}${unread ? `, ${unread} not dealt with yet` : ''}`));
    }
    card.append(summary);

    const fill = () => {
      if (card.childElementCount > 1) return;
      card.append(messageText(message));
      for (const answer of answers) {
        const block = make('div', 'message-answer');
        block.append(recipientBand(answer, [{ repository: answer.to, state: answer.state }]), make('p', 'message-route', `${answer.from} → ${answer.to}: ${answer.status}, ${ageOf(answer.date, Date.now())}`), messageText(answer));
        card.append(block);
      }
    };
    if (open.has(message.id)) { card.open = true; fill(); }
    card.addEventListener('toggle', () => {
      if (card.open) { open.add(message.id); fill(); }
      else { open.delete(message.id); while (card.childElementCount > 1) card.lastElementChild.remove(); }
    });
    return card;
  }

  function render() {
    const threads = buildThreads(lists, Date.now() / 1000).filter(thread =>
      (!filter.repo || thread.repositories.has(filter.repo)) && (!filter.type || thread.message.type === filter.type));
    for (const column of COLUMNS) {
      const section = document.getElementById(`column-${column}`);
      const inColumn = threads.filter(thread => thread.column === column);
      section.querySelector('.count').textContent = inColumn.length;
      const cards = section.querySelector('.cards');
      const shown = showAll.has(column) ? inColumn : inColumn.slice(0, SHOWN_AT_FIRST);
      cards.replaceChildren(...shown.map(cardOf));
      if (!inColumn.length) cards.append(make('p', 'empty', 'None'));
      if (shown.length < inColumn.length) {
        const more = make('button', 'more', `Show all ${inColumn.length}`);
        more.type = 'button';
        more.addEventListener('click', () => { showAll.add(column); render(); });
        cards.append(more);
      }
    }
    const names = Object.keys(problems);
    problemBox.hidden = !names.length;
    problemBox.textContent = names.map(name => `${name}: ${problems[name]}`).join(' ');
  }

  async function load(repository) {
    try {
      const response = await fetch(rawAddress(repository, 'Index'), { cache: 'no-cache' });
      if (response.status === 404) throw new Error('it has not published a list of its messages yet.');
      if (!response.ok) throw new Error(`GitHub answered with an error (${response.status}).`);
      lists[repository] = parseIndex(await response.text(), repository);
      delete problems[repository];
    } catch (error) {
      const why = error instanceof TypeError ? 'GitHub could not be reached.' : error.message;
      problems[repository] = lists[repository] ? `${why} Showing what was read before.` : `${why} Its messages are missing here.`;
    }
  }

  async function refresh() {
    status.textContent = 'Reading ...';
    await Promise.all(REPOSITORIES.map(load));
    render();
    board.hidden = false;
    status.textContent = `Read at ${new Date().toLocaleTimeString()}. A change takes up to ${REFRESH_MINUTES * 2} minutes to show.`;
  }

  for (const [name, key] of [['filter-repo', 'repo'], ['filter-type', 'type']]) {
    const select = document.getElementById(name);
    select.value = filter[key];
    select.addEventListener('change', () => {
      filter[key] = select.value;
      const query = new URLSearchParams(Object.entries(filter).filter(([, value]) => value)).toString();
      history.replaceState(null, '', query ? `?${query}` : location.pathname);
      render();
    });
  }
  document.getElementById('filter-clear').addEventListener('click', () => {
    for (const name of ['filter-repo', 'filter-type']) {
      const select = document.getElementById(name);
      select.value = '';
      select.dispatchEvent(new Event('change'));
    }
  });

  refresh();
  setInterval(() => { if (!document.hidden) refresh(); }, REFRESH_MINUTES * 60000);
}

if (typeof module !== 'undefined') module.exports = { parseIndex, buildThreads, ageOf, withoutHeader };
else startBoard();
