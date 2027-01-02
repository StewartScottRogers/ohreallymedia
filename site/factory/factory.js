/* The factory tour's live parts, and the invitation to it on other pages.
   Everything is read from files the factories publish, and only ever put on the page as text, never as HTML.
   A part that cannot be read keeps the wording build.py gave it. */
'use strict';

const FACTORIES = document.currentScript.dataset.factories.split(' ');
const WITH_BOARD = document.currentScript.dataset.boards.split(' ');   // these publish status.json
const MESSAGE_SENDERS = (document.currentScript.dataset.senders || '').split(' ').filter(Boolean);   // the tour only; from messages/repositories.json
const REFRESH_MINUTES = 5;         // GitHub keeps a copy of each file for about as long
const QUIET_AFTER_MINUTES = 30;    // a factory that has not reported for this long is not counted as working
const MESSAGES_SHOWN = 5;

const rawAddress = (repository, path) => `https://raw.githubusercontent.com/StewartScottRogers/${repository}/${path}`;
const pagesAddress = (factory, path) => `https://stewartscottrogers.github.io/${factory}/${path}`;
const byId = id => document.getElementById(id);
const minutesSince = date => Math.max(0, Math.floor((Date.now() - Date.parse(date)) / 60000));
const counted = (count, unit) => `${count.toLocaleString()} ${unit}${count === 1 ? '' : 's'}`;

function make(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

function lengthOf(minutes) {
  if (minutes < 60) return `${minutes} min`;
  if (minutes < 60 * 24) return `${Math.floor(minutes / 60)} h ${minutes % 60} min`;
  return counted(Math.floor(minutes / 60 / 24), 'day');
}

async function read(address) {
  const response = await fetch(address);
  if (!response.ok) throw new Error(`${address} answered ${response.status}`);
  return response;
}

/* Runs one reader for each name; the answers come back as { name: answer }, without the ones that failed. */
async function readEach(names, reader) {
  const answers = {};
  await Promise.all(names.map(async name => {
    try { answers[name] = await reader(name); } catch (problem) { console.warn(`Factory tour, ${name}: ${problem.message}`); }
  }));
  return answers;
}

/* The floor */
const floorReports = {};

const isWorking = report => report.state === 'running' && minutesSince(report.publishedAt) < QUIET_AFTER_MINUTES;
const lanesWithTasks = report => (report.lanes || []).filter(lane => lane.task);

function laneRow(lane, working) {
  const row = make('li', 'lane');
  const elapsed = working && lane.taskStartedAt ? `${lengthOf(minutesSince(lane.taskStartedAt))} so far` : '';
  row.append(make('span', 'lane-title', lane.title || lane.task),
             make('span', 'lane-facts', [lane.task, elapsed].filter(Boolean).join(', ')));
  return row;
}

function renderFloor() {
  const reports = Object.values(floorReports);
  if (!reports.length) return;
  const taskCount = reports.filter(isWorking).reduce((sum, report) => sum + lanesWithTasks(report).length, 0);

  const invitation = byId('invitation-live');
  if (invitation && taskCount) invitation.textContent = `${counted(taskCount, 'task')} being worked on right now.`;
  if (!byId('floor')) return;

  byId('floor-count').replaceChildren(...(taskCount
    ? [make('b', '', taskCount), ` ${taskCount === 1 ? 'task' : 'tasks'} being worked on right now`]
    : ['The factories are between shifts. This is the last work they reported.']));
  for (const [factory, report] of Object.entries(floorReports)) {
    const line = byId(`line-${factory}`);
    const lanes = lanesWithTasks(report);
    const working = isWorking(report);
    line.classList.toggle('quiet', !working);
    const rows = lanes.map(lane => laneRow(lane, working));
    if (!working) rows.unshift(make('li', 'lane-note', `Not running now. Last report ${lengthOf(minutesSince(report.publishedAt))} ago.`));
    else if (!lanes.length) rows.push(make('li', 'lane-note', 'Choosing the next tasks.'));
    line.querySelector('.lanes').replaceChildren(...rows);
  }
}

async function refreshFloor() {
  Object.assign(floorReports, await readEach(WITH_BOARD, async factory => {
    const report = await (await read(rawAddress(factory, 'board/status.json'))).json();
    if (report.schema !== 1) throw new Error(`status.json has schema ${report.schema}, which this page does not know`);
    return report;
  }));
  renderFloor();
}

/* Inspection: the coverage page's own summary cards, such as "100%" over "lines covered (10 of 10)",
   or the row "Total" of a page without cards, which says nothing about its libraries. */
async function showInspection() {
  // One gate for each coverage page: a factory's, or that of a part of it. Its link is the page to read.
  const gates = [...document.querySelectorAll('.gate')].map(gate => gate.id.replace('gate-', ''));
  const summaries = await readEach(gates, async factory => {
    const coverage = new DOMParser().parseFromString(await (await read(byId(`gate-${factory}`).href)).text(), 'text/html');
    const cards = [...coverage.querySelectorAll('.card')].map(card =>
      ({ value: card.querySelector('.n')?.textContent.trim(), label: card.querySelector('.l')?.textContent.trim() || '' }));
    const lines = cards.find(card => card.label.startsWith('lines covered'))?.label.match(/([\d,]+) of ([\d,]+)/);
    const libraries = cards.find(card => card.label.startsWith('libraries meeting'))?.value?.match(/([\d,]+) \/ ([\d,]+)/);
    const total = [...coverage.querySelectorAll('tr')].find(row => row.cells[0]?.textContent.trim() === 'Total');
    const totalLines = total?.cells[1]?.textContent.match(/([\d,]+) of ([\d,]+)/);
    if (!cards.length && totalLines) return { lines: totalLines };
    if (!lines || !libraries) throw new Error('its coverage page has no summary this page can read');
    return { lines, libraries };
  });
  for (const [factory, { lines, libraries }] of Object.entries(summaries)) {
    const gate = byId(`gate-${factory}`);
    // Counts, not the page's percentage: that rounds, so one missed line in 149,195 would still read as 100%.
    gate.querySelector('.gate-lines').textContent =
      `${[lines[1], lines[2]].map(count => Number(count.replaceAll(',', '')).toLocaleString()).join(' of ')} lines tested`;
    if (!libraries) continue;
    gate.querySelector('.gate-detail').textContent = `${libraries[1]} of ${libraries[2]} libraries pass every check.`;
    gate.classList.toggle('missed', libraries[1] !== libraries[2]);
  }
}

/* The mail room: lines of Outbox, id, from, to, copy, type, replyTo, status, date, subject. Answers and tests of the link are left out. */
async function showMail() {
  const outboxes = await readEach(MESSAGE_SENDERS, async sender =>
    (await (await read(rawAddress(sender, 'messages/Index'))).text()).split('\n')
      .map(line => line.split('\t'))
      .filter(([kind]) => kind === 'Outbox')
      .map(([, , from, to, , type, , , date, subject]) => ({ from, to, type, date, subject }))
      .filter(message => message.subject && message.type !== 'reply' && !/^test\b/i.test(message.subject)));
  const latest = Object.values(outboxes).flat().sort((a, b) => b.date.localeCompare(a.date)).slice(0, MESSAGES_SHOWN);
  if (!latest.length) return;
  byId('mail-latest').replaceChildren(...latest.map(({ from, to, date, subject }) => {
    const item = make('li');
    item.append(make('span', 'mail-route', `${from} to ${to === 'all' ? 'everyone' : to}, ${lengthOf(minutesSince(date))} ago`),
                make('span', 'mail-subject', subject));
    return item;
  }));
}

/* The film: each factory's own counts, and their sum when all of them answered */
const daysBetween = (first, last) => Math.round((last - first) / 86400) + 1;   // as the factories' own pages count

async function showStatistics() {
  const statistics = await readEach(FACTORIES, async factory => (await read(pagesAddress(factory, 'stats.json'))).json());
  for (const [factory, { commits, firstCommit, lastCommit }] of Object.entries(statistics)) {
    byId(`film-${factory}`).textContent = `${counted(commits, 'commit')} in ${counted(daysBetween(firstCommit, lastCommit), 'day')}.`;
  }
  const all = Object.values(statistics);
  if (all.length !== FACTORIES.length) return;
  const sum = key => all.reduce((total, factory) => total + (factory[key] ?? 0), 0);
  const days = daysBetween(Math.min(...all.map(f => f.firstCommit)), Math.max(...all.map(f => f.lastCommit)));
  const totals = [[days, 'days'], [sum('commits'), 'commits'], [sum('tasksDone'), 'tasks done'],
                  [sum('tests'), 'unit tests'], [sum('csharpLines'), 'lines of C#']];
  byId('totals').replaceChildren(...totals.map(([value, label]) => {
    const total = make('div');
    total.append(make('dt', '', label), make('dd', '', value.toLocaleString()));
    return total;
  }));
  byId('totals').hidden = false;
}

refreshFloor();
setInterval(() => { if (!document.hidden) refreshFloor(); }, REFRESH_MINUTES * 60000);
if (byId('floor')) {
  setInterval(renderFloor, 60000);   // keeps the running times right between reports
  showInspection();
  showMail();
  showStatistics();
}
