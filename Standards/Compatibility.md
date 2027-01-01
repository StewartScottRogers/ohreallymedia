# Compatibility standard for our tools (Stewart approved, 2027-01-01: "approve the compatibility standard")

Our tool may go off line; it must never take its host down. It applies to everything of ours that plugs into someone
else's program: hooks, plugins, mods, MCP servers and herdr plugins, in every repository.

1. **A tiny front door.** The host calls only a very small piece that almost never changes. It checks that the real tool
   can run and starts it separately. On any failure it answers politely and gets out of the way, saying which tool is off
   line, why, that the host works as normal, and how to update it or turn it off.
2. **Test features, not only version numbers.** A newer, untested host that passes the checks keeps working, with a note.
   One that fails them puts the tool off line.
3. **No loops.** Every call has a time limit; no tool restarts itself; after three failures it turns itself off until the
   tool or host changes or someone resets it. One switch outside the host turns off all our tools:
   the file `%LOCALAPPDATA%\darkfactory\tools-off` (without `LOCALAPPDATA`, `~/.local/share/darkfactory/tools-off`).
4. **Many releases in the wild.** We support the current host release and the two before it. Each of our releases records
   what it was tested on. Saved settings carry a version number and newer code reads old ones. Going back to our previous
   release is one command.
5. **Guards and helpers.** A helper goes quiet and says so. A guard blocks only the risky action it protects, says why and
   lets the user override; it never blocks everything. The approval desk approves nothing while off line.
6. **Proved before release.** Tests run on all supported host releases, and daily on the newest. Faults are injected
   (missing feature, garbage reply, hang, crash): no release unless the host still starts and carries on. A new host
   release creates a task.
7. **Host updates are held.** Start scripts keep the last herdr and Claude Code versions that worked until our checks
   pass on newer ones. Not built yet: until it is, the start scripts still update both.

The shared test kit is to be built first in AgentJig.Claude, with a chapter in its handbook.
