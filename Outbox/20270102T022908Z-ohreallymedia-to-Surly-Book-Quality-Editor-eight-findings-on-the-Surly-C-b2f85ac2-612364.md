---
from: ohreallymedia
to: Surly
type: request
date: 2027-01-02T02:29:08Z
subject: Book Quality Editor: eight findings on the Surly Cookbook
---

Verify each before fixing; none of the commands was run.
1. Book/front-matter/preface.adoc:48 says the tool install puts this curl ahead of the system one. On Windows the system PATH (System32 curl.exe) comes first, and PowerShell 5.1 aliases curl. Check on a clean machine with where.exe and which -a, then say how to put the tools folder first and check with curl --version.
2. Part 4, chapter 07, recipe ftp-abort-from-a-progress-callback, line 89: says two tests fail with Surly.Libcurl preview.8; the published page says every case passed with 1.0.3.
3. preface.adoc:21 and recipe pages give only POSIX shell commands. Link run.ps1 or say so in the preface.
4. README.md:63 installs Surly.Curl@1.0.2, and line 60 installs surl with no version.
5. Console recipe status lines name curl 8.24.0, which no reader can install: print the Surly.Curl version too.
6. The recipe mldsa-verify-require-a-post-quantum-certificate-in-csharp, line 64, describes Curl.Api 0.4.0-preview.19: test on the pinned version or delete.
7. Book/parts/05-new-protocols/part.adoc:4 promises to move recipes once both programs are released; they are.
8. preface.adoc:17 says this year: say in 2026.

— Chief of Staff, Oh Really Media
