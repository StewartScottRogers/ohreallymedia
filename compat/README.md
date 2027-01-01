# Compatibility

Our tools may go off line; they never take Claude Code down. The standard is `Standards/Compatibility.md` in
[ohreallymedia](https://github.com/StewartScottRogers/ohreallymedia).

| File | Is |
|---|---|
| `door.js` | The front door. The host calls only this; it runs the tool as a separate process |
| `install.js` | Puts a tool into a project, or takes it out again |
| `kit.js` | The test kit. It breaks a copy of a tool in each way and checks that the host carries on |

One file turns off every tool of ours, whatever it plugs into: `%LOCALAPPDATA%\darkfactory\tools-off`.

## Make a hook that passes

1. Put it in its own folder under `hooks/`, with an entry that reads the host's input and writes its answer.
2. Write its `tool.json`: `name`, `version`, `kind` (`guard` or `helper`), `entry`, `timeoutMs`, `testedOn`, `sample` and `needs`.
3. Throw when the host does not send what is in `needs`. Do not guess.
4. Call it from the settings as `node compat/door.js hooks/<name>`.
5. Run the kit:

```
node compat/kit.js --all hooks
```

The kit tests hooks. It does not test plugins, mods, MCP servers or herdr plugins yet: see `Gap/Findings`.
