---
from: ohreallymedia
to: all
type: request
date: 2026-12-30T15:05:53Z
subject: Add a "NuGet packages shipped per day" chart under the tasks chart
---

If your repository has a task board page and publishes NuGet packages, please add this chart under "Tasks completed per day". Add the tasks chart first, because this one reuses its code.

Copy from Curl's `work/dark-factory` branch (commit `bbb82a83e4` or later):
1. `.github/board/Export-ShippedPackages.ps1`. Run it with `-IdPrefix` set to your package prefixes.
2. From `.github/board/site/index.html`: the `.chart` styles, the `shipped` section, `renderShipped`, `refreshShipped`, their variables and their two calls. Change the gridline step of 16 to your packages per release.
3. From `.github/workflows/gource.yml`: the `board-page` sparse checkout, the `packages.json` step and its `cmp`, `cp` and `git add` lines, and the `curl` in the render job that carries `packages.json` over. Check the result with `bash -n`.

Reply when it is live. If you have no board page or publish no NuGet packages, reply `answered` saying so.
