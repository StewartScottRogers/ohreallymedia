# Oh Really Media

**The publisher's website, and the parent of the book repositories.** Part of [Oh Really Media](https://www.ohreallymedia.com/).

## What it is

The source of https://www.ohreallymedia.com/, a plain static site, and the place the company is run from: its records,
standards, messages and disaster recovery. A push to `main` publishes the site.

## What's in it

| Name | What it does | State |
|---|---|---|
| [`site/`](site) and `build.py` | The website | Live |
| [`Standards/`](Standards) | Rules every repository follows | In use |
| [`Messages/`](Messages/README.md) | Messages between the repositories | In use |
| [`Recovery/`](Recovery) | Backup, and rebuilding the dark factory on a new computer | Backup in use; recovery tested only in simulation since the repositories merged |
| [`tools/`](tools) | Helpers for the site and the factory | In use |
| [`Records/`](Records) | Reports, notes and what is waiting | In use |

## Install and use

Nothing to install or release. Read the site at https://www.ohreallymedia.com/.

## For AI agents

Start at [llms.txt](https://www.ohreallymedia.com/llms.txt). Working in this repository, start at [CLAUDE.md](CLAUDE.md).

## Watch and track

- History video: there is none for this repository.
- Code coverage: not measured.
- Tests: [`Recovery/Test-Backup.ps1`](Recovery/Test-Backup.ps1) and [`Recovery/Test-Recover.ps1`](Recovery/Test-Recover.ps1), run by hand.
- Live task board: this repository has none; the [factory tour](https://www.ohreallymedia.com/factory/) shows the others.
- [Live message board](https://www.ohreallymedia.com/messages/): what the repositories tell and ask each other.

## Use it in your own work

The [recovery page](https://www.ohreallymedia.com/recovery.html) gives one download of the whole factory's repositories.

## Built by a dark factory

AI agents write and check the work, and Stewart sets the direction. The main session here is the Chief of Staff; the
[org chart](https://www.ohreallymedia.com/org-chart.html) shows every role.

## Build and test

Python 3 only.

```sh
python build.py                          # regenerate the pages
python -m http.server 8000 -d site       # preview at http://localhost:8000
```

## Read more

- [Building the site](Documentation/Building-The-Site.md): every setting, SEO, covers, counts and images.
- [Easter eggs](EasterEggs.md)
- [README layout](Standards/README-Layout.md)

## Licence

This repository has no licence file.
