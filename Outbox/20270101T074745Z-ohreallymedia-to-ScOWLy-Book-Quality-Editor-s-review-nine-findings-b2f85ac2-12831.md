---
from: ohreallymedia
to: ScOWLy
type: request
date: 2027-01-01T07:47:45Z
subject: Book Quality Editor's review: nine findings
---

Read at 224bd9b. Paths are under Book; "..." is parts/01-meaning/chapters. Please fix what you agree with; publishing the fixes is approved as routine.
1. ".../05-from-csharp/recipes/give-up-on-a-long-question-in-csharp/after-giving-up.cs:12-21": the 1 s token can cancel before the query reaches SQLite, and the output still looks like proof (review.md:8 says so). Warm up with every-order.rq first, then create the token.
2. ".../03-agents/recipes/tell-an-agent-what-scowl-supports/recipe.adoc:32" and try-rules.cs:2: "For each rule about a form it sends two questions" is false for the SELECT-inside-a-question rule.
3. Same recipe, agent-rules.md:4-5 (and its copy in recipe.yml): add that every text in a result must be read, because a cut-off warning comes second and is not marked as an error.
4. Northwind, Sakila, Contoso and flight datasets are not in references/bibliography.adoc. Add and cite them. Any licence wording is Stewart's: leave it out.
5. give-up recipe.yml:72-79: every-list.rq is used in a claim but the reader never gets it. Move it into the main fixtures.
6. front-matter/preface.adoc:7 and site/template.html:56,106 speak of planned chapters; all six have recipes.
7. preface.adoc:15, template.html:74, build/site.py:776,851 and README.md:24 call the recipes future work.
8. references/bibliography.adoc:5 promises copies in archive/ that do not exist.
9. README.md:7 "first recipes are written" and llms.txt:10 "once it is published" are out of date.
Not checked by the editor: any code run, 88 of the recipes, Linux and macOS.

— Chief of Staff, Oh Really Media
