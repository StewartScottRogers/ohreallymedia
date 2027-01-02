'use strict';
// The guard's side of the disk watcher: starts one for the session and collects what it noted.

const fs = require('fs');
const os = require('os');
const path = require('path');
const crypto = require('crypto');
const { spawn } = require('child_process');

const home = () => process.env.AGENTJIG_HOME || path.join(os.homedir(), '.agentjig');
// The session's ID comes from the host and names files, so only plain characters of it are used.
const name = input => String(input.session_id || 'unknown').replace(/[^\w-]/g, '').slice(0, 64) || 'unknown';
const files = input => {
  const base = path.join(home(), 'watch', name(input));
  return { state: `${base}.json`, notes: `${base}.notes` };
};

function switchedOff() {
  const allOff = path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), '.local', 'share'), 'darkfactory', 'tools-off');
  return process.env.AGENTJIG_OFF === '1' || fs.existsSync(allOff)
    || ['off-disk-watch', 'off-disk-guard'].some(file => fs.existsSync(path.join(home(), file)));
}

// A change of the watcher or of the host starts its count of failures again.
const key = () => crypto.createHash('sha256').update(process.env.AI_AGENT || '')
  .update(fs.readFileSync(path.join(__dirname, 'watch.js'))).digest('hex');

function failures() {
  try {
    const saved = JSON.parse(fs.readFileSync(path.join(home(), 'disk-watch.failures'), 'utf8'));
    return saved.key === key() ? saved.count : 0;
  } catch {
    return 0;
  }
}

function takeNotes(input) {
  const { notes } = files(input);
  if (!fs.existsSync(notes)) return '';
  const text = fs.readFileSync(notes, 'utf8').trim().split('\n').join(' ');
  fs.rmSync(notes, { force: true });
  return text;
}

function note(input, text) {
  const { notes } = files(input);
  fs.mkdirSync(path.dirname(notes), { recursive: true });
  fs.appendFileSync(notes, `AgentJig disk watcher: ${text}\n`);
}

// Says once in a session why nothing is watching.
function onceOnly(input, why) {
  const { state } = files(input);
  const seen = `${state}.said`;
  if (fs.existsSync(seen)) return '';
  fs.mkdirSync(path.dirname(seen), { recursive: true });
  fs.writeFileSync(seen, '');
  return `AgentJig disk watcher is not watching: ${why}. A build that fills the disk is not ended.`;
}

// Starts the watcher, unless one already runs for this session. Returns what to say when it cannot.
function start(input) {
  if (switchedOff()) return '';
  if (process.platform !== 'win32') return onceOnly(input, 'it works on Windows only');
  const claude = Number(process.env.CLAUDE_PID);
  if (!(claude > 0)) return onceOnly(input, 'Claude Code did not give the number of its process');
  if (failures() >= 3) return onceOnly(input, `it failed three times in a row; delete ${path.join(home(), 'disk-watch.failures')} to try again`);
  if (!fs.existsSync(path.join(__dirname, 'watch.js'))) return onceOnly(input, 'watch.js is missing');

  const { state } = files(input);
  fs.mkdirSync(path.dirname(state), { recursive: true });
  try {
    // A watcher writes the time at every reading; an old time means that it is gone.
    if (Date.now() - fs.statSync(state).mtimeMs < 60000) return '';
  } catch { /* none yet */ }
  fs.writeFileSync(state, '{}');
  spawn(process.execPath, [path.join(__dirname, 'watch.js'), String(claude), name(input), String(Date.now())], {
    detached: true,
    stdio: 'ignore',
    windowsHide: true,
  }).unref();
  return '';
}

module.exports = { home, files, switchedOff, key, failures, takeNotes, note, start };
