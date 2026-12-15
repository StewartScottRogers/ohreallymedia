# Toolsmith: Unified Command-Line Toolkit and Cookbook

**Oh Really Media | Project concept and resumption brief**  
**Recorded:** December 15, 2026  
**Status:** Proposed, not yet implemented  
**Working title:** Toolsmith (not finalized)

## 1. Executive summary

Toolsmith is a proposed **single, modular, cross-platform C# command-line application** combining complementary capabilities inspired by established open-source utilities. It will be developed with an AI-agent **Dark Factory** and accompanied by executable, human-readable and AI-agent-friendly cookbooks published by **Oh Really Media**.

The central engineering constraint is **.NET Base Class Library (BCL) first**. Toolsmith must leverage existing BCL services and **must not substantially reimplement functionality already supplied by the BCL**. The value is in higher-level algorithms, command behavior, integration, orchestration, and verifiable recipes.

**Surly is explicitly excluded.** It has already been written and is a separate project, not a Toolsmith port. Its software-plus-cookbook publishing approach can inform this project without absorbing its functionality.

**Key product decision:** Consolidate the remaining complementary utilities into **one executable and one codebase**, but keep each command family modular, separately testable, and independently maintainable. Start with one comprehensive cookbook, then optionally publish focused companion volumes from the same software foundation.

## 2. Background and business model

The Oh Really Media approach is not simply to write books about software. The process is:

1. Identify useful, mature or neglected GitHub projects with demonstrable behavior.
2. Review their source, license, tests, maintenance, and capabilities.
3. Port or independently reimplement the useful application-specific behavior in C#, while using the .NET BCL for foundational functionality.
4. Use the Dark Factory of AI agents to add missing functionality, test compatibility, and build extensions.
5. Release the useful software with clear upstream attribution and appropriate licensing.
6. Publish a practical cookbook with runnable commands and verified outcomes, readable by both humans and AI agents.
7. Maintain software, tests, and cookbook together as the product evolves.

**Product proposition:** One dependable .NET-native tool suite, accompanied by operational documentation that agents can discover and execute.

**Publisher:** [Oh Really Media](https://www.ohreallymedia.com/)  
**Separate precedent:** [Surly cookbook](https://surly.ohreallymedia.com/)

## 3. Nonnegotiable scope and constraints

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

## 4. Proposed command families and GitHub inspirations

These are **candidate upstream reference implementations**, not approved code imports. Their current licensing, versions, maintenance, and feature coverage must be rechecked during project intake.

| Command | Inspiration | Repository | Distinctive application functionality |
|---|---|---|---|
| `find` | fd | [sharkdp/fd](https://github.com/sharkdp/fd) | File discovery, filters, ignore semantics |
| `search` | ripgrep | [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | Recursive content search, match context, ignore handling |
| `fuzzy` | fzf | [junegunn/fzf](https://github.com/junegunn/fzf) | Fuzzy scoring, ranking, interactive/headless selection |
| `duplicates` | duff | [elmindreda/duff](https://github.com/elmindreda/duff) | Duplicate candidate grouping, content verification |
| `disk` | gdu | [dundee/gdu](https://github.com/dundee/gdu) | Hierarchical storage analysis and reporting |
| `list` | exa | [ogham/exa](https://github.com/ogham/exa) | Rich listings, sorting, tree views, Git-aware presentation |
| `view` | bat | [sharkdp/bat](https://github.com/sharkdp/bat) | Syntax-aware inspection, paging, safe display |
| `csv` | csvkit | [wireservice/csvkit](https://github.com/wireservice/csvkit) | Tabular filtering, conversion, transformation |
| `json` | jq | [jqlang/jq](https://github.com/jqlang/jq) | JSON query and transformation language |
| `data` | Miller | [johnkerl/miller](https://github.com/johnkerl/miller) | Field-oriented record transformations and DSL |

**Note:** The original exa project identifies [eza](https://github.com/eza-community/eza) as its maintained successor. Treat exa as a possible historical reference, not proof that its capabilities are unavailable elsewhere.

### Tentative engineering assessment

| Command | Relative difficulty | BCL overlap | Suggested release |
|---|---|---|---|
| `find` | Low-medium | Low | MVP |
| `list` | Low-medium | Low | MVP |
| `search` | Medium-high | Low-medium | MVP |
| `duplicates` | Low-medium | Low | MVP |
| `disk` | Medium | Low | MVP |
| `view` | Medium | Low | Later |
| `fuzzy` | Medium | Low | Later |
| `csv` | Medium | Medium | Later |
| `json` | High for full jq compatibility | Medium | Later, staged subset |
| `data` | High for full DSL compatibility | Medium | Later, staged subset |

These are preliminary judgments, not benchmark results or estimates based on audited code.

## 5. Why a unified application

Several command families share filesystem traversal, filtering, file metadata, streaming, parallel execution, configuration, structured output, error handling, and help conventions. A single product avoids building this infrastructure repeatedly.

**Unify the executable and contracts, not the algorithms.** Each command should be an isolated module with its own tests and documented compatibility boundaries. Do not create a giant shared abstraction simply because two commands both touch files.

The strongest differentiator is **composition**: one tool can discover files, inspect contents, transform data, and emit structured results. Future versions may support a workflow runner, but it is **not** required for the MVP.

## 6. Proposed architecture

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

## 7. MVP scope and release phases

### Phase 0: Repository intake and design

- Confirm product name and intended .NET target version.
- Inspect upstream licenses, dependencies, releases, tests, and command behavior.
- Decide per command whether to port source, adapt ideas, or independently reimplement.
- Inventory BCL APIs before writing new implementations.
- Define shared CLI contracts, output schemas, and compatibility targets.
- Establish reference test fixtures and benchmark methodology.

### Phase 1: Kernel and common infrastructure

- CLI entry point and dispatch.
- Lightweight command registration.
- Shared error/result model.
- File traversal where demonstrably shared.
- JSON output, cancellation, diagnostics, and configuration.
- Test harness and recipe execution harness.

### Phase 2: First useful release

Implement **five command families**:

1. `find`
2. `list`
3. `search`
4. `duplicates`
5. `disk`

Prioritize useful, well-tested subsets rather than claiming immediate feature parity with every upstream.

### Phase 3: Inspection and selection

- `view`
- `fuzzy`

### Phase 4: Structured data

- `csv`
- `json`
- `data`

Full jq or Miller language compatibility should be separately scoped; both could become disproportionately large subprojects.

### Phase 5: Composition and advanced agent integration

- Optional workflow execution.
- Typed input/output contracts.
- Capability discovery.
- Composable operations.
- Agent evaluation benchmarks.

### Phase 6: Publishing and maintenance

Cookbook content begins with the first command and grows continuously. Publishing gates must verify that documented recipes still run against the release being shipped.

## 8. Dark Factory operating model

Treat each command as a bounded workstream with clear ownership and acceptance criteria.

### Required intake artifacts

- Upstream repository and pinned revision.
- License and attribution review.
- Behavioral specification and compatibility scope.
- BCL API reuse matrix.
- Feature-gap and extension proposal.
- Test fixtures and golden/reference results.
- Cookbook chapter outline.

### Suggested agent roles

- **Intake/research agent:** Repository and license inventory.
- **Architecture agent:** BCL mapping, command contracts, scope control.
- **Implementation agent:** C# application-specific behavior.
- **Test agent:** Differential tests, fuzz/property tests where useful, cross-platform checks.
- **Documentation agent:** Recipes and machine-readable capabilities.
- **Release agent:** Build, package, verify, publish.
- **Review gate:** Reject untested behavior, undocumented breaking changes, unjustified BCL duplication, or unclear licensing.

### Acceptance gates

1. Code builds cleanly for intended targets.
2. Every new capability has automated tests.
3. Compatibility claims are supported by differential tests against pinned upstream versions where practical.
4. BCL functionality is reused rather than needlessly reimplemented.
5. Structured output conforms to a documented schema.
6. Destructive commands have explicit safeguards.
7. Every published recipe is executed and checked.
8. License notices and upstream attribution are complete.
9. No unverified feature is described as implemented.

## 9. Cookbook publishing plan

### Initial publication

**Working title:** *Toolsmith: The Complete Command-Line Cookbook for Humans and AI Agents*

Possible positioning: *One tool. Many capabilities. Verifiable recipes.*

### Suggested table of contents

1. Introducing Toolsmith and its design principles
2. Installation, CLI conventions, output contracts
3. Filesystem discovery (`find`)
4. Directory listing and metadata (`list`)
5. Content search (`search`)
6. Duplicate-file analysis (`duplicates`)
7. Disk usage analysis (`disk`)
8. File inspection (`view`)
9. Fuzzy selection (`fuzzy`)
10. CSV operations (`csv`)
11. JSON querying (`json`)
12. Record transformations (`data`)
13. Combining commands with shell pipelines
14. Agent discovery and machine-readable results
15. Optional native workflows
16. Error handling, verification, and recovery
17. Reference: commands, schemas, exit codes, compatibility

Sections for unimplemented commands should remain clearly labeled **planned** until released.

### Potential later focused volumes

- *Toolsmith: Filesystem Discovery*
- *Toolsmith: Search and Inspection*
- *Toolsmith: Structured Data Processing*
- *Toolsmith: Automation and Workflows*
- *Toolsmith: AI Agent Integration*

These would be **multiple books about one product**, not multiple separately maintained software ports.

### Recipe contract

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

## 10. Deliberate exclusions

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

## 11. Risks and open decisions

### Risks

- **Scope explosion:** Ten upstream utilities contain far more behavior than a first release needs.
- **False compatibility claims:** Similar CLI output is not equivalent to full upstream behavior.
- **Licensing:** Direct source ports may carry obligations not present in independent implementations.
- **Performance:** BCL-based implementations may differ from specialized native tools; benchmark before promising parity.
- **Cross-platform differences:** Filesystem case rules, permissions, symbolic links, encodings, and terminals vary.
- **Safety:** Duplicate cleanup and filesystem operations must default to non-destructive behavior.
- **Documentation drift:** Cookbooks must be release-gated by automated recipe tests.
- **Architecture bloat:** Shared services should exist only where there is genuine reuse.

### Decisions to make before implementation

1. Final product and book name; check trademarks and domain availability.
2. Target .NET version and distribution model (framework-dependent, self-contained, Native AOT feasibility).
3. Exact MVP feature subset and upstream compatibility claims.
4. Source port versus clean independent implementation per command.
5. License and attribution policy.
6. Machine-readable output schema and error contract.
7. Whether command modules are separate assemblies or simply separate namespaces/projects.
8. Initial cookbook publishing format and recipe harness.
9. How to benchmark human usability and agent task success.
10. How Toolsmith interoperates with Surly without duplicating its network functionality.

## 12. Where to resume next time

**Current conclusion:** Build **one BCL-first C# Toolsmith application**, excluding Surly, with modular commands inspired by fd, ripgrep, fzf, duff, gdu, exa, bat, csvkit, jq, and Miller. Publish one executable cookbook first, with optional focused books later. Start with `find`, `list`, `search`, `duplicates`, and `disk`.

### Recommended next session

1. Audit the five MVP upstream repositories at pinned commits, including licenses and test suites.
2. Write a concrete BCL reuse matrix and feature-parity boundary for each.
3. Define the CLI command interface, shared JSON schema, exit codes, and module contracts.
4. Prepare a Dark Factory master implementation task with independently assignable work items.
5. Create the initial cookbook structure and executable recipe-test harness.
6. Implement the smallest vertical slice: one command, its tests, its help, and a verified cookbook recipe.
7. Evaluate the vertical slice before expanding to the other commands.

### Copy/paste resumption prompt

> Resume the Oh Really Media Toolsmith project using this Markdown brief as the source of truth. Surly is already written and is excluded. Toolsmith is a single modular C# CLI and companion executable cookbook. Use the .NET BCL first and do not substantially reimplement BCL functionality. Begin by auditing the five MVP upstream references (fd, exa, ripgrep, duff, gdu), confirming licenses and compatibility scope, then produce a detailed Dark Factory implementation plan with acceptance tests and cookbook recipe gates. Clearly distinguish verified upstream facts from proposed features. Do not begin a broad ten-tool port until the first vertical slice is proven.

---

## 13. Reference links

- [Oh Really Media](https://www.ohreallymedia.com/)
- [Surly](https://surly.ohreallymedia.com/)
- [fd](https://github.com/sharkdp/fd)
- [ripgrep](https://github.com/BurntSushi/ripgrep)
- [fzf](https://github.com/junegunn/fzf)
- [duff](https://github.com/elmindreda/duff)
- [gdu](https://github.com/dundee/gdu)
- [exa](https://github.com/ogham/exa)
- [eza successor](https://github.com/eza-community/eza)
- [bat](https://github.com/sharkdp/bat)
- [csvkit](https://github.com/wireservice/csvkit)
- [jq](https://github.com/jqlang/jq)
- [Miller](https://github.com/johnkerl/miller)
- [.NET API reference](https://learn.microsoft.com/dotnet/api/)

**Document purpose:** Preserve the concept, decisions, constraints, candidate references, implementation sequence, and publishing plan so the project can be resumed later without relying on conversation history.
