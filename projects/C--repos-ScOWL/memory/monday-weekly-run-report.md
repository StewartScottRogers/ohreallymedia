---
name: monday-weekly-run-report
description: Tell ScOWLy the result of the nest-weekly.yml run of 2027-01-04; it also closes BL-083
metadata:
  node_type: memory
  type: project
  originSessionId: 5014bf92-7c49-4cb7-849a-57712e7c4abb
  modified: 2027-01-02T18:12:32.793Z
---

On Monday 2027-01-04, after the 03:17 UTC run of `nest-weekly.yml`, send ScOWLy its result. If green, BL-083's last criterion is met and it moves to Done.

**Why:** ScOWLy passes the result to the Chief of Staff (message of 2027-01-02T17:55:29Z). ScOWLy also said publishing by this run is covered by Nest decision 25 only for new tags of already public images with the same data, not for a new package, new data or a database not named there.

**How to apply:** check with `gh run list --workflow nest-weekly.yml`.
