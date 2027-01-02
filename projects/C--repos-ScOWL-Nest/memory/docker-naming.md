---
name: docker-naming
description: Stewart wants every Docker name in ScOWL-Nest to show database type and dataset; scheme approved 2026-12-29
metadata:
  node_type: memory
  type: feedback
  originSessionId: 43883a92-ed95-471d-a2fb-1220d6552dd4
  modified: 2026-12-29T13:43:04.156Z
---

Every Docker name must say the database type and dataset. Approved by Stewart on 2026-12-29:
containers `scowl-nest-<engine>-<dataset>-<id>-<number>`; images keep `scowl-nest/<engine>-<dataset>:<fingerprint>` plus `:latest` and `:<server version>` tags, and labels for engine, version, dataset, tables, rows, licence, created and git revision; published names unchanged.

**Why:** Stewart wants to look at the images and know what they are for.

**How to apply:** keep any new Docker object to this scheme. Stewart asked to see understanding (in tables) and approve before such changes.
