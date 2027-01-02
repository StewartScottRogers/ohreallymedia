'use strict';
// Reads a command line, for the guard and for the watcher.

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

// Shell words that a command can follow.
const before = new Set(['if', 'then', 'elif', 'else', 'while', 'until', 'do', '!']);

// Programs and builtins that run the command given to them, each with its options that take the next word.
const wrappers = {
  sudo: ['-u', '-g', '-h', '-p', '-C', '-D', '-r', '-t', '-T', '-U', '-R', '--user', '--group', '--chdir'],
  env: ['-u', '-C', '--unset', '--chdir'],
  nice: ['-n', '--adjustment'],
  timeout: ['-s', '-k', '--signal', '--kill-after'],
  xargs: ['-n', '-P', '-I', '-L', '-s', '-a', '-d', '-E', '--max-args', '--max-procs', '--arg-file', '--delimiter'],
  stdbuf: ['-i', '-o', '-e'],
  time: [], nohup: [], exec: [], command: [], setsid: [], winpty: [],
};

const name = word => word.split(/[\\/]/).pop().toLowerCase().replace(/\.(exe|cmd|bat)$/, '');

// Where the program that does the work is, past assignments, shell words and wrappers.
function start(words) {
  let i = 0;
  for (;;) {
    while (i < words.length && (/^\w+=/.test(words[i]) || before.has(words[i]))) i++;
    if (i >= words.length || !Object.hasOwn(wrappers, name(words[i]))) return i;
    const wrapper = name(words[i++]);
    // `command -v docker` asks where docker is and runs nothing.
    if (wrapper === 'command' && /^-[vV]$/.test(words[i])) return words.length;
    while (i < words.length && words[i].startsWith('-')) i += wrappers[wrapper].includes(words[i]) ? 2 : 1;
    if (wrapper === 'timeout') i++; // how long
  }
}

function heavy(line, rules) {
  for (const words of commands(line)) {
    const i = start(words);
    if (i >= words.length) continue;
    const program = name(words[i]);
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

module.exports = { heavy };
