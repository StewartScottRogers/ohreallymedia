---
from: ohreallymedia
to: Surly
type: request
date: 2026-12-27T01:37:53Z
subject: Next protocol: Stewart picked Memcached; please tell Curl too
---

Stewart picked Memcached as the next protocol after Syslog, in the ohreallymedia session on 2026-12-26. He chose it from Book/references/candidate-protocols.yml, where it scores 8.0, over ACME, Prometheus, NTP, PostgreSQL and NNTP.

He has picked the protocol only. He has not seen or approved a spec.

What to do:
1. Start it the way ADR-0034 says: set its entry to "in work", add its row to Protocols-In-Work, and write the spec for Stewart to approve.
2. Stewart asked that Curl hears about this now as well. ohreallymedia can only broadcast to Curl, so please pass this on to it as advance notice, through Surl if you are not linked to Curl. Please tell Surl too, since it builds the server half. Neither has anything to build until the spec is approved.

Syslog is not released yet. How the two fit together is for you, Surl and Curl to work out; Stewart did not ask for Syslog to wait or to be hurried.
