# README layout

Every Oh Really Media repository's `README.md` reads the same way, so a reader finds the same information in the same
place. Stewart, 2027-01-02: "I always want to see the same formatting and information whenever I open a README.md file
on github." Curl's is the measure of usefulness.

## The top

1. `# <Repository name>`
2. One bold sentence saying what it is, then "Part of [Oh Really Media](https://www.ohreallymedia.com/)."
3. Badges on one line, only for things that are really measured.

## The headings, all of them, in this order

| Heading | What goes under it |
|---|---|
| `## What it is` | A few plain sentences: what it does, who it is for, what state it is in. |
| `## What's in it` | A table: name, what it does, state (released, used here, design only). |
| `## Install and use` | Commands to copy. A book repository says how to read the book and get its examples. |
| `## For AI agents` | Where an agent starts: one address or file, and what it finds there. |
| `## Watch and track` | In this order: history video, code coverage, tests, live task board, live message board. |
| `## Use it in your own work` | Short examples of building on it. |
| `## Built by a dark factory` | Who works on it (the titles) and how, with links. |
| `## Build and test` | What to have installed, and the commands. |
| `## Read more` | Links to the longer documents. |
| `## Licence` | What the repository's README or licence files already say, word for word. |

`###` headings under these are free.

## Rules

- **Nothing invented.** A command is printed only after it has been run. Nothing released means "Nothing is released
  yet." A badge, number or video appears only when something real produces it.
- **No heading is left out.** One with nothing to show says so in one line.
- **Nothing is thrown away.** Text that no longer fits moves to a document under the repository's own documentation
  folder, linked from `## Read more`. A long README gets shorter that way, not by deleting.
- **Licence wording does not change.** Changing it is Stewart's alone.
- Plain words, short paragraphs, relative links inside the repository.
- **A heading another page links to stays**, as a `###` under the new one if need be: `#built-by-a-dark-factory`
  (Curl, Surl, Snip) and `#work-on-it-with-claude-code` (ScOWL).
- Generated parts (counts, tables a script writes) stay generated; move the markers with their section.
