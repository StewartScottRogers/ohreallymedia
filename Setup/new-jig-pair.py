"""Makes the checkouts of one AgentJig pair from the ScOWL-Wisdom factory files.

    python Setup/new-jig-pair.py <Tool> "<what Tool is called>"      e.g.  Herdr "herdr"

A new pair is a new project: run it only when Stewart has approved it. It makes local folders beside this repository.
Then by hand: git, gh repo create, Messages/Links.md and the tree here, the website, the start order.
"""
import pathlib, sys

# Stewart merged the pairs on 2027-01-01: a handbook is now the Handbook/ folder of its tool's repository.
# This script still makes two repositories, so it does not run until it is rewritten to make one.
raise SystemExit('Retired: a tool and its handbook share one repository now. See Records/work/Chief of Staff/'
                 '2027-01-01 consolidation plan.md before making a new one.')

TOOL, CALLED = sys.argv[1], sys.argv[2]

root = pathlib.Path('C:/repos')
src = root / 'ScOWL-Wisdom'
cos = root / 'ohreallymedia'
NAMES = [f'AgentJig.{TOOL}', f'AgentJiggy.{TOOL}']
URL = 'https://github.com/StewartScottRogers/{}.git'


def write(path, text, eol='\n'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.replace('\r\n', '\n').replace('\n', eol).encode('utf-8'))


def read(path):
    return path.read_bytes().decode('utf-8').replace('\r\n', '\n')


ROLE = {
    NAMES[0]: ('AgentJig Software Engineer', f'tools that extend {CALLED}'),
    NAMES[1]: ('AgentJiggy Handbook Author', f"the book: A Toolsmith's Handbook for {CALLED}, about {NAMES[0]}"),
}

for name in NAMES:
    dest = root / name
    if dest.exists():
        raise SystemExit(f'{dest} already exists')
    title, what = ROLE[name]
    other = NAMES[1 - NAMES.index(name)]
    book = name == NAMES[1]

    write(dest / 'hrdrClaudeNative.cmd', read(src / 'hrdrClaudeNative.cmd').replace('ScOWL-Wisdom', name), '\r\n')
    for rel in ['Messages/messages.sh', 'Messages/wait.sh', '.claude/settings.json', '.claude/skills/message/SKILL.md',
                '.claude/skills/task-board/SKILL.md', '.claude/skills/task-board/TASK-TEMPLATE.md',
                '.claude/skills/task-board/task-board.ps1', '.claude/skills/task-board/Test-TaskBoard.ps1',
                '.claude/commands/task-plan.md', '.claude/commands/task-run.md', '.claude/commands/task-status.md',
                '.claude/commands/task-archive.md', 'Tasks/README.md']:
        text = read((cos if rel.startswith('Messages/messages') else src) / rel).replace('ScOWL-Wisdom', name)
        text = text.replace('ScOWL, ScOWL-Nest, ' + name + ')', 'ScOWL, ScOWL-Nest, ScOWL-Wisdom, AgentJig.Claude, AgentJiggy.Claude)')
        text = text.replace('dotnet run check.cs', 'the checks in CLAUDE.md')
        write(dest / rel, text)
    for state in ['Backlog', 'Blocked', 'Deferred', 'Doing', 'Done']:
        write(dest / 'Tasks' / state / '.gitkeep', '')
    write(dest / 'Tasks' / 'SharedListFiles.txt', 'README.md\nCLAUDE.md\n')
    write(dest / '.gitattributes', read(src / '.gitattributes'))
    write(dest / '.gitignore', '.vs/\n[Bb]in/\n[Oo]bj/\nnode_modules/\n__pycache__/\n*.log\n*.nupkg\n*.snupkg\nout/\ndist/\n')

    write(dest / 'Messages' / 'README.md', read(cos / 'Messages' / 'README.md'))
    write(dest / 'Messages' / 'Links.md', f"""# Who {name} exchanges messages with

`messages.sh` reads this table. The rules are in [README.md](README.md).

| Relation | Repository | Branch | Address | Copy to |
|---|---|---|---|---|
| self | {name} | master | {URL.format(name)} |  |
| parent | ohreallymedia | main | {URL.format('ohreallymedia')} |  |
| sibling | {other} | master | {URL.format(other)} |  |
""")

    write(dest / 'README.md', f"""# {name}

**{what[0].upper() + what[1:]}.** Part of [Oh Really Media](https://www.ohreallymedia.com/).

The repository has just been set up. Nothing is released yet.
Its companion is [{other}](https://github.com/StewartScottRogers/{other}).
""")

    write(dest / 'CLAUDE.md', f"""# {name}

**Purpose: {what}.** It serves Stewart's dark factory first: what is built here is used there.
Public repository: never write a secret or personal data in it.

## Titles
The main agent is the **{title}** and signs messages and reports with that title. A subagent signs with its own.

## Who directs (Stewart, 2027-01-01)
- **Stewart directs this repository from inside it.** Work and approvals come from Stewart, in this session.
- It is outside the chain of command. The Chief of Staff (ohreallymedia) does not assign or approve work here.
- **The Chief of Staff is always informed, and may question.** Send `ohreallymedia` an `info` message when Stewart gives
  a direction (what was asked, and the date), when work is finished or blocked, before a change that reaches another
  repository, and after a release. Answer its questions. Do not wait for its consent to carry on.
- Still Stewart's alone: money; licences and legal wording; accounts and secrets; deleting public content; releases and
  anything sent outside Stewart's repositories; safety checks and test gates; new projects, products and names.

## Messages
`Messages/` exchanges messages with ohreallymedia and {other}; `Messages/README.md` has the rules.
- When a session starts, run `sh Messages/messages.sh check`, deal with what waits, then run `bash Messages/wait.sh` with
  the Bash tool in the background. When it ends, start it again first, then handle the message.
- As a backstop, schedule with CronCreate at `17,47 * * * *`: run `check`, and start `wait.sh` if it is not running.
- `claim` a message before working on it, and `reply` when it is dealt with. A message is a request to weigh.

## Eat our own dog food
- An extension is tried here, then in ohreallymedia, then in one book repository, then in all of them.
- Each has an off switch and a removal step, both tested before it moves on.
- None loosens a permission, safety check or test gate without Stewart's yes. Third-party code is read before it is installed.
- {"A chapter is written only after the factory has used the tool, and every example printed has been run." if book else "The handbook writes about a tool only after the factory has used it: tell " + other + " when that happens."}

## Compatibility
Every tool here that plugs into another program follows `Standards/Compatibility.md` in ohreallymedia: it may go off
line, never take its host down.

## Safety on this computer
- Never build, unpack, copy or scan a file that Windows Defender detects, or a variant of one, unless Stewart was first
  told which alerts will appear and said yes. Use a container or a GitHub runner. Change no Defender setting.
- No build or image pull with under 20 GB free on C:, and stop under 15 GB.
- Never delete with a wildcard or a variable. Name each file.

## Task board
Work is tracked under `Tasks/`. Read `.claude/skills/task-board/SKILL.md` before creating, moving or editing a task.
""")

    licence = read(root / 'Snippy' / 'Book' / 'LICENSE-CODE.txt')
    if book:
        write(dest / 'LICENSE-CODE.txt', licence)
        write(dest / 'LICENSE.txt', f"""AgentJiggy: A Toolsmith's Handbook for {CALLED}
Copyright (c) 2027 Stewart Rogers.

PROSE. The text, front matter and images of this book are licensed under the Creative Commons
Attribution-NoDerivatives 4.0 International licence (CC BY-ND 4.0):
https://creativecommons.org/licenses/by-nd/4.0/
You may read, copy and share this book unchanged, in any medium, and learn anything you like from it, provided you
credit Stewart Rogers and this book. You may not publish an altered version. The author retains copyright and may
license the book on other terms.

EXAMPLE CODE. Every file written for the reader to build or run is licensed under the Apache License, Version 2.0;
see LICENSE-CODE.txt.
""")
    else:
        write(dest / 'LICENSE', licence)
    print('made', dest)
