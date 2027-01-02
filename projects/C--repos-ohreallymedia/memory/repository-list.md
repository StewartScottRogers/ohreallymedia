---
name: repository-list
description: "The fourteen repositories, their folders on this computer and their roles (Stewart asked to remember it, 2026-12-31)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 2dac4f0e-2f0c-4613-8258-7f2bb872c229
  modified: 2027-01-02T02:55:38.436Z
---

| # | Repository | Folder | Role |
|---|---|---|---|
| 1 | ohreallymedia | `C:\repos\ohreallymedia` | Publisher and website |
| 2 | Surly | `C:\repos\Surly` | Book |
| 3 | Surl | `C:\repos\Surl` | Surly's program |
| 4 | Curl | `C:\repos\Curl` | Surly's program |
| 5 | Snippy | `C:\repos\Snippy` | Book |
| 6 | Snip | `C:\repos\Snip` | Snippy's program |
| 7 | ScOWLy | `C:\repos\ScOWLy` | Book |
| 8 | ScOWL | `C:\repos\ScOWL` | ScOWLy's program |
| 9 | ScOWL-Nest | `C:\repos\ScOWL-Nest` | ScOWLy's test databases |
| 10 | ScOWL-Wisdom | `C:\repos\ScOWL-Wisdom` | ScOWLy's ontologies |
| 11 | AgentJig.Claude | `C:\repos\AgentJig.Claude` | Claude Code extensions for the factory; runs under the Engineering Manager |
| 12 | AgentJiggy.Claude | `C:\repos\AgentJiggy.Claude` | Toolsmith's Handbook about AgentJig.Claude; runs under the Engineering Manager |
| 13 | AgentJig.Herdr | `C:\repos\AgentJig.Herdr` | herdr extensions; runs under the Engineering Manager; started with the rest (Stewart, 2027-01-01) |
| 14 | AgentJiggy.Herdr | `C:\repos\AgentJiggy.Herdr` | Handbook about AgentJig.Herdr; same |

All public at `https://github.com/StewartScottRogers/<name>`. Staff notes are in `ohreallymedia/Records/`. `BookIdeas` and `BookIdeas-Public` are both archived on GitHub and their folders removed (Stewart, 2027-01-01: "do the whole move now. I need to manage the repo proliferation complexity."). Stewart wants fewer repositories: prefer a folder in an existing one over a new repository.

Another pair: `python Setup/new-jig-pair.py <Tool> "<name>"` in ohreallymedia (a new pair needs Stewart's yes).

Start scripts: [[dark-factory-start-scripts]].

The 15th repository, AgentJig, was deleted by Stewart on 2027-01-01; a copy is in `C:\Users\srclaude\AgentJig-2027-01-01.bundle`. The Engineering Manager is a sub-agent in ohreallymedia.

Merges approved 2027-01-01 (plan: `Records/work/Chief of Staff/2027-01-01 consolidation plan.md`): 1 done (AgentJiggy.Herdr is `AgentJig.Herdr/Handbook/`, archived); 2 under way (AgentJiggy.Claude); then ScOWL-Wisdom and ScOWL-Nest into ScOWL. After all four, send every repository the new `Messages/README.md` tree. After the next factory restart remove the empty folders `C:\repos\AgentJiggy.Herdr` and `C:\repos\AgentJig` (held open on 2027-01-01 by a start script that parents a herdr process; do not kill it).

Stewart, 2027-01-01: "finish merge 2, tidy up, then stop before the ScOWL merges". Do not start merges 3 or 4 without asking.

Merge 2 done 2027-01-01: AgentJiggy.Claude is `AgentJig.Claude/Handbook/`, archived. Stopped there, as told. Tree broadcast sent.

Stewart, 2027-01-01, later: "Just complete all the merges". Merges 3 and 4 under way through ScOWLy.

All four merges done 2027-01-02: ten company repositories. Wisdom/ and Nest/ are in ScOWL; ScOWL-Nest and ScOWL-Wisdom archived. ScOWL downloads datasets from the archived ScOWL-Nest releases data-1/data-2: never delete that repository.
