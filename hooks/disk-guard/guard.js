'use strict';
// Disk guard: refuses to start a big build or image pull when the system drive is low. Called by compat/door.js.

const fs = require('fs');
const path = require('path');

// Splits a command line into simple commands, each a list of words. Quoted text stays one word.
function commands(line) {
  const all = [[]];
  let word = null;
  let quote = '';
  const end = () => { if (word !== null) all[all.length - 1].push(word); word = null; };
  for (const c of line) {
    if (quote) {
      if (c === quote) quote = ''; else word += c;
    } else if (c === '"' || c === "'") {
      quote = c;
      word = word || '';
    } else if (';|&\n(){}'.includes(c)) {
      end();
      all.push([]);
    } else if (/\s/.test(c)) {
      end();
    } else {
      word = (word || '') + c;
    }
  }
  end();
  return all.filter(words => words.length);
}

// Options that take the next word as their value.
const withValue = new Set(['--context', '-c', '-H', '--host', '--config', '-l', '--log-level', '-f', '--file',
  '-p', '--project-name', '--project-directory', '--profile', '--builder', '--manifest-path']);

function heavy(line, rules) {
  for (const words of commands(line)) {
    let i = 0;
    while (i < words.length && (/^\w+=/.test(words[i]) || ['sudo', 'time', 'env', 'nice', 'nohup', 'exec'].includes(words[i]))) i++;
    if (i >= words.length) continue;
    const program = words[i].split(/[\\/]/).pop().toLowerCase().replace(/\.(exe|cmd|bat)$/, '');
    if (!Object.hasOwn(rules, program)) continue;
    const rest = words.slice(i + 1);
    const plain = [];
    for (let j = 0; j < rest.length; j++) {
      if (withValue.has(rest[j])) j++;
      else if (!rest[j].startsWith('-')) plain.push(rest[j].toLowerCase());
    }
    for (const rule of rules[program]) {
      const hit = rule === '*' || (rule.startsWith('-')
        ? rest.includes(rule)
        : rule.split(' ').every((part, k) => plain[k] === part));
      if (hit) return rule === '*' ? program : `${program} ${rule}`;
    }
  }
  return null;
}

function freeGB() {
  if (process.env.AGENTJIG_FREE_GB) return Number(process.env.AGENTJIG_FREE_GB);
  const drive = process.platform === 'win32' ? `${process.env.SystemDrive || 'C:'}\\` : '/';
  const disk = fs.statfsSync(drive);
  return (disk.bavail * disk.bsize) / 2 ** 30;
}

function main() {
  const input = JSON.parse(fs.readFileSync(0, 'utf8'));
  const call = input.tool_input;
  if (!call) throw new Error('the host sent no tool_input');
  if (typeof call.command !== 'string') {
    if (input.tool_name === 'Monitor') return; // a Monitor that watches a socket runs no command
    throw new Error('the host sent no command');
  }

  const rules = JSON.parse(fs.readFileSync(path.join(__dirname, 'rules.json'), 'utf8'));
  if (rules.schema !== 1) throw new Error(`rules.json has schema ${rules.schema}, which this version cannot read`);
  const found = heavy(call.command, rules.heavy);
  if (!found) return;
  const free = freeGB();
  if (!Number.isFinite(free)) throw new Error('the free space cannot be read');
  if (free >= rules.minFreeGB) return;

  process.stdout.write(JSON.stringify({
    hookSpecificOutput: {
      hookEventName: 'PreToolUse',
      permissionDecision: 'deny',
      permissionDecisionReason: `AgentJig disk-guard: "${found}" was not started. The system drive has `
        + `${free.toFixed(1)} GB free and a build or image pull needs ${rules.minFreeGB} GB. `
        + (free < rules.stopGB ? `Under ${rules.stopGB} GB: also stop any build that is running. ` : '')
        + 'Free some space first. Only the user may override, by creating the file off-disk-guard in the .agentjig '
        + 'folder of their home folder: ask them, and do not create it yourself.',
    },
  }));
}

main();
