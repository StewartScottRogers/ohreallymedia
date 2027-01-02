// Claude Code status line: model, folder, context and subscription usage left,
// and tokens used (tokens.js).
let input = '';
process.stdin.on('data', d => input += d).on('end', () => {
  let s = {};
  try { s = JSON.parse(input); } catch { }
  // Kept for tools/Get-Usage.ps1: the plan figures as last seen.
  if (s.rate_limits?.seven_day && process.env.LOCALAPPDATA) {
    try { require('fs').writeFileSync(require('path').join(process.env.LOCALAPPDATA, 'darkfactory', 'usage.json'), JSON.stringify(s.rate_limits)); } catch { }
  }
  const left = (name, w) => {
    if (w?.used_percentage == null) return null;
    const at = new Date(w.resets_at * 1000);
    const time = at.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    const day = at.toDateString() === new Date().toDateString() ? '' : at.toLocaleDateString('en-US', { weekday: 'short' }) + ' ';
    return `${name} ${Math.max(0, Math.round(100 - w.used_percentage))}% left (resets ${day}${time})`;
  };
  const context = s.context_window?.remaining_percentage;
  console.log([
    s.model?.display_name,
    s.workspace?.current_dir?.split(/[\\/]/).pop(),
    context == null ? null : `context ${Math.round(context)}% left`,
    left('5-hour', s.rate_limits?.five_hour) ?? '5-hour: waiting for first reply',
    left('week', s.rate_limits?.seven_day),
  ].filter(Boolean).join(' | '));
  try { console.log(require('./tokens.js').line(s.transcript_path)); } catch { }
});
