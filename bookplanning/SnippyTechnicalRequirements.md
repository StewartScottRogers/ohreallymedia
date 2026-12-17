# Snip: Technical Requirements

**Oh Really Media | Companion to the Snippy project brief**  
**Split from:** [DownloadSnippyProjectBrief.md](DownloadSnippyProjectBrief.md) (recorded December 15, 2026)  
**Status:** Proposed, not yet implemented

This file holds the engineering constraints, architecture, command contracts, acceptance gates, recipe contract, and exclusions for Snip, the console that the Snippy cookbook teaches. Product purpose, business model, phases, and open decisions stay in the project brief.

## 1. Nonnegotiable scope and constraints

- **Language:** C#.
- **Runtime foundation:** .NET BCL first; prefer BCL-only runtime dependencies unless an exception is explicitly approved.
- **No substantial BCL duplication:** Do not build alternative implementations of existing BCL capabilities merely to imitate an upstream utility's internal architecture.
- **One product:** A single CLI executable (Snip), with each ported utility in its own library.
- **Cross-platform goal:** Windows, Linux, macOS.
- **Agent-friendly:** Noninteractive operation, structured outputs, deterministic exit codes, discoverable help and schemas.
- **Testable:** Behavioral compatibility tests, edge cases, cross-platform tests, recipe verification.
- **Publishing:** A synchronized executable cookbook, not documentation that drifts away from the program.
- **Surly excluded:** No HTTP-client or general network-protocol replacement project in this scope.
- **No shell replacement:** Snip is a focused toolkit, not a general-purpose shell or programming-language runtime.
- **Licenses:** Review every upstream repository and transitive component before incorporating source. Independent implementation and source-derived porting have different obligations.

### BCL reuse examples

| Need | Prefer BCL |
|---|---|
| Files, paths, metadata | `System.IO` |
| Streaming | `Stream`, `FileStream`, async I/O |
| Regular expressions | `System.Text.RegularExpressions` |
| JSON parsing and serialization | `System.Text.Json` |
| Hashing | `System.Security.Cryptography` |
| Compression and ZIP | `System.IO.Compression` |
| Collections, filtering, grouping | `System.Collections`, LINQ |
| Parallelism and cancellation | `Task`, `Parallel`, `CancellationToken` |
| Console I/O and formatting primitives | `System.Console`, text APIs |

**Important nuance:** BCL primitives are not full replacements for application behaviors. For example, regex does not supply ripgrep's repository-aware search workflow, and JSON parsing does not supply jq's expression language.

## 2. Proposed architecture

```text
Snip.slnx                       (repository: Z:\repos\Snip, github.com/StewartScottRogers/Snip)
  Hosts/Snip/Snip.Console         console; package Snippy.Snip, command `snip`
  Hosts/Api/Snip.Api              package Snippy.Snip.Api (+ Snip.Api.UnitLibrary)
  Hosts/Mcp/Snip.Mcp              package Snippy.Snip.Mcp, command `snip-mcp` (+ Protocol and tools libraries)
  CommandLine/                    Snip.Command.Abstractions, Snip.Cli, Snip.Output, Snip.Composition
  Shared/                         Snip.Globset, Snip.Ignore, Snip.Walk
  Original/Fd/                    Snip.Fd.UnitLibrary (command) + Options, Filters, Exec, Output
  Original/Ripgrep/               + Options, Matcher, Searcher, Printer
  Original/Fzf/                   + Options, Algorithm, Query, Filter
  Original/Duff/                  + Grouping, Verification
  Original/Gdu/                   + Scanner, Analysis, Report
  Original/Eza/                   + Metadata, Sorting, Tree, Git, Render
  Original/Bat/                   + Syntax, Themes, Decorations, Paging
  Original/Csvkit/                + one project per csvkit tool (11)
  Original/Jq/                    + Options, Lexer, Parser, Evaluator, Builtins.Strings/Math/Paths/Dates
  Original/Miller/                + Options, Formats, Verbs.Basic/Stats/Join/Reshape, Dsl.Parser/Evaluator/Functions
  Conformance/Harness/            Snip.Conformance (differential tests against pinned upstreams)
```

Built December 16, 2026 following Curl's pattern: every library is a `Snip.<Area>.UnitLibrary` project with a `Snip.<Area>.UnitTests` project beside it (154 projects). Each upstream ships as one package, `Snippy.<Upstream>`, bundling its projects. A build check keeps every upstream independent of every other (ADR-0004 in the Snip repository), so many agents can work at once.

### Four logical layers

1. **BCL foundation:** Standard .NET I/O, JSON, regex, hashing, concurrency, collections.
2. **Application behavior:** Distinctive algorithms and upstream-compatible command semantics.
3. **Factory extensions:** Structured results, diagnostics, batch operation, agent discovery, safe execution, and eventually composition.
4. **Executable cookbook:** Recipes, examples, expected outcomes, automated verification, and recovery.

### Suggested command contracts

- Consistent command names and `--help` behavior.
- Consistent `--output text|json` where applicable.
- Stable, documented exit codes.
- Clear separation of stdout results and stderr diagnostics.
- Explicit dry-run/confirmation for destructive operations.
- Cancellation and timeouts for potentially long operations.
- Stable structured schemas with versioning where needed.
- A machine-readable capability manifest for agent discovery.
- No mandatory interactive terminal for core operations.

### Illustrative commands (not yet implemented)

```powershell
snip find --ext json --output json
snip search "connectionString" --output json
snip duplicates --path . --output json
snip disk --path . --output json
```

A possible later extension:

```powershell
snip run workflow.json
```

These examples are **proposed syntax**, not claims about an existing executable.

### Proposed NuGet packages

Package IDs follow the existing Surly pattern (`Surly.Surl` for the console, `Surly.Curl` for an upstream port). Decided December 16, 2026:

| Package | Contents | Surly equivalent |
|---|---|---|
| `Snippy.Snip` | The Snip console as a .NET tool (`dotnet tool install -g Snippy.Snip`, command `snip`); solution `Snip.slnx` | `Surly.Surl` |
| `Snippy.<Upstream>` | One library per ported utility: `Snippy.Fd`, `Snippy.Ripgrep`, `Snippy.Fzf`, `Snippy.Duff`, `Snippy.Gdu`, `Snippy.Eza`, `Snippy.Bat`, `Snippy.Csvkit`, `Snippy.Jq`, `Snippy.Miller` | `Surly.Curl` |
| `Snippy.Snip.Api` (proposed) | Runs Snip commands in-process, for .NET test suites and cookbook recipes | `Surly.Surl.Api` |

Publishing each library commits to a stable public API and semantic versioning for that package.

## 3. Acceptance gates

1. Code builds cleanly for intended targets.
2. Every new capability has automated tests.
3. Compatibility claims are supported by differential tests against pinned upstream versions where practical.
4. BCL functionality is reused rather than needlessly reimplemented.
5. Structured output conforms to a documented schema.
6. Destructive commands have explicit safeguards.
7. Every published recipe is executed and checked.
8. License notices and upstream attribution are complete.
9. No unverified feature is described as implemented.

## 4. Recipe contract

Every recipe should include:

- Stable recipe ID and version applicability.
- Purpose and prerequisites.
- Input fixtures and environment assumptions.
- Exact command invocation.
- Expected exit code, stdout/stderr, or output schema.
- Verification procedure.
- Common failure modes and recovery.
- Safety notes for state-changing operations.
- Agent-readable metadata or capability reference.

Example acceptance scenario:

```text
Recipe: Find files modified within 24 hours
Given: A generated fixture tree with controlled timestamps
When: The documented Snip command executes
Then: The result set matches expected files
Verify: Exit code, stdout, stderr, JSON schema, platform behavior
```

Avoid fragile examples that depend on live external data unless specifically marked as integration tests.

## 5. Deliberate exclusions

| Area | Decision |
|---|---|
| Surly/network protocol cookbook | Already written; separate product |
| Generic HTTP stack | Do not replace `HttpClient` |
| JSON parser/serializer | Use `System.Text.Json` |
| Regex engine | Use BCL regex |
| Filesystem implementation | Use `System.IO` |
| Cryptographic primitives | Use BCL crypto |
| ZIP/Deflate engine | Use BCL compression |
| General-purpose shell | Out of scope |
| Database engine | Out of scope |
| Complete SSH implementation | Out of scope |
| Full cloud-storage ecosystem | Out of initial scope |

The `json` command remains valuable only for the **query language and transformations** above the BCL JSON foundation. The `search` command remains valuable for the **search application behavior** above BCL regex.
