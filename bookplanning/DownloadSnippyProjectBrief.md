# Snip and the Snippy Cookbook: Unified Command-Line Toolkit

**Oh Really Media | Project concept and resumption brief**  
**Recorded:** December 15, 2026  
**Status:** Proposed, not yet implemented  
**Names (decided December 16, 2026; formerly the working title "Toolsmith"):**  
- **Snippy:** the cookbook and the domain (`snippy.ohreallymedia.com`).  
- **Snip:** the console application the cookbook teaches, its command (`snip`), and its solution (`Snip.slnx`). NuGet package `Snippy.Snip`.  
- **Ported libraries:** one per upstream utility, named after the upstream like `Surly.Curl`: `Snippy.Fd`, `Snippy.Ripgrep`, and so on (see section 4).  
- Trademark check still pending.

## 1. Executive summary

Snip is a proposed **single, modular, cross-platform C# command-line application** combining complementary capabilities inspired by established open-source utilities. It will be developed with an AI-agent **Dark Factory** and accompanied by executable, human-readable and AI-agent-friendly cookbooks published by **Oh Really Media**.

The central engineering constraint is **.NET Base Class Library (BCL) first**. Snip must leverage existing BCL services and **must not substantially reimplement functionality already supplied by the BCL**. The value is in higher-level algorithms, command behavior, integration, orchestration, and verifiable recipes.

**Surly is explicitly excluded.** It has already been written and is a separate project, not a Snip port. Its software-plus-cookbook publishing approach can inform this project without absorbing its functionality.

**Key product decision:** Consolidate the remaining complementary utilities into **one executable (Snip) and one codebase (`Snip.slnx`)**. Each ported utility is its own library, named after its upstream (`Snippy.Fd`, `Snippy.Ripgrep`, and so on), separately testable and independently maintainable. Snip is the console that dispatches each subcommand to its library. Start with one comprehensive cookbook, then optionally publish focused companion volumes from the same software foundation.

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

### Name: Surly and Snippy as siblings

Snippy is named as Surly's sibling. Both are short-tempered adjectives with a hidden pun:

| | Surly | Snippy |
|---|---|---|
| Pun | Sounds like **curl** | **Snippets**, the cookbook's recipes |
| Domain | Network protocols and HTTP | Local files and data |
| Site | `surly.ohreallymedia.com` | `snippy.ohreallymedia.com` (proposed) |
| Console the cookbook teaches | surl (`Surly.Surl`) | Snip (`Snippy.Snip`, `Snip.slnx`) |
| Upstream ports | `Surly.Curl` | `Snippy.Fd`, `Snippy.Ripgrep`, and the rest in section 4 |

The two families share a publishing model but no functionality: Snip never touches the network.

## 3. Technical requirements

Constraints, BCL reuse, architecture, command contracts, acceptance gates, the recipe contract, and deliberate exclusions are in [SnippyTechnicalRequirements.md](SnippyTechnicalRequirements.md).

## 4. Proposed command families and GitHub inspirations

These are **candidate upstream reference implementations**, not approved code imports. Their current licensing, versions, maintenance, and feature coverage must be rechecked during project intake.

| Snip command | Library (NuGet) | Inspiration | Repository | Distinctive application functionality |
|---|---|---|---|---|
| `snip find` | `Snippy.Fd` | fd | [sharkdp/fd](https://github.com/sharkdp/fd) | File discovery, filters, ignore semantics |
| `snip search` | `Snippy.Ripgrep` | ripgrep | [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | Recursive content search, match context, ignore handling |
| `snip fuzzy` | `Snippy.Fzf` | fzf | [junegunn/fzf](https://github.com/junegunn/fzf) | Fuzzy scoring, ranking, interactive/headless selection |
| `snip duplicates` | `Snippy.Duff` | duff | [elmindreda/duff](https://github.com/elmindreda/duff) | Duplicate candidate grouping, content verification |
| `snip disk` | `Snippy.Gdu` | gdu | [dundee/gdu](https://github.com/dundee/gdu) | Hierarchical storage analysis and reporting |
| `snip list` | `Snippy.Eza` | eza | [eza-community/eza](https://github.com/eza-community/eza) | Rich listings, sorting, tree views, Git-aware presentation |
| `snip view` | `Snippy.Bat` | bat | [sharkdp/bat](https://github.com/sharkdp/bat) | Syntax-aware inspection, paging, safe display |
| `snip csv` | `Snippy.Csvkit` | csvkit | [wireservice/csvkit](https://github.com/wireservice/csvkit) | Tabular filtering, conversion, transformation |
| `snip json` | `Snippy.Jq` | jq | [jqlang/jq](https://github.com/jqlang/jq) | JSON query and transformation language |
| `snip data` | `Snippy.Miller` | Miller | [johnkerl/miller](https://github.com/johnkerl/miller) | Field-oriented record transformations and DSL |

Library package IDs follow the `Surly.Curl` pattern: `Snippy.` plus the upstream's name.

**Note:** The original exa project identifies [eza](https://github.com/eza-community/eza) as its maintained successor. Treat exa as a possible historical reference, not proof that its capabilities are unavailable elsewhere. Decided December 16, 2026: the port follows eza (v0.23.5). eza is EUPL-1.2, so `Snippy.Eza` is an independent reimplementation from its documentation and observed behaviour, never a translation of its source (ADR-0003 in the Snip repository).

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

## 6. MVP scope and release phases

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

## 7. Dark Factory operating model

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

See section 3 of [SnippyTechnicalRequirements.md](SnippyTechnicalRequirements.md).

## 8. Cookbook publishing plan

### Initial publication

**Working title:** *Snippy: The Complete Command-Line Cookbook for Humans and AI Agents*

Possible positioning: *One tool. Many capabilities. Verifiable recipes.*

### Suggested table of contents

1. Introducing Snip and its design principles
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

- *Snippy: Filesystem Discovery*
- *Snippy: Search and Inspection*
- *Snippy: Structured Data Processing*
- *Snippy: Automation and Workflows*
- *Snippy: AI Agent Integration*

These would be **multiple books about one product**, not multiple separately maintained software ports.

### Recipe contract

See section 4 of [SnippyTechnicalRequirements.md](SnippyTechnicalRequirements.md).

## 9. Risks and open decisions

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

1. ~~Final product and book name~~ Decided: Snippy (cookbook, domain), Snip (console, `Snip.slnx`), `Snippy.<Upstream>` (libraries). Still to do: check trademarks, reserve the `Snippy.*` NuGet prefix, check the `snip` command for clashes, and create the `snippy.ohreallymedia.com` subdomain.
2. Target .NET version and distribution model (framework-dependent, self-contained, Native AOT feasibility).
3. Exact MVP feature subset and upstream compatibility claims.
4. Source port versus clean independent implementation per command.
5. License and attribution policy.
6. Machine-readable output schema and error contract.
7. Whether command modules are separate assemblies or simply separate namespaces/projects.
8. Initial cookbook publishing format and recipe harness.
9. How to benchmark human usability and agent task success.
10. How Snip interoperates with Surly without duplicating its network functionality.

## 10. Where to resume next time

**Current conclusion:** Build **one BCL-first C# console, Snip**, excluding Surly, with one library per upstream (`Snippy.Fd`, `Snippy.Ripgrep`, and so on) inspired by fd, ripgrep, fzf, duff, gdu, exa, bat, csvkit, jq, and Miller. Publish one executable cookbook (Snippy) first, with optional focused books later. Start with `find`, `list`, `search`, `duplicates`, and `disk`.

### Recommended next session

1. Audit the five MVP upstream repositories at pinned commits, including licenses and test suites.
2. Write a concrete BCL reuse matrix and feature-parity boundary for each.
3. Define the CLI command interface, shared JSON schema, exit codes, and module contracts.
4. Prepare a Dark Factory master implementation task with independently assignable work items.
5. Create the initial cookbook structure and executable recipe-test harness.
6. Implement the smallest vertical slice: one command, its tests, its help, and a verified cookbook recipe.
7. Evaluate the vertical slice before expanding to the other commands.

### Copy/paste resumption prompt

> Resume the Oh Really Media Snippy project using this Markdown brief and SnippyTechnicalRequirements.md as the source of truth. Surly is already written and is excluded. Snip (solution `Snip.slnx`, NuGet `Snippy.Snip`) is a single modular C# console; each ported utility is a library named after its upstream (`Snippy.Fd`, `Snippy.Ripgrep`, and so on). Snippy is the companion executable cookbook. Use the .NET BCL first and do not substantially reimplement BCL functionality. Begin by auditing the five MVP upstream references (fd, exa, ripgrep, duff, gdu), confirming licenses and compatibility scope, then produce a detailed Dark Factory implementation plan with acceptance tests and cookbook recipe gates. Clearly distinguish verified upstream facts from proposed features. Do not begin a broad ten-tool port until the first vertical slice is proven.

---

## 11. Reference links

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
