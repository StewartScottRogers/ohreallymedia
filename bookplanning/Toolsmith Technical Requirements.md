# Toolsmith: Technical Requirements

**Oh Really Media | Companion to the Toolsmith project brief**  
**Split from:** [Download Toolsmith Project Brief.md](Download%20Toolsmith%20Project%20Brief.md) (recorded December 15, 2026)  
**Status:** Proposed, not yet implemented

This file holds the engineering constraints, architecture, command contracts, acceptance gates, recipe contract, and exclusions for Toolsmith. Product purpose, business model, phases, and open decisions stay in the project brief.

## 1. Nonnegotiable scope and constraints

- **Language:** C#.
- **Runtime foundation:** .NET BCL first; prefer BCL-only runtime dependencies unless an exception is explicitly approved.
- **No substantial BCL duplication:** Do not build alternative implementations of existing BCL capabilities merely to imitate an upstream utility's internal architecture.
- **One product:** A single CLI executable, with modular command implementations.
- **Cross-platform goal:** Windows, Linux, macOS.
- **Agent-friendly:** Noninteractive operation, structured outputs, deterministic exit codes, discoverable help and schemas.
- **Testable:** Behavioral compatibility tests, edge cases, cross-platform tests, recipe verification.
- **Publishing:** A synchronized executable cookbook, not documentation that drifts away from the program.
- **Surly excluded:** No HTTP-client or general network-protocol replacement project in this scope.
- **No shell replacement:** Toolsmith is a focused toolkit, not a general-purpose shell or programming-language runtime.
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
Toolsmith/
  Toolsmith.Cli/
    Program.cs
    CommandDispatcher.cs
  Toolsmith.Core/
    ICommand.cs
    CommandContext.cs
    CommandRegistry.cs
    Result.cs
  Toolsmith.Services/
    FileTraversal.cs
    PatternMatching.cs
    Streaming.cs
    Formatting.cs
    Configuration.cs
  Toolsmith.Commands/
    Find/
    Search/
    Fuzzy/
    Duplicates/
    Disk/
    List/
    View/
    Csv/
    Json/
    Data/
  Toolsmith.Tests/
  Toolsmith.Cookbook/
```

This is a **conceptual layout**, not a prescribed assembly count. Prefer a small core and command modules. Avoid making every command initialize every other command's dependencies.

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
toolsmith find --ext json --output json
toolsmith search "connectionString" --output json
toolsmith duplicates --path . --output json
toolsmith disk --path . --output json
```

A possible later extension:

```powershell
toolsmith run workflow.json
```

These examples are **proposed syntax**, not claims about an existing executable.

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
When: The documented Toolsmith command executes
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
