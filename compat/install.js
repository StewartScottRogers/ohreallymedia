'use strict';
// Puts one of our hooks into a project, or takes it out again.
//
//   node compat/install.js <tool> <project folder>
//   node compat/install.js <tool> <project folder> --remove
//
// It changes only this tool's entries in .claude/settings.json. A tool.json has `hook`: event, matcher, timeout and,
// when the tool stands in for a command that was there before, `instead`, which removing it puts back.

const fs = require('fs');
const path = require('path');

const here = path.resolve(__dirname, '..');

// The files a project needs: the front door and the kit, and the tool without its tests.
function files(name) {
  const list = folder => fs.readdirSync(path.join(here, folder), { withFileTypes: true })
    .filter(entry => entry.isFile() && !/(^|\.)test\.js$/.test(entry.name))
    .map(entry => `${folder}/${entry.name}`);
  return { shared: list('compat'), own: list(`hooks/${name}`) };
}

function main(name, project, remove) {
  const tool = JSON.parse(fs.readFileSync(path.join(here, 'hooks', name, 'tool.json'), 'utf8'));
  const { event, matcher, timeout, statusMessage, instead } = tool.hook;
  const target = path.resolve(project);
  if (!fs.statSync(target).isDirectory()) throw new Error(`${project} is not a folder`);
  const settingsFile = path.join(target, '.claude', 'settings.json');
  const before = fs.existsSync(settingsFile) ? fs.readFileSync(settingsFile, 'utf8') : '';
  const settings = before ? JSON.parse(before) : {};
  const command = `node "$CLAUDE_PROJECT_DIR/compat/door.js" "$CLAUDE_PROJECT_DIR/hooks/${name}"`;
  const mine = hook => String(hook.command).includes(`/hooks/${name}"`);
  const was = hook => instead && hook.command === instead.command;

  const groups = settings.hooks?.[event] || [];
  const present = groups.some(group => group.hooks.some(mine));
  const ours = { type: 'command', command, timeout, ...(statusMessage && { statusMessage }) };

  if (!remove) {
    const copy = files(name);
    for (const file of [...copy.shared, ...copy.own]) {
      const to = path.join(target, file);
      if (path.resolve(here, file) === to) continue;
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(path.join(here, file), to);
    }
    if (present) {
      // An older copy of our entry is brought up to date.
      for (const group of groups) group.hooks = group.hooks.map(hook => (mine(hook) ? ours : hook));
    } else {
      const old = groups.find(group => group.hooks.some(was));
      if (old) old.hooks = old.hooks.map(hook => (was(hook) ? ours : hook));
      else groups.push({ matcher, hooks: [ours] });
    }
  } else if (present) {
    for (const group of groups) {
      group.hooks = group.hooks.flatMap(hook => (mine(hook) ? (instead ? [instead] : []) : [hook]));
    }
  }

  const kept = groups.filter(group => group.hooks.length);
  settings.hooks = { ...settings.hooks, [event]: kept };
  if (!kept.length) delete settings.hooks[event];
  if (!Object.keys(settings.hooks).length) delete settings.hooks;
  if (JSON.stringify(settings) !== JSON.stringify(before ? JSON.parse(before) : {})) {
    fs.mkdirSync(path.dirname(settingsFile), { recursive: true });
    fs.writeFileSync(settingsFile, `${JSON.stringify(settings, null, 2)}\n`);
  }

  if (remove && target !== here) deleteFiles(name, target);
  return remove
    ? (present ? `Removed ${name} from ${target}.` : `${name} is not in ${target}.`)
    : (present ? `${name} was already in ${target}; its files are up to date.` : `Installed ${name} in ${target}.`);
}

// Deletes the files that installing copied, each by name, and the folders that are then empty.
function deleteFiles(name, target) {
  const copy = files(name);
  const hooks = path.join(target, 'hooks');
  const others = fs.existsSync(hooks)
    && fs.readdirSync(hooks).some(other => other !== name && fs.existsSync(path.join(hooks, other, 'tool.json')));
  const gone = others ? copy.own : [...copy.own, ...copy.shared];
  for (const file of gone) fs.rmSync(path.join(target, file), { force: true });
  for (const folder of [`hooks/${name}`, 'hooks', 'compat']) {
    const full = path.join(target, folder);
    if (fs.existsSync(full) && !fs.readdirSync(full).length) fs.rmdirSync(full);
  }
}

const [name, project, option] = process.argv.slice(2);
if (!/^[a-z0-9-]+$/.test(name || '') || !project || (option && option !== '--remove')) {
  console.error('Usage: node compat/install.js <tool> <project folder> [--remove]');
  process.exitCode = 2;
} else {
  console.log(main(name, project, option === '--remove'));
}
