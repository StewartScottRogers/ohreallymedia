'use strict';
// The compatibility test kit (ohreallymedia, Standards/Compatibility.md): proves that a hook behind compat/door.js
// never takes Claude Code down.
//
//   node compat/kit.js <tool folder>...
//   node compat/kit.js --all <folder of tool folders>
//
// A tool's tool.json has: name (its folder's name), version, kind (guard or helper), entry, timeoutMs, testedOn,
// sample (a host input that makes it do its work) and needs (the fields of that input it cannot work without).

const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

const door = path.join(__dirname, 'door.js');
// A guard stands in front of every command, so it must be quicker than a helper.
const LONGEST = { guard: 10000, helper: 60000 };

// The releases we support; a tool must have been tried on at least one of them.
const { supported } = JSON.parse(fs.readFileSync(path.join(__dirname, 'hosts.json'), 'utf8'));

const faults = {
  'a crash': 'throw new Error("injected crash");',
  'a garbage reply': 'console.log("garbage");',
  'a hang': 'setInterval(() => {}, 1000);',
  'a missing file': null,
};

function check(folder) {
  const problems = [];
  const name = path.basename(path.resolve(folder));
  let tool;
  try {
    tool = JSON.parse(fs.readFileSync(path.join(folder, 'tool.json'), 'utf8'));
  } catch (error) {
    return [`tool.json cannot be read: ${error.message}`];
  }
  if (tool.name !== name) problems.push(`tool.json: name must be the folder's name, ${name}`);
  if (!/^\d+\.\d+\.\d+$/.test(tool.version)) problems.push('tool.json: version must look like 1.2.3');
  if (!['guard', 'helper'].includes(tool.kind)) problems.push('tool.json: kind must be guard or helper');
  const longest = LONGEST[tool.kind] || LONGEST.guard;
  if (!(tool.timeoutMs > 0 && tool.timeoutMs <= longest)) problems.push(`tool.json: timeoutMs must be 1 to ${longest}`);
  if (!Array.isArray(tool.testedOn) || !tool.testedOn.length) problems.push('tool.json: testedOn must record a host release');
  else if (!tool.testedOn.some(one => supported.includes(/^claude-code (\d+\.\d+\.\d+)/.exec(one)?.[1]))) {
    problems.push(`tool.json: testedOn names no supported release (${supported.join(', ')})`);
  }
  if (!tool.sample) problems.push('tool.json: sample is missing');
  if (!Array.isArray(tool.needs) || !tool.needs.length) problems.push('tool.json: needs must name at least one field');
  if (!tool.entry || !fs.existsSync(path.join(folder, tool.entry))) problems.push('tool.json: entry is not a file of the tool');
  if (problems.length) return problems;

  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'kit-'));
  let made = 0;

  // A copy of the tool, to break without touching the real one.
  function copy(change) {
    const to = path.join(temp, String(++made), name);
    fs.cpSync(folder, to, { recursive: true });
    if (change) change(to);
    return to;
  }

  // Calls the tool as the host does.
  function call(where, input, home, env = {}) {
    const started = Date.now();
    const run = spawnSync(process.execPath, [door, where], {
      input: JSON.stringify(input),
      env: { ...process.env, CLAUDE_PROJECT_DIR: '', CLAUDE_PID: '', AGENTJIG_OFF: '', AGENTJIG_HOME: home, LOCALAPPDATA: home, ...env },
      encoding: 'utf8',
      timeout: LONGEST.helper * 2,
    });
    let answer = null;
    let garbled = false;
    try { answer = run.stdout ? JSON.parse(run.stdout) : null; } catch { garbled = true; }
    return { status: run.status, answer, garbled, ms: Date.now() - started };
  }

  const blocks = answer => answer?.hookSpecificOutput?.permissionDecision !== undefined
    || answer?.decision === 'block' || answer?.continue === false;
  const newHome = () => path.join(temp, `home-${++made}`);

  // The host carries on, and is told which tool is off line.
  function expectOffLine(what, result) {
    if (result.status !== 0) problems.push(`${what}: exit code ${result.status}`);
    if (result.garbled) problems.push(`${what}: the host got a reply it cannot read`);
    if (blocks(result.answer)) problems.push(`${what}: the host was blocked`);
    if (!String(result.answer?.systemMessage).includes(`${name} is off line`)) problems.push(`${what}: no message that ${name} is off line`);
  }

  try {
    const healthy = call(copy(), tool.sample, newHome());
    if (healthy.status !== 0 || healthy.garbled || String(healthy.answer?.systemMessage).includes('off line')) {
      problems.push(`the sample does not work: ${healthy.answer?.systemMessage || `exit code ${healthy.status}`}`);
    }

    for (const [what, code] of Object.entries(faults)) {
      const broken = copy(to => {
        fs.writeFileSync(path.join(to, 'tool.json'), JSON.stringify({ ...tool, timeoutMs: Math.min(tool.timeoutMs, 1000) }));
        if (code === null) fs.rmSync(path.join(to, tool.entry));
        else fs.writeFileSync(path.join(to, tool.entry), code);
      });
      const home = newHome();
      const first = call(broken, tool.sample, home);
      expectOffLine(what, first);
      if (first.ms > LONGEST.guard) problems.push(`${what}: the host waited ${first.ms} ms`);
      if (what === 'a crash') {
        call(broken, tool.sample, home);
        call(broken, tool.sample, home);
        const fourth = call(broken, tool.sample, home);
        if (fourth.status !== 0 || fourth.answer !== null) problems.push('after three failures it did not turn itself off');
      }
    }

    // A watcher beside the tool must not be able to change what the tool answers.
    if (tool.watcher) {
      for (const [what, code] of [['a missing watcher', null], ['a crashing watcher', faults['a crash']]]) {
        const broken = copy(to => {
          if (code === null) fs.rmSync(path.join(to, tool.watcher), { force: true });
          else fs.writeFileSync(path.join(to, tool.watcher), code);
        });
        const result = call(broken, tool.sample, newHome(), { CLAUDE_PID: String(process.pid) });
        if (result.status !== 0 || result.garbled || String(result.answer?.systemMessage).includes('off line')) {
          problems.push(`${what}: the tool no longer works`);
        } else if (blocks(result.answer) !== blocks(healthy.answer)) {
          problems.push(`${what}: the tool decides differently`);
        }
      }
    }

    for (const field of tool.needs) {
      const input = structuredClone(tool.sample);
      const parts = field.split('.');
      const last = parts.pop();
      const parent = parts.reduce((object, part) => object?.[part], input);
      if (parent?.[last] === undefined) {
        problems.push(`tool.json: needs ${field}, which the sample does not have`);
        continue;
      }
      delete parent[last];
      expectOffLine(`a host without ${field}`, call(copy(), input, newHome()));
    }

    // Settings saved by an older version of the tool still read.
    if (tool.settings) {
      let schema;
      try { schema = JSON.parse(fs.readFileSync(path.join(folder, tool.settings), 'utf8')).schema; } catch { /* said below */ }
      if (!(Number.isInteger(schema) && schema >= 1)) problems.push(`${tool.settings}: needs a schema number`);
      for (let old = 1; old <= schema; old++) {
        const saved = path.join(folder, 'saved', `${old}.json`);
        if (!fs.existsSync(saved)) {
          problems.push(`saved/${old}.json is missing: keep settings of each schema to test that they read`);
          continue;
        }
        const result = call(copy(to => fs.copyFileSync(saved, path.join(to, tool.settings))), tool.sample, newHome());
        if (result.status !== 0 || result.garbled || String(result.answer?.systemMessage).includes('off line')) {
          problems.push(`settings of schema ${old} no longer read: ${result.answer?.systemMessage || `exit code ${result.status}`}`);
        }
      }
    }

    const off = call(copy(), tool.sample, newHome(), { AGENTJIG_OFF: '1' });
    if (off.status !== 0 || off.answer !== null) problems.push('AGENTJIG_OFF=1 did not turn it off');

    const home = newHome();
    fs.mkdirSync(path.join(home, 'darkfactory'), { recursive: true });
    fs.writeFileSync(path.join(home, 'darkfactory', 'tools-off'), '');
    const filed = call(copy(), tool.sample, home);
    if (filed.status !== 0 || filed.answer !== null) problems.push('the file for all tools did not turn it off');
  } finally {
    fs.rmSync(temp, { recursive: true, force: true });
  }
  return problems;
}

function main(args) {
  const folders = args[0] === '--all'
    ? fs.readdirSync(args[1], { withFileTypes: true }).filter(entry => entry.isDirectory()).map(entry => path.join(args[1], entry.name))
    : args;
  if (!folders.length) {
    console.log('No tool to check.');
    return 1;
  }
  let bad = 0;
  for (const folder of folders) {
    const problems = check(folder);
    console.log(`${folder}: ${problems.length ? 'FAILS' : 'passes'}`);
    for (const problem of problems) console.log(`  ${problem}`);
    if (problems.length) bad += 1;
  }
  return bad ? 1 : 0;
}

process.exitCode = main(process.argv.slice(2));
