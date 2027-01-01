# Waiting for Stewart: the tools and handbooks

Kept by the Engineering Manager. Updated 2027-01-01. Type the words to the Chief of Staff.

## 1. The approval desk (money, an administrator-only install, a safety check)
One place where only Stewart can approve. Design: `Design/approval-desk.md` in AgentJig.Claude. It proves who said yes;
it does not stop an agent that already holds a token able to publish.

Advised: a FIDO2 security key, because an agent cannot touch it.

Type one of:
- `Yes to the approval desk. I will use a FIDO2 security key, and the check may be installed where only an administrator can write.`
- `Try Windows Hello first for the approval desk.`
- `No to the approval desk.`

## 2. Who accepts audit and gap findings in the Jig repositories
Their rules say a finding waits for Stewart. Two wait now in AgentJig.Claude (GF-0001: the disk guard cannot stop a
build already running; GF-0002: the test kit does not prove all of the standard). Advised: let the Engineering Manager
accept them, as it already sets the backlog.

Type: `The Engineering Manager accepts audit and gap findings in the Jig repositories.`

## 3. Optional: use the session panel once
The handbook's first chapter waits until the factory has used the panel. In a herdr pane:

    herdr plugin action invoke open --plugin agentjig.session-panel

Then type: `I have used the session panel.`

## 4. Done: message rule 1 names the Engineering Manager
Stewart, 2027-01-01, to the Chief of Staff, exact words: "Engineering Manager's approed". The Chief of Staff read this as
approval of item 4 and changed the rule (commit 6a0d8f6).

## 5. Done: the handbook covers keep all rights reserved
Stewart, 2027-01-01, to the Chief of Staff, exact words: "Use what eer the existing books use." The cookbooks reserve the
cover and animal (THE MARK in Book/LICENSE.txt). Both Jiggy repositories are asked to add the same clause.
