'use strict';
// Which processes the disk watcher may end. No reading and no ending happens here.
//
// A process is { pid, parent, started, name, line }, with `started` in milliseconds.

const { heavy } = require('./commands.js');

// The parents of a process up to the top. A parent younger than its child is another process with an old number.
function parents(process, byPid) {
  const chain = [];
  let at = process;
  for (;;) {
    const up = byPid.get(at.parent);
    if (!up || up.started > at.started || up === process || chain.includes(up)) return { chain, broken: !up || up.started > at.started };
    chain.push(up);
    at = up;
  }
}

// end: the processes to end, each with the listed command it belongs to.
// unknown: listed commands that cannot be traced to any Claude Code, which are left alone.
function choose(processes, session, since, rules) {
  const byPid = new Map(processes.map(one => [one.pid, one]));
  const claude = byPid.get(session.pid);
  const end = [];
  const unknown = [];
  if (!claude || claude.started !== session.started) return { end, unknown };

  for (const one of processes) {
    if (one === claude || one.started <= since) continue;
    const { chain, broken } = parents(one, byPid);
    const at = chain.indexOf(claude);
    if (at >= 0) {
      // The process itself, or one between it and Claude Code that also began after the watcher, is a listed command.
      for (const link of [one, ...chain.slice(0, at)]) {
        const command = link.started > since && heavy(link.line || '', rules);
        if (command) {
          end.push({ pid: one.pid, started: one.started, command });
          break;
        }
      }
    } else if (broken && !chain.some(link => /^claude(\.exe)?$/i.test(link.name))) {
      const command = heavy(one.line || '', rules);
      if (command) unknown.push({ pid: one.pid, command });
    }
  }
  return { end, unknown };
}

module.exports = { choose };
