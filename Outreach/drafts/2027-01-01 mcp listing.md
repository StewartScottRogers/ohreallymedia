# awesome-mcp-servers, PR 22474 (Surl)

Outreach Secretary, 2027-01-01. Read only; nothing posted or changed.
PR: https://github.com/punkpeye/awesome-mcp-servers/pull/22474

## What holds it up
- One comment, from a bot, on 2026-12-10: the server must be evaluated by Glama and have a
  [quality score](https://glama.ai/mcp/servers/StewartScottRogers/Surl/score). No maintainer has reviewed it.
- The rest passes: labels `has-glama`, `has-emoji`, `valid-name`; GitHub reports it mergeable.
- Glama's page (https://glama.ai/mcp/servers/StewartScottRogers/Surl) says "This server does not currently have a
  deployable release on Glama", and shows no score we could read.
- So, **inferred**: no Glama release, so no evaluation, so no score. Third-party reports say Glama scores tool
  definitions only after the owner claims the server and makes a release there. Glama's admin pages need a sign-in and
  were not seen.

## Needs Stewart's sign-in (Glama, with GitHub)
1. Open https://glama.ai/mcp/servers/StewartScottRogers/Surl , sign in with GitHub, press **Claim**.
2. Open the server's **Admin** tab, then its Dockerfile settings. Have it fetch the released program rather than build
   the source. Suggested step (**not run**; adjust to the form's fields):

       curl -fsSL https://github.com/StewartScottRogers/Surl/releases/latest/download/surl-mcp-linux-x64.tar.gz | tar -xz -C /usr/local/bin surl-mcp

   Start command: `surl-mcp`. The archive holds that one program (checked, v1.0.1). It speaks MCP on standard input
   and output. If it fails to start, send the build log to the Surl Software Engineer.
3. Deploy; when the test passes, **Make release**.
4. Wait for the score on the score page, then comment on the PR:

   > Surl now has a Glama release and quality score: https://glama.ai/mcp/servers/StewartScottRogers/Surl/score

## Fixable in our repository (Surl)
- Nothing is known to be required. The badge and the "Surl.Mcp on Glama" README section the list asks for are there, the
  licence is MIT (GitHub detects it), and `.mcp/server.json` shows 1.0.0 only because the release workflow rewrites it.
- Optional: a root `glama.json`, which names who may maintain the listing. Useful if Claim does not offer itself:

       {"$schema": "https://glama.ai/mcp/schemas/server.json", "maintainers": ["StewartScottRogers"]}

- A low grade after the release would be fixed in the tool descriptions in `Surl.Mcp`.

Route for either: Chief of Staff, Surly Cookbook Author, Surl Software Engineer.
