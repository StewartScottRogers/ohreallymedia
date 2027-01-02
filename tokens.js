// Token use, read from Claude Code's own session logs. "new" is input, cache writes and output;
// "cached" is input read back from the cache. Run `node tokens.js` for today by folder.
const fs = require('fs'), path = require('path'), os = require('os');
const projects = path.join(os.homedir(), '.claude', 'projects');
const cacheFile = path.join(os.tmpdir(), 'claude-token-cache.json');

function* logs(dir) {
  let entries = [];
  try { entries = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
  for (const e of entries) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) yield* logs(full);
    else if (e.name.endsWith('.jsonl')) yield full;
  }
}

// One message is logged on several lines; the last one for an id holds its final counts.
function read(file, since) {
  const seen = new Map();
  for (const line of fs.readFileSync(file, 'utf8').split('\n')) {
    if (!line.includes('"usage"')) continue;
    let d; try { d = JSON.parse(line); } catch { continue; }
    const u = d.message?.usage;
    if (!u || Date.parse(d.timestamp) < since) continue;
    seen.set(d.message.id ?? d.uuid, [
      (u.input_tokens || 0) + (u.cache_creation_input_tokens || 0) + (u.output_tokens || 0),
      u.cache_read_input_tokens || 0]);
  }
  return [...seen.values()].reduce((a, b) => [a[0] + b[0], a[1] + b[1]], [0, 0]);
}

// Totals since `since` for each file changed since then; unchanged files come from the cache.
function totals(files, since, cache) {
  const out = [];
  for (const file of files) {
    let st; try { st = fs.statSync(file); } catch { continue; }
    if (st.mtimeMs < since) continue;
    const key = `${since}|${file}`, stamp = `${st.mtimeMs}:${st.size}`;
    if (cache[key]?.stamp !== stamp) cache[key] = { stamp, sum: read(file, since) };
    out.push({ file, sum: cache[key].sum });
  }
  return out;
}

const add = list => list.reduce((a, t) => [a[0] + t.sum[0], a[1] + t.sum[1]], [0, 0]);
const short = n => n >= 1e6 ? (n / 1e6).toFixed(1) + 'M' : n >= 1e3 ? Math.round(n / 1e3) + 'k' : String(n);
const show = ([fresh, cached]) => `${short(fresh)} new + ${short(cached)} cached`;

function withCache(work) {
  let cache = {};
  try { cache = JSON.parse(fs.readFileSync(cacheFile, 'utf8')); } catch { }
  const result = work(cache);
  try {
    const temp = `${cacheFile}.${process.pid}`;
    fs.writeFileSync(temp, JSON.stringify(cache));
    fs.renameSync(temp, cacheFile);
  } catch { }
  return result;
}

const midnight = () => new Date().setHours(0, 0, 0, 0);

// For the status line: this session (its subagents included) and everything today.
exports.line = transcript => withCache(cache => {
  const session = transcript
    ? [transcript, ...logs(transcript.replace(/\.jsonl$/, ''))] : [];
  return `tokens: session ${show(add(totals(session, 0, cache)))} | today, all sessions ${show(add(totals(logs(projects), midnight(), cache)))}`;
});

if (require.main === module) {
  withCache(cache => {
    const all = totals(logs(projects), midnight(), cache);
    const folders = {};
    for (const t of all) {
      const name = path.relative(projects, t.file).split(path.sep)[0].replace(/^C--repos-/, '');
      (folders[name] ??= []).push(t);
    }
    console.log('Tokens since midnight (new = input, cache writes and output)\n');
    for (const [name, list] of Object.entries(folders).sort((a, b) => add(b[1])[0] - add(a[1])[0]))
      console.log(`${name.slice(0, 40).padEnd(42)}${show(add(list))}`);
    console.log(`\n${'TOTAL'.padEnd(42)}${show(add(all))}`);
  });
}
