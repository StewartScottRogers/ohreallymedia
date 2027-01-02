'use strict';
// Disk guard: refuses to start a big build or image pull when the system drive is low, and starts the disk watcher
// for one it lets through. Called by compat/door.js.

const fs = require('fs');
const path = require('path');
const { heavy } = require('./commands.js');
const { freeGB } = require('./free.js');

// The watcher's part is extra: whatever goes wrong there, the guard still answers.
function watcher(input, starting) {
  try {
    const watch = require('./session.js');
    const notes = watch.takeNotes(input);
    const trouble = starting ? watch.start(input) : '';
    return [notes, trouble].filter(Boolean).join(' ');
  } catch (error) {
    return `AgentJig disk watcher did not start: ${error.message.split('\n')[0]}. The guard works as before.`;
  }
}

// Says something without deciding anything.
function tell(text) {
  if (!text) return;
  process.stdout.write(JSON.stringify({
    systemMessage: text,
    hookSpecificOutput: { hookEventName: 'PreToolUse', additionalContext: text },
  }));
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
  if (!found) return tell(watcher(input, false));
  const free = freeGB();
  if (!Number.isFinite(free)) throw new Error('the free space cannot be read');
  if (free >= rules.minFreeGB) return tell(watcher(input, true));

  const noted = watcher(input, false);
  process.stdout.write(JSON.stringify({
    ...(noted && { systemMessage: noted }),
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
