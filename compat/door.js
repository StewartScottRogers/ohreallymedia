'use strict';
// The front door of every AgentJig hook (ohreallymedia, Standards/Compatibility.md). The host calls only this file.
// It runs the real tool as a separate process and, on any failure, lets the host carry on and says so.
// Keep it small: it should almost never change.
//
//   node compat/door.js <tool folder>
//
// It always ends with exit code 0, so it can never block by accident. Only a well formed answer of the tool is passed on.

const fs = require('fs');
const os = require('os');
const path = require('path');
const crypto = require('crypto');
const { spawnSync } = require('child_process');

const LIMIT = 3;

// [2, 1, 358] from "claude-code_2-1-358_harness" or "claude-code 2.1.358 on Windows 11".
const release = text => /claude-code[ _](\d+)[.-](\d+)[.-](\d+)/.exec(text || '')?.slice(1).map(Number);
const newer = (a, b) => (a[0] - b[0] || a[1] - b[1] || a[2] - b[2]) > 0;
const home = process.env.AGENTJIG_HOME || path.join(os.homedir(), '.agentjig');
// The one switch for all our tools, whatever they plug into (AgentJig.Herdr reads the same file).
const allOff = path.join(process.env.LOCALAPPDATA || path.join(os.homedir(), '.local', 'share'), 'darkfactory', 'tools-off');

function say(text) {
  process.stdout.write(JSON.stringify({ systemMessage: text }));
}

// Says once, for each newer Claude Code release, that the tool was not tried on it.
function untried(name, tool) {
  const host = release(process.env.AI_AGENT);
  const tried = (tool.testedOn || []).map(release).filter(Boolean);
  if (!host || !tried.length || !tried.every(one => newer(host, one))) return null;
  const seen = path.join(home, `${name}.noted`);
  try {
    if (fs.readFileSync(seen, 'utf8') === host.join('.')) return null;
  } catch { /* not said yet */ }
  try {
    fs.mkdirSync(home, { recursive: true });
    fs.writeFileSync(seen, host.join('.'));
  } catch {
    return null; // rather silent than said at every call
  }
  return `AgentJig ${name} has not been tried on Claude Code ${host.join('.')}. It passed its checks and keeps working.`;
}

function main() {
  const folder = path.resolve(process.argv[2]);
  let name = path.basename(folder);
  const off = () => process.env.AGENTJIG_OFF === '1'
    || fs.existsSync(allOff)
    || fs.existsSync(path.join(home, `off-${name}`));
  if (off()) return;

  const state = path.join(home, `${name}.failures`);
  let key = '';
  let count = 0;
  try {
    // A change of the tool or of the host starts the count again.
    const hash = crypto.createHash('sha256').update(process.env.AI_AGENT || 'unknown host');
    for (const file of fs.readdirSync(folder).sort()) {
      const full = path.join(folder, file);
      if (fs.statSync(full).isFile()) hash.update(file).update(fs.readFileSync(full));
    }
    key = hash.digest('hex');
    const saved = JSON.parse(fs.readFileSync(state, 'utf8'));
    if (saved.key === key) count = saved.count;
  } catch { /* no count yet */ }
  if (count >= LIMIT) return;

  let why;
  try {
    const tool = JSON.parse(fs.readFileSync(path.join(folder, 'tool.json'), 'utf8'));
    const run = spawnSync(process.execPath, [path.join(folder, tool.entry)], {
      input: fs.readFileSync(0),
      timeout: tool.timeoutMs,
      killSignal: 'SIGKILL',
      encoding: 'utf8',
      windowsHide: true,
    });
    if (run.error) why = run.error.code === 'ETIMEDOUT' ? 'it took too long' : run.error.message;
    // Node ends its report of a crash with its own version, so look for the error's line.
    else if (run.status !== 0) why = (run.stderr || '').split('\n').find(line => /^\w*Error\b/.test(line))?.trim() || `it ended with code ${run.status}`;
    else {
      let answer = run.stdout.trim();
      const parsed = answer ? JSON.parse(answer) : {};
      if (parsed === null || typeof parsed !== 'object' || Array.isArray(parsed)) throw new Error('its answer is not an object');
      const note = untried(name, tool);
      if (note) answer = JSON.stringify({ ...parsed, systemMessage: [parsed.systemMessage, note].filter(Boolean).join(' ') });
      if (answer) process.stdout.write(answer);
      if (count) fs.rmSync(state, { force: true });
      return;
    }
  } catch (error) {
    why = error.message;
  }

  count += 1;
  try {
    fs.mkdirSync(home, { recursive: true });
    fs.writeFileSync(state, JSON.stringify({ key, count }));
  } catch { /* the message below still tells the user */ }
  say(`AgentJig ${name} is off line: ${why.slice(0, 300)}. Claude Code works as normal. `
    + (count >= LIMIT
      ? `It failed ${LIMIT} times and is now off until it or Claude Code changes, or you delete ${state}. `
      : '')
    + `To update it, pull AgentJig.Claude; a project with a copy then runs compat/install.js from there again. `
    + `To turn it off, create the file ${path.join(home, `off-${name}`)}.`);
}

try {
  main();
} catch (error) {
  say(`An AgentJig tool is off line: ${error.message}. Claude Code works as normal.`);
}
