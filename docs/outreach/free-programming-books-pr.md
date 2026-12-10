# Draft: free-programming-books pull request

Status: OPENED 2026-12-10 as https://github.com/EbookFoundation/free-programming-books/pull/13771 (fork branch `add-surly-networking`).

- Repository: https://github.com/EbookFoundation/free-programming-books
- File: `books/free-programming-books-subjects.md`
- Section: `### Networking`
- Position: alphabetical, after `Securing Wireless Networks for the Home User Guide` and before `The TCP/IP Guide`
- Branch: `add-surly-networking`

## The line to add

Surly is a preview edition (confirmed by Stewart, 2026-12-10), so it carries the list's "in process" marker.

```markdown
* [Surly: The Surl and Curl Cookbook](https://stewartscottrogers.github.io/Surly/) - Stewart Rogers (HTML) *( :construction: in process)* (CC BY-ND)
```

Why the link goes to the book and not to ohreallymedia.com: the list's rules say to use the most authoritative source,
and the author's own site beats the publisher's. A publisher-site link would likely be asked to change.

## Commit message

```
Add Surly: The Surl and Curl Cookbook to Networking
```

## PR title

```
Add Surly: The Surl and Curl Cookbook (Networking)
```

## PR body

```markdown
## What does this PR do?
Add resource(s)

## IMPORTANT
- [x] Read our [contributing guidelines](https://github.com/EbookFoundation/free-programming-books/blob/main/docs/CONTRIBUTING.md).
- [x] Is this a revision of a previously submitted PR? No, this is a first submission.

## For resources
### Description
Surly is a free online cookbook of 1,032 executable network recipes. Each recipe pairs a server
(`surl`) with a `curl` client command and prints the observed result beside every claim it makes,
covering HTTP and 66 other protocols curl speaks.

### Why is this valuable (or not)?
It teaches curl and network protocols through recipes whose behaviour is checked against real runs,
rather than described from memory.

### How do we know it's really free?
The whole book is readable online at the link with no sign-up, no email and no paywall.
The prose is licensed CC BY-ND 4.0 and the example code Apache 2.0, as stated on the book's site and
in its repository: https://github.com/StewartScottRogers/Surly

### For book lists, is it a book? For course lists, is it a course? etc.
Yes, it is a book: a cookbook in Problem / Solution / Discussion form, organised in six parts.

## Checklist:
- [x] [Search](https://ebookfoundation.github.io/free-programming-books-search/) for duplicates.
- [x] Include author(s) and platform where appropriate.
- [x] Put lists in alphabetical order, correct spacing.
- [x] Add needed indications (PDF, access notes, under construction): marked in process, as it is a preview edition.
- [x] Used an informative name for this pull request.

## Follow-up
- Check the status of GitHub Actions and resolve any reported warnings!
```

Matches the repository's PR template as of 2026-12-10.

## Open questions for Stewart

1. The Surly book site does not link to ohreallymedia.com yet, so this listing helps the book more than the publisher
   site. A "Published by Oh Really Media" link on the book's pages would pass some of that value along.
