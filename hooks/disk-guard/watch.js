'use strict';
// The disk watcher: one per session, detached. Under the lower limit it ends the session's own listed builds.
//   node watch.js <Claude Code's process number> <session> <time it was asked for>
// What it may end is decided in choose.js. Design/disk-watcher.md says what it does not cover.

const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { choose } = require('./choose.js');
const { freeGB } = require('./free.js');
const session = require('./session.js');

const [claudePid, name, since] = [Number(process.argv[2]), process.argv[3], Number(process.argv[4])];
const input = { session_id: name };
const every = Number(process.env.AGENTJIG_WATCH_MS) || 15000;
const told = new Set();
let claude = null;
let readings = 0;
let failed = 0;

// Every process with its parent, its start and its command line. The command lines stay in memory only.
function processes() {
  const script = '[Console]::OutputEncoding = [Text.Encoding]::UTF8; Get-CimInstance Win32_Process | ForEach-Object { '
    + '@{ pid = $_.ProcessId; parent = $_.ParentProcessId; name = $_.Name; line = $_.CommandLine; '
    + 'started = if ($_.CreationDate) { ([DateTimeOffset] $_.CreationDate).ToUnixTimeMilliseconds() } else { 0 } } '
    + '} | ConvertTo-Json -Compress';
  const out = execFileSync('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', script], {
    encoding: 'utf8', timeout: 30000, windowsHide: true, maxBuffer: 64 * 1024 * 1024,
  });
  const list = JSON.parse(out);
  if (!Array.isArray(list) || !list.length) throw new Error('the process list is empty');
  return list;
}

const alive = pid => { try { process.kill(pid, 0); return true; } catch (error) { return error.code === 'EPERM'; } };

function finish() {
  fs.rmSync(session.files(input).state, { force: true });
  process.exit(0);
}

// The session's Claude Code, by number and start time.
function find(list) {
  const found = list.find(one => one.pid === claudePid);
  if (!claude) {
    if (!found || !found.started || found.started > since) throw new Error('the session\'s process cannot be identified');
    claude = { pid: claudePid, started: found.started };
  } else if (!found || found.started !== claude.started) {
    finish();
  }
}

// Removing the tool takes its files away from under a running watcher. That is not a failure.
const removed = () => ['watch.js', 'rules.json'].some(file => !fs.existsSync(path.join(__dirname, file)));

function reading() {
  if (session.switchedOff() || removed() || !alive(claudePid)) finish();
  const { state } = session.files(input);
  fs.mkdirSync(path.dirname(state), { recursive: true });
  fs.writeFileSync(state, JSON.stringify({ watcher: process.pid, claude: claudePid }));

  const rules = JSON.parse(fs.readFileSync(path.join(__dirname, 'rules.json'), 'utf8'));
  const free = freeGB();
  if (!Number.isFinite(free)) throw new Error('the free space cannot be read');
  // The process list is read at the start, now and then to see that the session is the same, and when space is low.
  const low = free < rules.stopGB;
  if (claude && !low && ++readings % 20 !== 0) return;
  const list = processes();
  find(list);
  if (!low) return;

  const first = choose(list, claude, since, rules.heavy);
  for (const one of first.unknown) {
    if (told.has(one.pid)) continue;
    told.add(one.pid);
    session.note(input, `process ${one.pid} runs "${one.command}" and cannot be traced to a session, so it was left running.`);
  }
  if (!first.end.length) return;

  // Read again just before ending, so that a number that has changed hands is left alone.
  const again = processes();
  find(again);
  const still = choose(again, claude, since, rules.heavy).end
    .filter(one => first.end.some(before => before.pid === one.pid && before.started === one.started));
  const ended = still.filter(one => { try { process.kill(one.pid); return true; } catch { return false; } });
  if (ended.length) {
    session.note(input, `${free.toFixed(1)} GB free, under ${rules.stopGB} GB. Ended `
      + `${ended.map(one => `process ${one.pid} ("${one.command}")`).join(', ')}. Nothing was deleted. Free space before trying again.`);
  }
}

function loop() {
  try {
    reading();
    failed = 0;
    // Only failures in a row count.
    fs.rmSync(path.join(session.home(), 'disk-watch.failures'), { force: true });
  } catch (error) {
    if (removed()) finish(); // removed in the middle of a reading
    failed += 1;
    // Only the first line of the error: a command line must never reach a file.
    const why = error.message.split('\n')[0].slice(0, 200).replace(/Command failed:.*/, 'the process list cannot be read');
    session.note(input, `it ended nothing, because ${why}.`);
    try {
      fs.writeFileSync(path.join(session.home(), 'disk-watch.failures'),
        JSON.stringify({ key: session.key(), count: session.failures() + 1 }));
    } catch { /* the note above still says it */ }
    if (failed >= 3 || session.failures() >= 3) finish();
  }
  setTimeout(loop, every);
}

loop();
