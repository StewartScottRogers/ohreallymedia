# Compatibility

Our tools may go off line; they never take Claude Code down. The standard is `Standards/Compatibility.md` in
[ohreallymedia](https://github.com/StewartScottRogers/ohreallymedia).

| File | Is |
|---|---|
| `door.js` | The front door. The host calls only this; it runs the tool as a separate process |
| `install.js` | Puts a tool into a project, or takes it out again. It writes over and deletes only files that hold a committed text of ours, so run it from a checkout with its history |
| `hosts.json` | The Claude Code releases we support: the current one and the two before it |
| `kit.js` | The test kit. It breaks a copy of a tool in each way and checks that the host carries on |
| `live/` | The live run, by hand: a real Claude Code with each hook ([README](live/README.md)) |
| `daily/` | Makes a task when a new Claude Code release is out |

One file turns off every tool of ours, whatever it plugs into: `%LOCALAPPDATA%\darkfactory\tools-off`.

## Make a hook that passes

1. Put it in its own folder under `hooks/`, with an entry that reads the host's input and writes its answer.
2. Write its `tool.json`: `name`, `version`, `kind` (`guard` or `helper`), `entry`, `timeoutMs`, `testedOn`, `sample` and `needs`.
   A tool with saved settings also names them in `settings`; they carry a `schema` number, and `saved/<number>.json` keeps one of each.
3. Throw when the host does not send what is in `needs`. Do not guess.
4. Call it from the settings as `node compat/door.js hooks/<name>`.
5. Run the kit:

```
node compat/kit.js --all hooks
```

On a Claude Code release newer than any in `testedOn`, the front door says so once and the tool keeps working.

The kit tests hooks. It does not test plugins, mods, MCP servers or herdr plugins yet: see `Gap/Findings`.
