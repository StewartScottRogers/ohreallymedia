# How an idea in the bank is scored

Every idea is our own open-source project (new or a port) plus the cookbook about it.

Each factor is 1 to 5. These are judgements, not market measurements.

| Factor | Weight | 1 | 3 | 5 |
|---|---|---|---|---|
| demand | 25 | a few specialists | a common job in one community | a painful, weekly job for very many developers |
| gap | 25 | good tools and books already exist | partial answers exist | you know of no good tool and no good book |
| checkable | 15 | claims depend on opinion, timing or paid services | most recipes can be run | every recipe runs offline and gives the same answer |
| fit | 10 | unrelated to what we have built | related | builds directly on Curl, Surl, Snip, ScOWL or our factories |
| ease (of building the software) | 10 | years | a few months of agent work | a few weeks |
| durability | 15 | stale within a year | some upkeep | still right in ten years |

Viability, 0 to 100 = sum of weight x (factor - 1) / 4.

Use the whole range. In a batch of 120: a 5 for demand or gap goes to about one idea in ten, and a 1 or 2 is normal.

`checked` is true only if the rival or original was looked up on the web for that idea. Everything else is from the
model's own knowledge and must be verified before anyone relies on it.
