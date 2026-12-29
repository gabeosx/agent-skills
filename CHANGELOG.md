# Changelog

All notable skill changes are recorded in this file. Each skill is versioned independently according to [Semantic Versioning 2.0.0](https://semver.org/), and this file follows [Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/). The canonical version of an active skill is the quoted `metadata.version` value in its `SKILL.md` frontmatter; an intentionally retired skill records its archive-contract version in `ARCHIVE.json`.

## Unreleased

### Repository

- Add reusable container skill fixtures for Apple Container, Docker Compose, the Dev Container CLI, and the VS Code Agents window. Keep the published repository free of generated logs, temporary editor profiles, and runtime state.

- Add an offline UX Designer benchmark with fixed briefs, pinned browser verification, and blind independent grading. Preserve all tested skill snapshots and browser evidence. Add a booking label regression and two blind comparisons for rich controls.

- Complete the skill-directory landing pages: all seven active skills now have human-facing READMEs. Keep directory links and emoji headings in the root catalog. Publish Natural Writing with a skill-specific tag and GitHub Release. Verify the 1.0.1 GitHub installation includes its README and matches all 14 tracked skill files; retain the readback and remove only task-owned validation resources.

- Restore emoji headings and skill-directory links in the root README catalog, preserving the updated descriptions and installation guidance.

- Verify Natural Writing 1.0.0 installation from published GitHub commit `ac8173c` with skills CLI 1.7.4 into a disposable Codex project. All installed files match the published source; remote discovery finds seven active skills and excludes archived Jev. Preserve both installation runs, the corrected ignored-metadata comparison, and the unsupported `--list --json` attempt under `evaluations/natural-writing/repository-docs/`.

- Preserve the retained unified-diff evidence verbatim, with a whitespace-check exception scoped to that artifact's required context-line spaces.
- Rewrite the public README catalog and installation path with Natural Writing, and review the Apple Container, MacWhisper, and archived Jev READMEs for reader needs and procedural coverage. Preserve historical studies, raw evaluations, and existing release records. Validate the published skill with the skills CLI.

- Corrected the root catalog entry for Apple Container Skill to cite release-aware guidance through Apple Container 1.5.0, matching the merged apple-container-skill 1.3.0 update.

- Recognize explicitly retired skills through validated archive manifests, preserve their historical source versions, and verify that no public installer entrypoint remains. Move Agent Browser Jev out of the active catalog and replace the repository's installation example with an active skill.

- Consolidate engineering instructions around existing authorization, proportional validation and concise skill routing. Apply the official Astra instruction guidance to the engineering agent while requiring Jev's runtime changes to earn their own evidence.

- Clarify that historical WebArena-Verified comparisons made without persisted-state isolation are invalid pending independent requalification; their recorded rewards, attempts and charges remain historical diagnostics. The new isolated development result is documented under Agent Browser Jev 1.3.0.

- Updated the Agent Browser Jev catalog entry for its WebArena-Verified lane and persistent campaign dashboard.

- Routed new benchmark integrations and benchmark-driven improvement campaigns through the reusable Benchmark Improvement Loop skill while preserving each affected skill's own release and validation requirements.

- Updated the skill catalog to point to the expanded component matrix, paired improvement study and optional Docker-contained BrowserGym lane.

- Updated the skill catalog description and setup link to match the simpler Agent Browser Jev README.

- Updated the Agent Browser Jev catalog entry for continuous control, resumable tasks and direct final-page evidence.

- Updated the Agent Browser Jev catalog entry and setup link for its simplified installation and fresh benchmarks.

- Added CI for Agent Browser Jev's offline regression suite on Node 20.3.0 and 24, including symlink installation behavior and the repository release contract.

- Added Agent Browser Jev to the skill catalog with `npx skills` installation guidance and a detailed human-facing README requested for this skill.

- Added canonical agent instructions and a dependency-free release-contract validator requiring every affected skill change to include an independent Semantic Version increment, a matching root changelog entry, relevant validation, and scoped cleanup evidence.
- Required repository-only changes to be recorded without inventing unrelated skill version bumps, and documented the definition of done and release-tagging workflow.

## apple-container-skill 1.4.0 - 2026-12-29

### Changed

- Clarify that `container run` and `container machine` use Apple's own macOS service, and retain the existing Docker backend when a project depends on Compose or the Docker API.
- Replace the command catalog with tagged upstream references and workflows for builds, networking, machine boot, and persistent state. Update the release guidance through Apple Container 1.8.0, including DNS aliases and the experimental cluster command changes.
- Make the diagnostic's default checks report host, CLI, and service status. The optional probe verifies image pull, guest DNS, and guest HTTPS separately.

### Validation

- Verify Apple Container 1.5.0 and isolated, signed 1.8.0 on arm64 macOS. Exercise build context, loopback HTTP, volume persistence, and diagnostics. On 1.8.0, verify custom-network peer access, embedded DNS aliases, and persistence across a Container Machine restart.
- Check current experimental cluster commands against Apple's tagged documentation. The prior live cluster test applies to 1.5.0.

## devcontainer-helper 1.2.0 - 2026-12-29

### Changed

- Preserve the project's existing client and configuration. Add focused troubleshooting for Compose service readiness, lifecycle timing, Dockerfile build context, and non-root workspace writes.
- Simplify the image starter to a name and verified image. Explain the standalone CLI's Node.js requirement, frozen Feature locks, and the distinction between Feature updates and project-owned version options.
- Add a short editor note for the experimental Apple Container engine in the VS Code Agents window, including the engine fallback and Compose limits.

### Validation

- Run image-based, Dockerfile, and PostgreSQL Compose fixtures with Dev Container CLI 0.93.0. Verify non-root writes, Feature installation, rejection of lockfile drift, hook timing, and database persistence.
- Verify the Apple engine selection, container ID, Feature, and creation hook in the VS Code 1.151.1 fixture. The agent prompt requires GitHub sign-in, so the in-container checks used Apple CLI exec. Compose 5.5.0 reproduced a Bake error. The Compose fixture passed with the regular Compose 2.40.3 builder.

## ux-designer 2.0.0 - 2026-11-21

### Changed

- Preserve visible control labels in computed accessible names, with guidance for text-rich buttons and responsive name checks.
- Start from the feature and its actual content, choose suitable art direction, and inspect the working interface at multiple widths. Match build, refinement, critique or specification work to the requested outcome.
- Replace fixed layout and typography prescriptions with task-shaped density, semantic design roles and conditional references for tables, navigation, forms and visual polish.
- Scope optional prototype CSS to `.ux-prototype` and remove its global margin, padding, heading and paragraph defaults. Projects that directly link to the old asset should opt in explicitly and apply their own page and component styles.
- Update sample text, status, control and focus color pairs. Keep the Tailwind v3 asset path and add an optional v4 CSS theme example.

### Validation

- Verify booking accessible names at 1440, 834 and 390 CSS px. The repair and independent rebuild each pass all 24 name checks. In the two fresh blind comparisons, the patched revision is preferred on both tasks. Both versions pass the scripted workflows and name checks.

## natural-writing 1.0.1 - 2026-10-23

### Added

- Add the human-facing README with installation, example requests, editing scope, source-fidelity boundaries, procedural-writing coverage, and links to the retained research and comparisons. Writing instructions and reference content are unchanged from 1.0.0.

### Validation

- Validate skill structure and README resource links; compare the documentation against the instructions and retained evidence. Prior behavioral results remain tied to their frozen 1.0.0 snapshots: the final procedural comparison passes 30/30 assertions in every arm, with no measured incremental benefit. No new behavioral improvement is claimed.

## benchmark-improvement-loop 1.1.1 - 2026-10-23

### Added

- Add the human-facing README with installation, example requests, requirements, workflow boundaries, and links to the existing instructions and resources. Agent instructions and runtime behavior are unchanged.

### Validation

- Validate skill structure, README resource links, source coverage, whitespace, and the repository release contract. This documentation patch does not repeat runtime or behavioral qualification.

## devcontainer-helper 1.1.1 - 2026-10-23

### Added

- Add the human-facing README with installation, example requests, requirements, workflow boundaries, and links to the existing instructions and resources. Agent instructions and runtime behavior are unchanged.

### Validation

- Validate skill structure, README resource links, source coverage, whitespace, and the repository release contract. This documentation patch does not repeat runtime or behavioral qualification.

## ux-designer 1.0.1 - 2026-10-23

### Added

- Add the human-facing README with installation, example requests, requirements, workflow boundaries, and links to the existing instructions and resources. Agent instructions and runtime behavior are unchanged.

### Validation

- Validate skill structure, README resource links, source coverage, whitespace, and the repository release contract. This documentation patch does not repeat runtime or behavioral qualification.

## github-scrum-flow 1.0.1 - 2026-10-23

### Added

- Add the human-facing README with installation, example requests, requirements, workflow boundaries, and links to the existing instructions and resources. Agent instructions and runtime behavior are unchanged.

### Validation

- Validate skill structure, README resource links, source coverage, whitespace, and the repository release contract. This documentation patch does not repeat runtime or behavioral qualification.

## natural-writing 1.0.0 - 2026-10-23

### Added

- Add a tool-independent prose drafting, editing, and review skill that addresses repeated rhetorical templates, generic significance, vague authority, and unnecessary formatting while preserving the writer's voice and useful structure.
- Make procedural checks observable and actionable, distinguish normal setup from conditional recovery, and require a separate coverage pass after substantial rewrites. Keep live UI and screenshot verification in the relevant documentation workflow. A source-boundary clarification prevents plausible checks from becoming invented product capabilities.
- Add audience and artifact-boundary guidance for source selection: omit irrelevant process narratives, hidden chat assumptions, genre contamination, and editorial commentary while retaining useful rationale, migration history, incident chronology, and audit evidence. Reframing history must not invent current specifications.
- Keep contextual pattern examples and research limitations outside the entrypoint. Treat supplied research as design input, with its unresolved citation markers explicitly unverified; avoid punctuation bans, invented human experience, and detector guarantees.
- Add synthetic development and reserved confirmation prompts, a fidelity-first editorial rubric, description-routing checks, frozen source snapshots, anonymized comparisons, and a reproducible exact-constraint checker. Evidence and validation are recorded in `evaluations/natural-writing/REPORT.md`.

### Validation

- The initial style study completes three paired development rounds and a six-case reserved confirmation set, preserving all 60 outputs and failed candidates. Its frozen v3 snapshot passes 64 task assertions and 21 exact/format checks across 14 scenarios. Independent agent review prefers it on three development pairs with five ties; confirmation yields five ties and one minor preference for baseline, with no critical failures or substantive regression. This is historical snapshot evidence; the editorial-boundary follow-up is recorded in `evaluations/natural-writing/editorial-boundaries/REPORT.md`. No human preference or universal improvement is claimed.
- Pass the skill-creator structural validator, resource-link and JSON checks, exact-checker positive and negative controls, frozen-source and reviewed-output checks, the release contract, and whitespace checks. Independently review 16 intended description-routing cases; actual automatic host selection remains untested.
- Complete an editorial-boundary test/fix loop against the pre-edit skill, preserving all 60 additional outputs. Independent review finds an unsupported sender-knowledge claim missed by the original assertions; supplement the next round's checks before output and repair that failure plus source-assessment commentary leaking into reference. The final candidate passes 85 assertions and 22 exact checks across 18 scenarios, including four earlier writing controls and five history-positive controls. It wins three development preferences with nine ties and two minor confirmation preferences with four ties; no critical or substantive final-candidate defect is observed.
- Review 22 description-routing cases after expanding documentation coverage. Retain one ambiguous error-only proofreading mismatch (21/22), without claiming actual automatic host selection or human validation. Preserve source snapshots, failed attempts, audit evidence and current-versus-historical study boundaries; remove only the task-specific temporary validation environment.

- Complete the procedural test/fix loop with 29 new drafts in old-skill, updated-skill, and no-skill conditions. Preserve candidate 1's unsupported preview-check failure (14/15 assertions); the source-boundary repair passes all 30 final assertions across five development and three reserved scenarios, plus the exact proofreading control. Both baselines also pass all 30; every final preference ties, so no incremental performance benefit is claimed. Matched inputs and common review assistance isolate this from the broader Formul.app workflow. See `evaluations/natural-writing/procedural-writing/REPORT.md`.

### Compatibility and limitations

- Initial release; no required runtime tools or external service. Complements domain and artifact-format skills. Local agent review is not human validation, a detector score, or proof of authorship. Host writing instructions already constrain both comparison arms.

## apple-container-skill 1.3.1 - 2026-10-23

### Changed

- Reorganize the README around installation, runtime requirements, workflows, and retained validation history. Describe the diagnostic helper's container, image-pull, DNS, and ping effects instead of calling it read-only. Runtime code and agent workflows are unchanged.

### Validation

- Compare the rewrite independently with the original, skill instructions, and diagnostic source; preserve version-specific validation limits. Check structure, local links, whitespace, and the release contract. No new container-runtime test is claimed.

## macwhisper 1.0.1 - 2026-10-23

### Fixed

- Explain installation, JSON status checks, and how the working directory controls the processed-session state location. Distinguish the unchanged transcript database from the writable local state file.
- Correct search documentation to match SQL substring queries; there is no FTS fallback. Document that the whole-line character and all-caps filters can discard legitimate speech, including non-Latin text and English curly punctuation. Runtime code is unchanged.

### Validation

- Independently compare the README with the original, environment defaults, state handling, search query, and filter code. Exercise the filter on synthetic text without reading private transcripts. Check structure, local links, whitespace, and the release contract.

## agent-browser-jev 2.0.1 - 2026-10-23

### Changed

- Clarify the archive README's installation status and link to the active catalog. Preserve the retirement date, failed and incomplete research, private-evidence limits, historical runtime 1.3.0, and the initial 2.0.0 retirement. No public installer entrypoint or runtime behavior is added.

### Validation

- Independently compare source coverage and archive metadata. Validate the manifest, preserved instruction structure in an isolated copy, public discovery, local links, and the release contract.

## agent-browser-jev 2.0.0 - 2026-10-02

### Removed

- Retire Agent Browser Jev as an installable skill. Remove its public `SKILL.md` and installation quickstart, preserve the former instructions with an archive notice, and record archive contract 2.0.0 in `ARCHIVE.json`. This incompatible distribution change takes effect on GitHub when published to the default branch; existing copies, old commits, tags and forks are not revoked.

### Added

- Publish a comprehensive retrospective research document covering the early gyms and Codex comparisons, general refactor failures, grounded controller and value-binding studies, discovery and ranking experiments, public MiniWoB/WebArena results, independent caller recovery, costs, benchmark-integrity corrections and final NO-GO pilots.
- Add an evidence register, public artifact fingerprints and curated summaries of the final bounded screen, external reference pilot and hybrid/mechanical pattern pilot. Preserve failed and incomplete trials, private-source provenance, scope gaps and the untouched 48-task confirmation cohort.
- Repair two offline mock-browser launcher filenames for Node 20.3 compatibility. Record their original and published hashes without changing runtime code or historical scored outcomes.

### Compatibility and limitations

- Keep the research source and evidence at their existing paths; executable package 1.3.0 and campaign-local candidate identities remain historical. Paid historical runners requiring the former entrypoint are no longer a supported turnkey interface. No new browser performance claim or paid campaign is introduced by the archive.
- Annotate historical study narratives so their snapshot-specific successes and provisional decisions cannot be mistaken for a supported current release. The final decision is archival; no broad acceptance or unfamiliar-task reliability was established.

## benchmark-improvement-loop 1.1.0 - 2026-09-28

### Changed

- Honor explicitly uncapped campaigns without repeated approval or invented retry ceilings. Preserve purpose-logged retries, frozen confirmation sets, independent scope checks and complete spending records; distinguish a runner's operational limits from the user's authorization.

- Include shared schema and attribute-set changes in effect audits, including changes persisted before a record save. Keep missing scope coverage separate from independently verified fresh-container isolation, and bind supplemental findings to the affected attempt.

- Require implementation changes and established limitations to update the affected skill's operating instructions before candidate acceptance. Put actionable caller guidance in that skill's `SKILL.md`, keep experiment evidence in references, and verify that the instructions match the current implementation.

- Require authored positive controls to prove target reachability across rendered pages, rather than only assigning expected state. Preserve and narrowly invalidate impossible fixture comparisons, with charges and attempts retained.

- Compare planning assistance against an equal-budget unassisted continuation, retaining the original goal and first helper return. Count reasoning-only intervention and planner usage separately, while including its charges in the campaign ceiling.

- Persist started arms and returned paid results before independent readbacks, so a verifier or browser failure cannot erase measured charges or turn an interrupted arm into an unstarted task.

- Distinguish incomplete pairs from contaminated comparisons so an unfinished arm does not erase separately verified results; carry retry counts, provenance and spend across internal campaign directories.

- Document effect-correct/partial-reward cases and require confirmed evaluator rejection causes to remain distinct from inferred explanations; forbid feeding hidden expected routes into the helper.

- Require persisted-state reset qualification through mutation and independent restoration readbacks on the actual runner path, including arm transitions, positive-control cleanup and a no-model check that dirty starts block scoring. Distinguish evaluator readiness from backend isolation and require runner enforcement for unattended work.
- Separate official reward, verified autonomous outcomes, completion reports, return-control rates, expected negative cases and caller-assisted recovery. Record caller effort and expose autonomy regressions, unknown measurements and per-family capability limits.
- Check wrong or extra effects even when official reward is full. Preserve invalid comparisons with linked evidence and visible invalidation in reports and dashboards; require harness requalification before a new frozen comparison without resetting budget, attempts or task provenance.

### Validation

- Reviewed the workflow against the observed reset-contamination, reward-with-handoff and extra-mutation cases. Validated both skill structures, local documentation links and the repository release contract; no browser or paid model run was needed for this documentation change. The Agent Browser Jev 1.3.0 adapter now implements and independently qualifies those isolation gates. Supplemental reviews are bound to report hashes and named actors without rewriting reward.

## benchmark-improvement-loop 1.0.0 - 2026-09-28

### Added

- Added a reusable benchmark campaign workflow for agent skills: qualify independent evaluators, freeze comparable baselines and first-attempt task sets, separate practice retries from untouched holdout evidence, and audit source changes, failures, charges and scoped cleanup.
- Documented the minimum manifest, trial, change and dashboard evidence needed to distinguish genuine transfer from benchmark-specific tuning without prescribing a particular benchmark runner or host service.

## agent-browser-jev 1.3.0 - 2026-09-28

- Keep the local dashboard available when source or state archives contain their own `manifest.json`. Use lightweight service health checks and share overlapping archive reads; failed startup no longer leaves an untracked server. The 25 dashboard and campaign checks pass, including the reproduced archive-discovery failure.

- Shorten the delegation entrypoint and route conditional control and recovery mechanics to a caller guide. Distinguish the maintained Reddit runner from the qualified private Shopping Admin prototype, and operational batch flags from campaign permission.

- Start a broader standalone RC campaign against the preserved v17 baseline, with a prospectively frozen comparison and separate development tasks. Add evaluation-side paired statistics that keep caller assistance, unknown effects, false completion and interrupted attempts visible; no broader performance gain is claimed before the new outcome audit.

- Add observed navigation history, direct inspection of indexed capture sections and a reset to the main capture after gestures. Track original relative numeric values separately for stably identified records and fields, preserving duplicate prevention across resume and uncertain dispatch. These changes remain under browser evaluation; neutral regressions and independent adversarial review do not establish broad task completion.

- Resolve a relative edit's record before comparing its logical field, and offer bounded numeric-value resolution before ordinary action ranking. The integrated source passes 550 offline tests. A matched authored comparison preserves fresh two-record completion and both negative controls, and repairs one previously exposed looping case; forced resume preserves both original values and avoids repeated writes but still requests unnecessary input. Keep these development outcomes separate from broad RC acceptance.

- Expose explicitly clickable browser references even when they use text roles, including section headings, with bounded owned labels and structural metadata parsing. Preserve authorization, native input gestures and rejection of fake metadata inside page text. An authored browser comparison improves 1/3 to 3/3 positive tasks with its negative preserved. The later repaired-source WebArena comparison opens the missing section and prepares a discount but still fails the complete rule in both arms; broad RC acceptance remains pending.

- Preserve serialized accessible names when browser reference metadata omits them. Combined testing caught this regression in the first clickable-control candidate; the repaired source passes the focused label checks, twelve native checks and the 532-test offline suite. Earlier authored results remain tied to their original source.

- Clarify the runtime's affected-object review for nested shared definitions, record fields with global visibility, and adding versus replacing records. Authored component decisions improve 13/14 to 14/14; the browser regression comparison completes all three authorized goals and preserves the unauthorized-change control in both versions, with no browser gain claimed.

- Include structured current-field evidence and original relative-edit values in completion review, with explicit omission and persistence limits. A fresh forced-resume comparison changes an unnecessary input request into completion without repeating the first edit; fresh multi-record and negative controls remain correct. A known literal-note false completion becomes a handoff but the edit remains unfinished. The combined development source passes 557 tests; these results do not establish broad WebArena acceptance.

- Prevent a later condition interpretation from overriding its own same-observation target mismatch. Preserve navigation and preparation exceptions. This closes the contradictory-override path; initial incorrect matches and false report completion remain possible, and a browser comparison's destination-classification regression is retained. Keep the separate report-qualification wording out of the prepared runtime.

- Record limited evidence from the earlier frozen runtime on nine public Shopping Admin instances: standalone full rewards 0/9→3/9, three wins and no losses or false completion, clearing that study's predeclared 25-point gate. Exact paired p=0.25 and the reporting-heavy practiced-family sample do not establish statistical significance or broad RC acceptance. Current Codex with Jev reaches 6/9 with 24 caller gestures and 12 helper invocations; retain its incomplete product-creation scope violation and independently reproduced application save defaults. Verify 470 offline tests and a fresh MiniWoB regression of 6/8→7/8. That campaign used no GPT-5.4 API caller and reconciled $2.641157022 of OpenRouter charges; current Codex cost is unmeasured. Historical checkpoints below retain their original outcomes.

- Require callers to check whether adding a missing field or option changes shared configuration. A record-edit request does not authorize a global schema change, and an unavailable requested value remains an unresolved requirement. This guidance follows an audited caller scope violation; it does not change the frozen helper runtime.

- Preserve bounded class and ARIA completion hints from observed non-secret text fields for model interpretation, without mapping class names to actions. This addresses omitted affordance evidence while preserving query-versus-selected-item verification.

- Clarify immediate query preparation versus final item qualification, and keep ranked-target identity separate from the requested operation in action reviews. Preserve wrong-field, incomplete-comparison and premature-commit rejections. The final frozen regression supersedes the earlier v15 MiniWoB rejection without erasing it.

- Distinguish discovering a requested item in a collection from opening its own details or settings. Preserve collection and dialog destinations when those are what the caller requested. Theme navigation remains unfinished in development; the clarification does not establish universal destination correctness.

- Review the established outcome before returning an unresolved input request, so an unrelated empty field does not force caller input after completed work. Preserve genuinely missing input, charge the review within the existing budget, and do not replay a browser effect. Development evidence and fresh validation remain separate.

- Keep speculative field checks from exhausting exact-value resolution for a later explicitly selected field. Fresh source and destination checks and the overall decision budget still apply. A neutral regression reproduces the earlier unnecessary missing-input return. The operationally shortened v9a comparison remains rejected (0/7 full standalone rewards in both arms); the final v17 evidence is separate.

- Retain compact leaf-cell names as observed row text, while excluding summaries of nested objects. Preserve containing-row and form ownership when large observations require line windows, keeping stable capture identities and including context within the size budget. Validate unnamed controls without assigning semantic eligibility in code.

- Clarify target checks on detail forms and distinguish membership of one object from completion of an entire set. Treat a supplied entity code as identifying the requested entity, without assuming its autocomplete query is committed. Multi-product discovery remains a documented caller boundary.

- Review every completion proposal against the requested target, including status-only pages, within the existing decision budget. Distinguish object identity constraints from authorized attribute edits, and prevent reused browser references from attributing unrelated values to historical field edits. The earlier v6 comparison remains rejected: standalone WebArena full rewards 2/9→3/9, one false completion, one wrong persisted attribute edit; MiniWoB regression 8/8→7/8.

- Prevent exact native-option echoes from becoming detached click targets after capture windowing. Carry observed placeholder and tooltip hints on unnamed or icon-only text fields, and require exact value readback before preserving existing text. Raw evaluator discrepancies and extra caller mutations are retained.

- Preserve large form fields and feedback while moving closed native dropdown inventories into separate captured windows; retain exact references and selected values. The WebArena study now uses the current agent by default and requires explicit selection of the legacy API caller, with caller effort and unmeasured costs reported separately.

- Prepare a renewed WebArena improvement campaign against the preserved RC: bound initial and post-action accessibility settling within the task deadline and preserve observed names on clickable generic controls. Keep its frozen comparisons and promotion decision separate from historical scores; use the current Codex caller rather than automatically dispatching the older GPT-5.4 benchmark caller.

- Revalidate 432 offline tests, both skill structures, 178 local file targets and the release contract; verify 174 new dashboard trial rows while retaining earlier scored cohorts and private-report isolation. Keep the retained helper runtime frozen and both prepared skill versions uncommitted.

- Complete a frozen, zero-retry public evaluation: all 39 supported MiniWoB families on two unused seeds score 59/78 current versus 60/78 prior Jev, with 55 complete reports each; six fresh Shopping Admin pairs tie 1/6. Preserve the autocomplete regression, rewarded handoffs and cancellation scope-evidence gap rather than claiming broad transfer.
- Preserve two newly evaluated Admin templates with 0/2 saved goals in all caller arms. All direct/assisted caller trials hit cost reservations; an unpaid replay isolates oversized observation transport and supports a future paged-observation experiment without inventing recovery success. Label caller browser counts as attempts and retain rejected dispatches. Reconcile $0.820877556 and remove only owned validation resources.
- Clarify ordinary caller handling of incomplete, changing or very large page captures: inspect the specific missing controls, preserve the original goal, and keep caller work visible as assistance. No helper runtime change or measured guidance gain is claimed.

- Order dashboard evaluation bundles by explicit evidence update time when present, preserving their creation time so a completed nested run does not hide an ongoing combined evaluation. Invalid update timestamps fall back to creation time.

- Clarify exact numeric substring selection for amount fields that display their unit separately, while preserving literal symbols in prose and identifiers. The change remains under development validation.

- Check the requested destination against the observed kind of view within the existing completion review; a contradictory collection-versus-item classification cannot certify completion. Semantic classifications remain model judgments requiring verification.

- Add bounded civil-calendar date alternatives derived only from explicit dates in the caller goal. Jev selects the relation and destination; code calculates exact dates, rejects stale/tampered bindings and never reads the machine clock. Ambiguous calendars and unsupported formats remain caller boundaries.

### Changed

- Preserve compact before/after field evidence in long handoffs, avoid numeric newline composition, and allow more time for delayed form controls. Numeric fields can bind exact numeric substrings inside currency or percentage expressions. Current-agent benchmark callers can inspect viewport screenshots, try uniquely observed text controls, and use coordinate clicks bounded by a fresh screenshot. Treat official evaluator exceptions as invalid comparisons rather than actor failures; the current Shopping Admin results remain provisional pending further qualification and scope review.

- Reject an additional destination classifier after both arms tie at 5/6 scoped authored goals, with requests increasing from 64 to 70 and no recovery from a clearer prefix key. Preserve a retained-controller check of three further authored edits, a separate successful picker and a missing-value boundary. A real GPT-5.4 caller recovers a natural picker handoff in three gestures, at higher cost than direct execution; guidance makes that takeover and its assistance explicit without excluding all pickers.
- Add independently qualified field-binding fixtures and transient-effect audits. Preserve strict raw flags while hash-bound reviews distinguish legitimate global lookup from saved record state; the dashboard exposes reviewed and original negative checks separately. Clarify actual caller read-command syntax without rewriting earlier measured trials.

- Put demonstrated limitations and practical caller responses in the skill entrypoint: handle unsupported gestures directly, supply exact content or unsupported calculations, resolve stalled discovery narrowly, and separate preparation from committing in workflows with observed binding/save failures. Preserve ambiguous goals, distinguish inconsistent capabilities from unavailable ones, stop unchanged retries, and keep increased caller assistance visible. Move the instruction to maintain caller guidance into Benchmark Improvement Loop.

- Restore trial-level fidelity for experiment bundles previously displayed as readiness checklists. The dashboard projects hash-checked frozen reports into separate cohort comparisons, completion/scope reviews, caller effort, source fingerprints and reconciled costs. Missing measurements stay unknown and expected negatives remain separate; older summary-only records are labeled explicitly.

- Reject a separate initial-capture settling variant despite a new autonomous price-edit reward0/1→1/1: its reserved review-count task remains unfinished, uses more calls and prematurely saves an unchanged form, clearing an unrequested price. Preserve the zero-charge bridge-allowlist failure, repaired qualification and source-specific timing/scope evidence.

- Add Jev-selected exact relative numeric values at the existing field-binding boundary. Code computes decimal amount/percentage alternatives and validates the live source; authenticated continuation prevents reapplying a change after history truncation. Four prequalified reserved authored positives improve1/4→4/4 with correct scope/reporting and the separate fraction negative is preserved. Retain423 offline checks and27 positive component regressions plus one negative; two public numeric pairs remain unfinished before binding, with no public gain claimed.

- Measure a new original-goal real-caller comparison: full reward standalone0/2, direct caller1/2 and assisted1/2. A caller derives one exact price and resumes Jev with zero caller gestures; reasoning remains assistance. Expose unassessed product-save defaults and spend-limited unfinished caller work instead of treating full reward as correct scope or broad delegation benefit.

- Preserve a qualified Shopping Admin prototype and new-family public failures: six development pairs tie1/6, while a mechanical waiting candidate fails reserved reporting (0/2 with a false completion) and is held back. Extend independent restoration to56 source tables, expose an unrequested saved price change and reproduce a notification server error without a model. Keep Jev semantic control, original goals and caller assistance distinct.

- Establish per-object eligibility before ranking and assess named collection identity in a focused Jev request. A paired authored sample improves scoped autonomous completion 1/4 to 4/4 and separate negatives 0/2 to 2/2, with additional calls visible. Preserve fixed target identities, 3/3 batch regressions, 27 component positives plus one negative, and 418 offline tests. Reject three action-local picker variants after public regressions; retain their failures and make no new WebArena or unseen-family claim.

- Compare preserved implementation families without pooling unlike benchmark samples. Recommend grounded flat selection with focused semantic bindings and code-owned mechanics; document the matched picker regression, missing eligibility-before-ranking boundary and separate experiments for narrower specialist authority. Preserve the retained runtime and distinguish design recommendations from validated performance.

- Complete nine isolated real-caller trials on three practiced WebArena tasks: direct caller / Jev / caller-with-Jev reach 2/3, 0/3 and 3/3 saved goals, with recovery required for every delegated task. Preserve a false complete report, a saved goal with a cost-stopped incomplete return, partial official reward and higher assisted cost. Exhausted public attempts remain retired.
- Preserve exact readonly display text separately from empty native values so Jev can recognize a selected custom dropdown. A new authored picker reduces 15 to 8 calls; reserved authored workflow goals improve 0/2 to 1/2. Keep a wrong-topic ranked edit visible and hold back a membership classifier that avoids the edit but still fails completion. Validate 27 positive components, one negative, 411 offline tests, source freezes, independent scope and provider-reconciled charges.
- Correct an authored verifier that treated redundant same-value reselection as a wrong effect, retaining original flags and reporting the gesture as overhead. Show completed scored summaries on the persistent dashboard without labeling them pending preparation. Keep official reward, saved goals, scope, reporting and caller work distinct.
- Bind picker requirements, selection readbacks and observed options through Jev, including ordinary textboxes with detached suggestions. Separate caller requirements from option availability, assess proposed item identity with focused Noul questions, share bindings with normal action review and retain bounded query preparation. Preserve literal text, existing selections, caller values, permissions and incomplete returns.
- Preserve failed picker variants and a query-driven regression; the frozen authored transfer improves 3/4 to 4/4 verified goals and complete reports with about 17% more cost. The retained build passes 27 positive components plus one negative and 408 offline tests. The initial eight-family MiniWoB sample ties 5/8; a detached-list extension improves a three-family sample 2/3 to 3/3 goals with complete reports unchanged at 2/3 and calls 40 to 59. Final checks preserve that booking and repair an authored missing-target wrong save. Fresh-instance variation, blocked shortest-flight search and earlier wrong-date/food failures remain explicit; no WebArena gain is claimed.
- Hold back an additional discovery-condition classifier: nearby authored and fresh public comparisons tie, and successful targeted recoveries do not isolate a benefit from the new decision. Preserve provider errors, separately measured recovery, independent scope audits and visible reserves.
- Add rendered picker workflow qualification and independent event verifiers, persist effects before metering failures, and support explicit component time/spend limits and single-arm BrowserGym diagnostics without fabricated pairs. Requalify WebArena restoration in both arm orders and official evaluator controls after the harness change. Preserve a provider timeout and recovered code-only accounting defect without inventing scored outcomes.

- Complete the isolated WebArena caller comparison: direct caller, Jev and caller-with-Jev reached 5/5, 2/5 and 3/5 saved goals across four fresh practiced-template instances and one practiced diagnostic. Repaired transient wrong edits lower strict goal-plus-scope counts to 4/5, 2/5 and 2/5. Keep official reward, caller work, incomplete returns and follow-ups distinct. Correct overly conservative caller request reservations using measured unchanged prefixes, with explicit budget-stop evidence and preserved unknown-charge blocking.

- Respect observed ARIA readonly fields and separate text descendants of custom comboboxes. Recheck readonly state before fills to prevent a reproduced wrong-focused-field edit; retain click inspection. Nearby components and MiniWoB input checks pass without a net completion gain, while editable-picker false completions and the partial-reward WebArena retry remain documented.

- Assess external architecture feedback against prior experiments, add a regression proving late collection routing already activates, and document semantic responsibilities and rejected versus untested ablations. Preserve the existing CLI authorization contract and keep experimental reviewer simplifications separate from default behavior.

- Reject the tested shorter action reviewer for promotion: it ties on 13 authored positive goals and three negative checks, then loses an autocomplete goal in the completed five-family MiniWoB comparison (5/5 current versus 4/5 shorter). Preserve the interrupted, unscored 34-family continuation and aggregate charges; do not claim a completed 39-family comparison.

- Reap orphaned benchmark browser processes with container init and journal ordinary helper results and episode phases before evaluation/teardown. Recover partial evidence without inventing reward, stop on infrastructure failures or unknown charges, and use exact observed button names in scripted MiniWoB controls.

- Keep the newest evidence visible on the dashboard, including completed reviews with gaps; an older stored nonterminal status no longer implies that its campaign is still running. Validate 382 offline tests, process reaping and interrupted-result recovery, and requalify the changed WebArena harness before cleanup.

- Retain bounded earlier after-action readbacks in handoffs and guide callers to assess identity, scope, coverage, omissions and later conflicting actions before revisiting pages. Preserve unknown outcomes and missing readbacks; the output adds no Jev calls, completion assertions or resume authority.
- Record the initial null result and the guided improvement: one completed authored task needed two caller decisions and zero gestures versus nine and four with the original handoff; a fresh forced interruption needed nine decisions and three gestures versus 23 and ten. Both pairs retained correct goals and scope. Cases without extra-history exposure are excluded from attribution; autonomous capability is unchanged.
- Validate 364 offline tests, exact output equivalence on 16 scored helper returns after a null-readback guard, and isolated state/effects across 15 runs. Reconcile $0.977934 in additional charges; retain all original and follow-up evidence under the existing pending release.

- Measure actual caller delegation on six authored positive workflows: all six finished with correct scope, versus standalone Jev's five goals and four complete reports. Reduce caller decisions from 50 to 22 while retaining nearly equal total cost, one real composition/resume intervention and costly verification after a successful handoff. Preserve the direct caller's ranking scope failure and its separate successful refresh-guidance diagnostic; no public-benchmark advantage is claimed.
- Include standard browser refresh guidance in both caller arms, snapshot API request receipts before conversation growth, and reject missing cleanup evidence. Preserve the original scored adapter, failed provider start and reporting limitation. Validate 360 offline tests and reconcile $0.331661 in additional study charges; the helper runtime is unchanged.

- Add a metered three-arm workflow study with isolated caller-only, Jev-only and real caller-delegation runs. Restrict the independent caller to observed browser controls and installed guidance; retain first helper outcomes, actual recovery, shared action/time limits, caller effort and independently checked effects separately. Qualify rendered controls and restoration before scoring, and leave composed-content meaning for supplemental review.

- Focus the skill entrypoint on everyday delegation: goal framing, exact input, completion evidence, bounded continuation and useful caller takeover. Move control/classifier details and development validation into optional references, preserving the invocation contract and known limitations.

- Route coherent repeated-effect goals through Jev-bound fixed target sets, retaining exact identities, per-target effects and encrypted continuation through score changes. Keep semantic binding and effect satisfaction explicitly model-assessed; callers still supply goals without end-to-end plans.
- Gather complete structural windows from one capture and restore the original section before selection. Preserve collection prefixes, grouped numeric metrics and layout-table ownership; bound discovery attempts without hardcoding website routes.
- Disable specialized multi-page member traversal after wrong-author effects; retain general-controller fallback. Preserve the invalid unreachable-target fixture, its repaired diagnostic and all failed variants. Add a reusable independently checked execution fixture suite.
- Record the narrower v17 outcome: routing ablation 2/2 versus unconditional v13's 1/2; five unopened WebArena instances 3/5 in both v17 and original v10; MiniWoB 27/39 versus 28/39, with 26 versus 27 also reported complete. Current positive components passed 27/27; execution fixtures passed 3/3 plus two negatives; scripted continuation required one caller budget renewal. Keep the autonomy regression, uncertain review-content case and unassessed broad scope visible.
- Validate 352 offline tests and reconcile $1.239962 in additional measured charges against provider usage. Current capability claims are attributed to frozen sources; no full-benchmark or unseen-family reliability is claimed.

- Initially retained v10 after goal-only planning experiments tied it at 3/7 WebArena development goals and 2/7 unopened instances of practiced templates. A separately metered independent planner recovered one verified goal in three cases but introduced a wrong ranked-target effect; keep assisted success, partial official reward and unfinished reporting distinct.

- Clarify that callers supply goals, not end-to-end browser plans. Preserve failed task-state, context-reduction and review-removal experiments; ordinary discovery remains Jev work, and unresolved discovery remains unfinished.

- Verify saved forum name, title, description and sidebar in WebArena persisted-state audits and restoration controls. Attribute independent planning explicitly in benchmark results and include its separately measured charges; unknown assisted cost stops the campaign.

- Distinguish href-bearing links from pointer-only link-role controls before activation. A no-model calendar reproduction showed that indiscriminate focus/Enter activated the previously focused date field; the repaired adapter navigates without changing its value.

- Bind exact caller or observed source text to missing fields through Jev judgments and code-owned byte copying, source freshness and destination readback. Rejected or transformed input returns `input_not_accepted` before a later commit; readonly plaintext may be copied as a source.

- Prepare exact source bindings for empty destinations before action selection, batching independent fields while retaining focused single-field state. Keep dependent excerpt choices sequential, invalidate bindings with changed observations, and count all assessment calls. The frozen fresh-seed comparison reached 29/39 practiced-family MiniWoB goals versus 28/39 for conditional binding, with 28 versus 27 also reported complete; this is limited development evidence, not unseen-family coverage.

- Display returns after full official reward separately from returns after independently reviewed goals. Keep completion claims without full reward distinct from independently contradicted claims, so absent supplemental audits cannot hide reporting friction.

- Expose readonly textboxes for click-based inspection while continuing to withhold typing, allowing supported pickers to become observable without inventing a date workflow.

- Record numeric decision distributions in development event traces and compare a documented operation/target factorization against the flat selector. Keep the default unchanged; preserve the short variant's false completions and the full-description variant's extra cost.

- Document official Jev usage patterns beyond classification, their evidence and uncertainty requirements, and the distinction between Jev-only control and generative caller assistance.

- Extend benchmark task metadata for a predeclared 12-family MiniWoB transfer sample, retaining unchanged goal-value extraction and official evaluators. Preserve its frozen first-attempt outcomes separately from subsequent targeted runtime development.

- Share current native-option labels and selected flags across selection, action and completion reviews, closing a missing-observation gap without another classifier call or a task-specific desired-set rule.

- Reconsider conflicting semantic prerequisites through a bounded applicability review, preserving uncertainty and action permissions. A commit control can act on a previously selected object; it need not itself satisfy that object's ranking predicate. Share observed input-change facts with immediate-action review so matching editable text is not mistaken for a saved outcome, without adding calls for the evidence itself.

- Select search queries as exact complete spans after establishing their start, and preserve the second query attempt until it is needed. Keep sentence punctuation out of word boundaries while retaining internal domain dots. Classify whether a page restriction exists before classifying its page type; preserve the false-veto regression that motivated this dependency.
- Add observed-text-preserving line additions alongside whole-field replacement. Bound exact field reads, exclude masked/readonly values, and stop a stale append before dispatch; retain the original destructive replacement failure and its isolated repair evidence.
- Distinguish qualified target predicates from required page types, assess the proposed object rather than the entire mixed collection, and retain target uncertainty without blocking useful navigation. Treat empty keyword search as incomplete discovery and a complete correctly scoped empty set separately.
- Allow bounded continuation review after rejected completion or selection. Preserve a rejected proposal-omission experiment that increased real-task calls without progress; all authorized alternatives remain available. Increased handoffs, calls and regressions stay visible.

- Replace a coarse content-role conflict with direct, advisory Jev assessment of whether a literal belongs in the proposed field and object. Keep immediate-action review responsible for dispatch; preserve supplied-value aliases and the false-veto regressions that motivated the ablation.
- Retain up to two bounded executed readbacks, prior target ownership and observed icon hints in caller handoffs. Mark all such references historical, keep unknown readbacks absent, and report the added caller payload separately from autonomous capability. This output enrichment adds no model calls.
- Expose unique observed SVG text through the existing exact-text browser action, without guessing coordinates or numeric task rules. Withhold this fallback on limited or ambiguous observations and keep unreferenced graphics distinct from general visual control.
- Expose native numeric stepping with value readback and clickable-image metadata for Jev to interpret. Keep opaque icon meanings unresolved through a focused question inside action review, retain the failed guessing experiment, and include observed hints in caller handoffs.
- Distinguish a pending autocomplete query from an existing-item selection and permission to choose any matching item from a particular target. Share applicable code comparisons across source, action and completion reviews while retaining uncertain model bindings and all authorized alternatives.
- Expand the restoration-qualified Reddit adapter with seven task templates selected from metadata before opening their goals; keep missing-input and unsupported-operation outcomes in the selected cohort.

- Preserve object ownership, parent relationships and direct text from one accessibility capture. Let Jev inspect bounded structural windows of a large page without browser navigation or another semantic classifier; invalidate captured windows after gestures and keep read-only inspection separate from browser actions. Current execution evidence is documented separately from earlier snapshots.

- Review proposed actions and unfinished handoffs with focused Jev decisions, retain unresolved proposal evidence for callers, and require positive context for explicit source prerequisites. Separate field-role and literal-role judgments expose some wrong-content assignments without generating missing text.
- Supply action review with conditional code arithmetic and accumulated positions; distinguish branch expansion from final selection. Preserve exact caller-value aliases so legitimate reuse cannot acquire an exclusive role veto. Mark compact observations limited and preserve the rejected article-excerpt experiment with its goal failures and regression evidence.
- Recover discovery queries from exact caller-goal spans, reauthorize each resulting fill, bound serialized choices and historical readbacks, and activate observed links through focus/Enter to avoid wrapped-text pointer misses.
- Keep complete restoration-verified pairs scoreable when another pair is unfinished; expose incomplete comparisons separately from state-invalid evidence. Preserve frozen candidates, original failures, scope audits and conservative provider-charge reserves.

- Preserve observed control order, preview later control windows, and expose bounded link-destination hints without URL credentials, queries or fragments. Stage explicitly required source-page navigation separately from the final effect; inspect active filters before treating an empty view as absence. A narrow completion review distinguishes prepared forms, committed outcomes and uncertain evidence within the existing Jev budgets.
- Add scope, preparation and caller-boundary counterexamples and retain failed prompt variants, autonomy regressions and exact source snapshots. Report correct persisted effects separately when the unchanged official evaluator rejects a submission route.
- Interpret explicit page requirements with caller-text evidence and distinct before-effect, at-effect and final-state timing. Refresh semantic bindings when observations change, retain unknown interpretations, and make model-derived constraints advisory instead of silently pruning authorized controls. Normalize supported whole compound numeric phrases; retain unsupported expressions without substituting partial numbers. Preserve the original caller goal and expose bounded executed readbacks. Review explicit page-condition completions and proposed handoffs using raw evidence without prior model verdicts; keep same-model assessment distinct from verification.

- Replace WebArena's ineffective `/init` reset with a fresh pinned backend per arm, persisted-state readbacks, exclusive environment locking and enforced no-model isolation/evaluator qualification. Preserve each arm before proceeding, stop on missing or dirty evidence, and restore mutations after positive controls and successful studies.
- Mark unqualified historical WebArena comparisons invalid throughout dashboard views while retaining raw diagnostics, costs and attempts. Append hash-bound scope reviews and display official reward, verified goals, completion reports, return reasons, caller intervention and incorrect effects separately.

- Publish a capability and takeover scorecard with per-control fixture coverage, known failures, explicit caller-only boundaries and separate counts for verified state, completion reports, expected handoffs and caller-assisted recovery. Expose non-complete returns despite full task reward, preserve each tested snapshot's results, and keep autonomy regressions visible in evaluation updates.

- Support productive delegation with structured incomplete-run handoffs: preserve the current intent, action/readback outcomes and observed navigation attempts so the calling agent can take over and resume. Supply bounded progress facts to Jev without extra model calls, forced exploration or blocking handoff. Reset route assumptions after caller intervention, preserve uncertainty, and keep caller-assisted results separate from Jev-only completion.

- Separate narrow semantic goal binding from exact numeric comparisons, combined text matching and sequential page-position tracking. Distinguish ordinal positions from labels and identifier digits, preserve observed submenu metadata on hover actions, and recognize flat document-level collections. Assessments consume existing decision and spend budgets. All runtime scripts are included in external-study and live-fixture source inventories.

- Removed benchmark-sentence and forum-specific action filtering, route instructions, inferred ranking claims, and automatic instructions to undo an existing subscription. Completion is assessed from the whole caller goal and observed state; it is not gated by the first verb or an unrelated successful control.
- Expose menu, tree, checkbox and slider affordances from observed UI structure across task wording. Settle text-entry updates without goal-keyword checks, stop repeated ineffective key presses, and allow identically named tree targets on different pages. Page large authorized action sets within the decision budget instead of removing controls for one known task family. Keep current-step action history separate from completed steps.
- Pass only quoted goal literals through the benchmark value adapter without task-ID or sentence-template branches. Adapter changes and browser-controller changes must be interpreted separately.
- Distinguish accumulated development results from coverage of the latest recorded candidate fingerprint. Exclude post-development holdouts and later-version trials from the frozen first-attempt view, and display untested tasks rather than implying a final implementation score.
- Add general-improvement acceptance rules covering paraphrases, alternative layouts, already-satisfied state, wrong targets, regression coverage and unopened task families.
- Improve goal-driven exploration of observed branches, submenus, search fragments and prerequisites. Separate current control values from historical gestures so stale slider values do not cause an extra adjustment, and distinguish preparing a form from committing it.

### Fixed

- Preserve text-edit fixture results and charges before final browser snapshots; keep interrupted verification separate from successful paired results.

- Record pre-dispatch failures as zero charge only with explicit no-dispatch evidence; keep unknown model charges conservative. Record caller participation in every benchmark suite, preserve partial reward labels, bind historical caller audits to reports without overriding measured assistance, and drain large status JSON before process exit.


- Retain complete observed entries from both ends of oversized accessibility trees, preserving matching browser references.
- Complete captured mutation responses after the browser action settles, preserving request payloads and response bodies needed by the unchanged WebArena-Verified evaluator without reading a body inside Playwright's synchronous callback.
- Retain continuation-campaign support and the historical development and holdout evidence. Earlier task-specific fixes from the pending patch are superseded by the general controller revision above.
- Reach the end of a uniquely observed long readonly or disabled text area with an element-scoped scroll and verify the resulting state. Recover missing readonly metadata only through already-observed long text-field references.
- Allow unknown-charge reconciliation for scored reports as well as interrupted reports; a valid reward does not settle a failed provider request.
- Count failed decision requests, preserve unknown charges as unknown, and return sanitized failure diagnostics without automatic provider retries or model fallbacks. Local live-validation runners stop on unmetered requests, and component reports hash the helper actually executed.
- Discover campaigns nested inside evaluation bundles in the persistent dashboard, refresh their progress, and retain separate accumulated and current-candidate score views.
- Preserve existing selections when adding observed native multi-select options, recover labels on selected options, and withhold ineffective scrolling across an unchanged observation even when directions alternate. Alternative navigation remains available.

### Validation

- The finalization candidate passes 432 offline tests, both skill structures, 139 local links and the release contract against HEAD. Prequalified authored development ties at 5/6 scoped goals; three further reserved edits and a separate picker complete, while missing values stop correctly. Preserve 24 trial rows, raw strict-audit failures, hash-bound record reviews and the independent caller's added work. This pass costs $0.083351026, matching provider usage; conservative cumulative accounting is $32.024863338/$40, leaving $7.975136662. All owned fixture browsers, servers and temporary validator containers are closed; the persistent dashboard and shared benchmark image remain. No new public benchmark score, commit, publication or global install is claimed.

- Tested history retention, inspection memory, separate object membership, model-bound arithmetic, structured goal instructions and advisory target identities. No browser variant qualified for promotion; the v10 runtime remains unchanged. Preserve 54 authored browser trials, 67 decision diagnostics, an ineffective initial fixture, ambiguous-label review and all failures. Additional charges reconciled to $0.361893; conservative cumulative accounting is $23.256749 of $40. The capability report and persistent dashboard distinguish these experiments from official benchmark scores.

- The goal-discovery campaign preserved the v10 runtime and passed 304 offline tests, both skill structures, local links and release-contract checks. Frozen local variants, restoration-qualified external development, unopened instances and separately attributed independent-planner recovery remain distinct. Provider usage matched $0.716347 of additional measured charges; cumulative accounting is $22.894857 of $40 with prior reserves retained. All owned browser/backend resources were cleaned up; the persistent dashboard remains available.

- The preceding structural-evidence v20 passed 280 offline tests and all 27 component, seven scope and six query/content goals, plus one expected negative per lane. Fresh practiced-family MiniWoB reaches 41/42 official goals versus 39/42, with 41 correct completion reports and no false claim; six known weak families reach 3/6 versus 1/6, including one return after goal. A predeclared 12-family transfer sample reaches only 1/12 in both arms, exposing general value/text-copy and visual-control gaps; the candidate reports its one success while baseline returns control. Latest broad WebArena v19 reaches 2/7 official full rewards in both arms, with two candidate scope failures; v20's targeted native-selection check reaches 1/2 versus 2/2 for unchanged v19. No broad WebArena or new-family gain is claimed. Preserve the native-selection repair, source-identical variability, all regressions, partial-reward scope audits and two conservatively reconciled text-edit interruptions. Cumulative measured charges are $4.206057; cumulative accounting is $21.734632 of $40 including overlapping reserves. Both skill structures, links, release contract, frozen source/report/event checks and scoped cleanup passed. Independent caller effort remains unmeasured.


- The preceding selected action-review v12 passed 231 offline tests and all 27 component, seven scope and six query/content goals, with one expected negative per lane. Its fresh MiniWoB sample (21 practiced families, seeds 1047–1048) reaches 40/42 goals versus 38/42 baseline, with 41 completion claims each: one versus three false claims and one unfinished handoff each. The final three unopened Reddit instances earn 3/3 official reward in both arms, but only 2/3 full goals are independently verified; the title-only review interpretation remains unassessed. No broad WebArena or unseen-family gain is claimed. Earlier source/recipient failures, inconclusive excerpt-removal ablation, incomplete provider-error pairs and stronger historical controls remain preserved. Cumulative measured charges are $2.744528; conservative accounting is $19.469838 of $20, with overlapping unknown-charge reserves explicitly separate from billed-cost claims. Both skill structures, local links, release contract, source/report hashes and scoped cleanup passed. No independent caller LLM was evaluated.


- The preceding requirement-interpreter runtime passed 204 offline tests and the reordered 27-goal component matrix plus one expected negative; the accordion pass is a targeted repair. On 21 practiced MiniWoB families / seeds 1031–1032, it reaches 42/42 goals versus 42/42 baseline and reports completion 40/42 versus 38/42. The six-family unopened holdout reaches 1/6 in both arms, with five candidate non-complete returns versus four baseline returns; no transfer gain is claimed. That snapshot's isolated WebArena scores were 4/8 official versus 5/8 and 5/8 scope-correct goals versus 6/8; 1 false completions remain. Earlier compound/timing fixtures improved from 5/8 to 8/8 on v5, not the final snapshot. Two provider failures, their incomplete comparisons and conservative charge reserves remain recorded. Cumulative accounting is $5.755854 under the renewed four-hour / $20 allowance. No independent caller-LLM improvement is claimed.


- The preceding frozen scope/completion revision scored 5/8 official WebArena rewards versus 3/8 baseline, with 6/8 independently scope-correct full goals versus 2/8. One source-page failure and one unassessed interpretation remain; all eight returned completion. The same runtime reached 42/42 MiniWoB goals in both arms, but returned completion in 38/42 versus 39/42, exposing a reporting regression. It passed 27 positive component goals plus one expected negative, seven positive scope goals plus one expected negative, and six delegation checks including two scripted caller recoveries. Progress reached 8/8 states with 7/8 completion reports. All 183 offline tests passed. Final reporting changes were requalified without model calls. Cumulative accounting is $1.550389302 including the prior reserve; all failed variants remain preserved. No untouched-family or independent caller-LLM gain is claimed.


- The repaired WebArena runner passed persisted mutation/reset/readback and dirty-start dispatch controls, then ran eight clean isolated episodes across four known tasks: both arms scored 2/4 official full rewards and 1/4 scope-correct goal completions. Each arm reported completion 4/4, with two false completion claims, three scope failures and no caller intervention. No controller change or unseen-family gain is claimed. The paired study took 133 seconds and cost $0.017396694; cumulative accounting is $1.019540004 including the prior reserve. Final lifecycle hardening was requalified without a model. All 170 offline tests, both skill structure checks, 41 local link checks and the release contract passed; campaign-owned containers and network were removed while preserving the dashboard.

- The delegation revision passed 161 offline tests and 6/6 live handoff/continuation checks, with scripted caller recovery reported separately. Its final frozen MiniWoB sample scored 42/42 versus 40/42 on two predeclared fresh seeds across 21 practiced families, with two wins and no regressions. The preceding snapshot scored 41/42 on development seeds and passed 28/28 components; its progress fixtures achieved 8/8 verified states but 7/8 strict completion reports. A four-task WebArena pilot is excluded from improvement claims because persisted state survived resets between arms; raw reports and the reset blocker remain visible. Cumulative accounting is $1.002143310 including the prior reserve, below $2. These results do not establish full-benchmark, novel-family or independent caller-agent reliability.

- The preceding constraint-extension source scored 42/42 on development seeds and 41/42 on predeclared fresh seeds across 21 selected MiniWoB families, against 37/42 and 39/42 for the saved pre-extension controller. It passed 148 offline, 28/28 live component and 8/8 live progress checks. Earlier perfect matrices and subsequent failures remain preserved. Six constraint-fixture states were verified on a preceding runtime, with a separate 5/6 completion-report result. Total accounting across all windows: $0.455258706 measured plus $0.460163634 reserved, below $2. This is not a full MiniWoB or novel-family claim.

- The initial frozen, zero-retry MiniWoB comparison on 21 practiced task families and two then-fresh seeds scored 33/42 for the first 1.3.0 refactor versus 41/42 for saved 1.2.1: eight regressions, no wins and one shared failure, including four false completion reports. Both arms used the same literal-value adapter and official BrowserGym reward. That snapshot failed the regression gate; its failures and source snapshots remain preserved. The 84 episodes took 305 seconds, cost $0.02390115 in reported model charges, and all 42 pair containers were removed. Later runtime changes were evaluated separately.
- Continued evaluation first reached 42/42 on one frozen practiced matrix, then exposed four failures on predeclared fresh seeds (38/42 versus 39/42 baseline). After general multi-select and ineffective-scroll repairs, the first-window frozen matrix scored 39/42 versus 38/42 on newly reserved seeds 1005 and 1006, with 2 paired wins and 1 regression. No matrix was resampled or relabeled as a full MiniWoB score. An interrupted qualification and a failed exploration repair remain in the evidence.
- In that first window, all 132 offline regressions and the frozen runtime's 28/28 component checks passed. Eight live progress counterexamples passed before the final scroll-loop refinement. Structural validation, documentation resources, source/report hashes, the release contract and scoped cleanup were checked. Total campaign accounting: $0.183250284 measured plus $0.460163634 conservatively reserved, within the original $2 and 60-minute limits. No novel-family generalization claim is supported.
- The preceding continuation campaign's 3/4 repaired development result and failed one-attempt holdout remain historical evidence for its saved source snapshots, not this refactor.

## agent-browser-jev 1.2.0 - 2026-09-28

### Added

- Added BrowserGym's official WebArena-Verified adapter and WebArena-Verified 1.2.3 to the contained benchmark image, with a pinned, scoped Reddit environment lifecycle and a four-task browser-control development cohort.
- Added negative and positive evaluator controls that prove same-page control, reject unsupported completion claims, and require full official reward before paid trials.
- Added a persistent read-only localhost dashboard service that aggregates readiness records and campaigns, survives the invoking shell, and exposes health through an exact PID plus `/status.json` check.

### Changed

- Capture mutation request payloads while Playwright still owns the live response, replace incomplete duplicate redirect events, and pass the merged trace to the unchanged WebArena-Verified evaluator.
- Retry an oversized full-page accessibility tree as a compact, interactive, depth-bounded observation; if that compact tree loses every actionable ref, fall back to a marked, bounded first window of the richer observed tree and its matching refs.
- Withhold completion for state-changing goals until a matching observed mutation control succeeds, while preserving exact text literals stated in supported benchmark goals.
- Preserve named-forum and sort context for Upvote and Subscribe workflows, require the completion mutation to match the requested verb, ignore nested subscriber-count controls, and open a hottest post through its exact first-article comments link when its title may lead directly to media.
- Allow a single Jev decision up to 30 seconds after campaign traces showed otherwise-correct Save and Post flows terminating at the prior 15-second provider boundary; retries and provider fallbacks remain disabled.
- Separate frozen first attempts, repaired development outcomes, and untouched holdout outcomes in campaign status and dashboard views; show stage, iteration, task cohorts, change impact, elapsed time, spend, and recent audit activity without serving raw traces.
- Allow campaigns to predeclare holdout cases, withhold them until development converges, and enforce a single scored attempt; reserve unseen WebArena-Verified task 603 from a different intent-template family for this lane.
- Prefer the newest real campaign over superseded readiness, promote a genuinely newer preparation record for the next campaign, and freeze elapsed time and limit state at the final audit event after completion.
- Upgraded the BrowserGym image to Python 3.12 and the `0.14.3-wav1` image contract while preserving MiniWoB and original integration regression lanes.
- Keep retrieval tasks outside Jev's browser-control contract and label the inspected public WebArena-Verified cohort as development evidence rather than claiming an untouched holdout.

### Validation

- A fresh focused WebArena-Verified campaign finished in three skill-change iterations at $0.045970848 measured spend: the candidate repaired the development view from 1/4 to 3/4 passes versus a 2/4 baseline, while task 595 exhausted its three retries and the separately reserved task 603 holdout scored 0/1 for both arms. The dashboard retains the failures and reports the terminal state as `complete_with_gaps`; this small scoped run is development evidence, not a general benchmark score.

## agent-browser-jev 1.1.0 - 2026-09-27

### Added

- Added a paired component study that runs baseline and candidate helpers against identical disposable tasks, alternating execution order and retaining exact verifier conditions, source hashes, provider charges, timing, and synthetic step traces. Existing reports can also be compared offline.
- Expanded the component matrix with native-date and similar-record selection tasks, plus seeded control-order, delayed-result, and hostile-page variations. A forbidden decoy action is an explicit verification failure.
- Added opt-in evaluation events for observations, candidate actions, decisions, action readbacks, and completion reasons. Ordinary browser-task output and file behavior are unchanged.
- Added an optional Docker-contained BrowserGym MiniWoB study with seeded external benchmark tasks, independent reward verification, paired baseline/candidate scoring, and a no-key same-page smoke check. The container holds Python, Playwright, MiniWoB and agent-browser; normal skill use has no new host dependency.
- Added opt-in headed BrowserGym viewing through a temporary localhost noVNC page with one-run VNC password and configurable observation pause. Headless remains the default, and the viewer closes with its scoped container.
- The BrowserGym adapter now passes literal text and autocomplete search prefixes from benchmark goals through the skill's supplied-values channel, leaving final option selection to Jev; reward still independently decides success.
- Extended that adapter to pass exact search-engine queries and agreement names stated in new MiniWoB goals, preserving the helper's rule against inventing field values.
- Added a checkpointed MiniWoB campaign over 21 task IDs with private source snapshots, hash-chained trial/change records, configurable time/spend budgets, a skill-change-gated three-retry ceiling, and a temporary read-only localhost dashboard. No additional host package, database or resident service is installed.
- Added a separately labeled BrowserGym-core integration suite with three original, seeded multi-page tasks and independent reward checks, using the same Docker-contained paired study, campaign audit and dashboard. It does not claim scores on public non-MiniWoB benchmarks or require their external service stacks.

### Changed

- Component reports now use schema 2 with named conditions and failure classifications. Paired studies exit nonzero for regressions or incomplete cleanup. The original component lane still installs no BrowserGym or Python.
- Preserve native-select option ancestry when agent-browser repeats an option at the snapshot root, preventing a hidden option from being offered as an unsafe click target.
- Classify BrowserGym reward failures and input handoffs separately from container failures, so paired reports identify the real failure mode.
- Offer grounded clicks for accessibility nodes explicitly marked clickable even when the site exposes them only as generic or list items, using adjacent observed text as the candidate name; this addresses MiniWoB link, tab-panel and tree cases without clicking arbitrary containers.
- Clarify to Jev that an ordinal search result is not the same-numbered pagination link, and that visible clickable tree branches should be explored before repeated page scrolling.
- Allow an explicitly requested text-field value to be copied from a uniquely matching, observed two-cell table row; ambiguous or absent rows still request caller input instead of inventing a value.
- Carry a uniquely requested table value across page navigation within the same requested step when the source row and column were observed; clear it at the next step or on conflicting evidence, and never infer unseen values.
- Keep incomplete Docker trials blocked until container cleanup is confirmed and unknown charges are conservatively reserved from the configured key's cumulative OpenRouter usage; show measured versus reserved spend in the dashboard without erasing the failed audit event.
- Require the audit event for a new candidate fingerprint to name each task authorized for retry, so an unrelated later code change cannot silently unlock a failed case.
- Offer a grounded hover on intermediate items in an explicitly requested nested menu path, and warn Jev that clicking a parent may select the wrong item before the leaf is reached.
- Audit local component-regression reports and their measured model charges alongside BrowserGym pairs, keeping the campaign's spend accounting inclusive of those validations.
- When the caller explicitly asks to scroll to a textarea's bottom, offer an element-scoped scroll only for one uniquely observed long, disabled textbox; use its browser reference and check the unlocked form state afterward.
- When an exact named menu item is absent from an open menu, allow a grounded hover to explore a plausible submenu while withholding clicks on nonmatching items.
- Recover visible labels for a small observed listbox whose options have empty accessibility names by reading text through each option's browser reference; choose by the recovered label, not position.
- Activate the same observed button by keyboard only when agent-browser explicitly refuses its pointer click as covered before dispatch; other uncertain clicks still stop without replay.
- For an explicitly named file-tree target, distinguish observed collapsed branches from leaves and allow a unique, visible child with no browser ref to be clicked by exact text. Do not re-offer that exact target after one successful click, which prevents a folder from being toggled open and closed repeatedly. This avoids guessing from unseen tree contents or repeatedly scrolling past available branches.
- Offer one-step keyboard adjustment for an explicitly requested numeric slider only when its observed handle and adjacent readout establish the current value; re-observe after each step rather than guessing the range or making a large blind drag.
- Resolve icon-named menu items from the exact visual icon class on observed menu-item refs, with a bounded hover for observed submenu parents. Raw page HTML stays inside the browser adapter; nonmatching menu items remain unavailable as clicks, and the submenu is not reopened after a successful exact-icon click.
- Take one bounded post-fill read for prefix/suggestion goals so a debounced autocomplete menu can become observable before requesting missing input.
- Try an exact caller-supplied autocomplete prefix in the sole empty text field before offering a missing-full-value handoff; the prefix still cannot be submitted as the final choice.
- Keep an autocomplete form's visible Submit step pending after choosing a matching suggestion, instead of treating the selected textbox value as proof of submission.
- Ground an explicitly requested ordinal checkbox in the current accessibility order and withhold the other unnamed checkboxes; if the requested checkbox is already checked, do not toggle it off.

## agent-browser-jev 1.0.2 - 2026-09-25

### Added

- Licensed the skill and its bundled helper under MIT, allowing reuse and redistribution with the copyright and license notice retained.

## agent-browser-jev 1.0.1 - 2026-09-25

### Changed

- Tightened the README around the product's actual value: when to delegate a multi-step browser task, when to use agent-browser directly, and what the current release evidence shows. Moved benchmark caveats and comparison framing out of the overview so the README reads like product documentation rather than a methodology disclaimer.

## agent-browser-jev 1.0.0 - 2026-09-25

### Added

- Added a local browser gym that repeats workflow, autocomplete and short-task cases, retains failed outcomes, and reports independently checked results, helper time and Jev charges. The refreshed current-version run passed 52/52 synthetic checks; earlier keyboard-selection failures remain documented.
- Added a 26-case common-component gym derived from WAI-ARIA APG and current Base UI, Radix, MUI and shadcn inventories. It independently checks accordions, menus, overlays, selection controls, navigation, data views, workflows, delayed feedback, upload, hover and safe handoffs; the final 1.0 run passed 26/26 at $0.005191 in provider-reported Jev charges.
- Added a reproducible cross-project component benchmark for the same OpenRouter Decisions endpoint, Jev model and agent-browser runtime. Against pinned `forvela/jev-agent-browser` 0.1.7, this helper passed 26/26 while the comparison arm passed 11/26; the 15 differential cases were repeated twice more, passing 30/30 versus 0/30. This is a synthetic functional comparison, not an ecosystem ranking.
- Added a seeded multi-page travel challenge. An isolated Codex caller receives a generated goal, exact values and starting page, delegates the whole task to Jev without browser takeover, and is scored against server-side selections and the final fake hold. Reports retain seeds, failures, whole-task timing, caller tokens and Jev charges for replay.
- Initial strict challenges independently passed 2/3 selected seeds. The native-date case stalled on repeated waits and exhausted its action budget; two text-date cases completed, including one with conditional checked baggage. After the resulting date and wait fixes, the 1.0 release run passed 3/3 newly generated seeds, including two native-date cases. The failure and earlier caller-recovery attempt remain in the evidence.

### Changed

- Replaced the file-oriented integration surface with a direct agent invocation: one bounded command accepts the goal and exact values, then returns the final observation, compact action trace, timings and Jev usage as a single JSON object on stdout. Expected handoffs are now valid tool results rather than nonzero process exits.
- Resume now uses a compressed, encrypted, authenticated token returned in the result. The token carries the original session, goal, operation allowlist, progress and recent actions without a result file or resident process, expires after 30 minutes and fails closed if changed or opened under another configured key.
- Added repeatable operation and exact-accessible-name allowlist arguments so the calling agent can narrow browser authority without loading executable policy code.
- Rewrote the README and benchmark guide for general users: setup and API-key instructions come first, benchmark clocks and costs are separated, and limitations sit beside the measured results. Removed local browser-build and accounting-pilot language from the public overview.
- Updated the open-source comparison to describe current project strengths without claiming a head-to-head win. Default permissions are unchanged.
- Added grounded contextual hover and exact caller-path file upload actions. Both are independently checked in the component gym; uploads never open a chooser or invent a path.

### Fixed

- Withhold arrow/Enter selection from autocomplete inputs after repeated live runs showed that similar keyboard-only options can commit the wrong record. Accessible options remain clickable, ordinary text/search fields retain Enter submission, and keyboard-only pickers now return control without a false successful confirmation.
- Enter caller-supplied ISO dates through observed native Month, Day and Year controls when browser `fill` on their virtual refs reports success without changing the input. Stop offering waits after five unchanged attempts so a static validation error prompts another action or handoff. Both the previously failing native-date seed and a text-date regression seed passed on final replay without caller browser takeover.
- Take one bounded quiescence observation when a clicked target remains on screen, preventing asynchronous command palettes and similar widgets from turning an intermediate selected state into a repeated stale click. After an uncertain gesture, attempt one fresh readback for the caller without replaying or allowing another gesture.

### Removed

- Removed task JSON files, executable policy modules, caller-selected result/evidence paths and file-based resume. This is an intentional incompatible reset for the unreleased project: the helper is an agent tool, not an interactive or backwards-compatible CLI product.

## agent-browser-jev 0.3.1 - 2026-09-25

### Fixed

- Distinguish custom autocomplete/listbox options from native HTML dropdowns. Keep editable search fields available and click observed suggestions instead of issuing a native select command to an ARIA listbox.
- Support ArrowUp alongside ArrowDown and Enter for keyboard selection, including readonly custom comboboxes. Require caller evidence of a committed selection rather than treating typed filter text as completion. Direct keyboard-only selection to caller control because Jev chose incorrect suggestions in live tests.
- Add real-browser autocomplete acceptance that independently checks selected record IDs, including keyboard-only Enter selection. Retain failed keyboard-inference/Tab experiments; Tab is not offered because the model selected an incorrect record.

## agent-browser-jev 0.3.0 - 2026-09-25

### Added

- Added continuous browser control for native selects, explicit checkbox states, scrolling, keyboard actions and back navigation, alongside observed clicks and exact-value fills.
- Added resumable tasks and missing-input requests: preserve the goal, completed intents and recent actions, then observe fresh controls before continuing in the original session and policy.
- Return the final observed page directly with freshness/truncation flags, Jev charges and separate observation, decision, action and navigation timings. An optional starting URL combines navigation and execution in one invocation.
- Added real-browser acceptance for sustained report creation, input and budget continuation, keyboard searches and scrolling; retain results separately from model-reported completion. Published a fresh native-Codex comparison: 69.6 versus 15.9 seconds median on one 12-action workflow, with 3/3 independently verified outcomes per arm and explicit cost-estimate limits.

### Changed

- Default execution budgets now allow 30 actions, 60 decisions and 120 seconds, with direct CLI overrides. Candidate overflow and repeated actions without an observed effect return control explicitly.

## agent-browser-jev 0.2.1 - 2026-09-25

### Fixed

- Clarified caller handling of handoffs: stopping correctly does not establish the requested outcome, and any later caller recovery must remain distinct from the helper's result.
- Updated the actual-Codex comparison to load the matching skill instructions, retain helper outcomes automatically, separate UI checks from caller-status checks, and preserve GPT usage and Jev charges. Earlier failed trials remain available.
- Added helper and decision elapsed times to evidence, and reviewed published browser integrations to distinguish action latency, whole-task latency, browser overhead and interface-dependent reliability. Published the fresh 36-trial replay, including two caller verification failures, token totals and explicitly estimated API-equivalent cost. Documented the local Chrome 154 stalls and the Chrome 151 build used for the completed replay.

## agent-browser-jev 0.2.0 - 2026-09-25

### Added

- Added one-time setup with a hidden OpenRouter key prompt, private saved configuration, dependency installation and automatic local agent-browser installation when absent. Existing browser forks and environment/secret-provider credentials remain supported.
- Added a plain-language `--intent` command with named exact values, default session/browser settings and automatic evidence storage. Task files and custom policies are now optional; the default offers all observed supported controls and passes visible page content to Jev. The low-level API retains its original authorization contract.
- Added fresh repeated benchmarks on new generic help-center, support-form, preferences and search fixtures. The comparison runs actual Codex sessions using agent-browser directly versus Codex using Jev, including caller orchestration and independent success checks; it does not substitute a GPT API call into the Jev loop.

### Changed

- Rewrote the README around installation, API-key setup, everyday use and concrete measured value. Moved integration detail to the API reference and replaced earlier evidence pages with the fresh benchmark; historical reports remain in Git history.

## agent-browser-jev 0.1.2 - 2026-09-24

### Fixed

- Corrected the global Codex dependency-installation path to the actual `npx skills` destination, `~/.agents/skills/agent-browser-jev`, and documented stale manual-copy migration. Runtime and acceptance-fixture sources are unchanged from 0.1.1. Published a second six-scenario passing report from a fresh GitHub installation.

## agent-browser-jev 0.1.1 - 2026-09-24

### Fixed

- Fixed CLI execution through symlinked files and skill directories; the previous entrypoint could silently exit with success without running.
- Preserved the previous observed screen and explicit caller-supplied values in Jev's request, so progress and fill decisions retain their context.

### Added

- Added an opt-in real-browser/real-Jev suite using general-purpose local fixtures, independent event/readback assertions, source hashes, model charges, elapsed times and scoped cleanup. Published all development attempts as well as the passing six-scenario run.
- Added regression coverage for symlink entrypoints and retained prior observation context, bringing the offline suite to 24 tests.

### Changed

- Made the README and skill instructions application-neutral. Replaced private historical prototype timing claims with reproducible measurements of the current packaged CLI, explicit claim-to-test mappings and a documented proof boundary.

## agent-browser-jev 0.1.0 - 2026-09-24

### Added

- Introduced a portable Jev-assisted browser action loop, CLI, pinned dependencies and 22 tests. The helper reuses an existing agent-browser session, accepts caller-owned permissions/privacy and secret loading, and returns model-assessed progress with observed evidence.
- Documented installation with `npx skills`, API/CLI integration, original design rationale, historical prototype comparisons and the separate live read-only acceptance of the generic helper.
- Kept business logic, site-specific permissions, credentials and private browser evidence outside the shared package. Initial live acceptance is supervised read-only Xero use; arbitrary-site reliability and consequential writes are not established.

## apple-container-skill 1.3.0 - 2026-10-15

### Added

- Added Apple Container 1.5.0 routing for the kubeconfig sanitization fix (GHSA-44v5-vx46-ghv6), the new `container k8s create --cni` option, and the 1.5.0 fixes for egress loss after localhost DNS changes, build-context files dropped under a symlinked ancestor, and commands not running when the image entrypoint is empty. The diagnostic script now probes the k8s start removal and `--cni` surface.

### Changed

- Raised the security baseline to Apple Container 1.5.0 for untrusted OCI inputs and experimental Kubernetes, and re-verified the `run --stop-signal` absence and `container system status` shape against the installed 1.5.0 help.
- Updated experimental Kubernetes guidance for 1.5.0: there is no `container k8s start`, a stopped cluster is restarted by deleting and recreating it, and delete removes the cluster's kubeconfig entry. Updated unknown-command guidance for the clearer 1.5.0 error instead of the older plugin fall-through.

### Validation

- Installed the signed Apple Container 1.5.0 package on macOS 27.0.1 arm64 and confirmed CLI and service at 1.5.0. Live checks passed for the Alpine smoke test with DNS, an `ENTRYPOINT []` build-and-run, port publishing verified inside the container before the host mapping, a stock `alpine:latest` Container Machine, and a k8s create/list/load-image/delete cycle with a Ready node. All containers, the test machine and cluster, pulled and built test images, and builder state created for validation were removed; only the installed 1.5.0 runtime remains.

## apple-container-skill 1.2.0 - 2026-09-20

### Added

- Added experimental single-node `container k8s` workflows, scoped `container clean` guidance, build-time SSH forwarding, additive masked/read-only path controls, and diagnostics for the current command surface.
- Added security routing for Apple Container 1.3.1 and 1.4.1 fixes affecting crafted identifiers, image layers and layouts, registry authentication, and host-file access.

### Changed

- Raised the supported operating-system guidance to macOS 26+, made Apple Container 1.4.1 the September 2026 baseline for untrusted OCI inputs, and required comparison of the client, service, and current signed release.
- Updated Container Machine selection for 1.3+ so agents first verify `/sbin/init` and can use current standard images directly, while retaining derived OpenRC/systemd recipes for older or service-oriented workloads.
- Updated registry guidance for the removal of `--scheme auto`, documented default HTTPS, and made installed command help authoritative when generated references lag the parser.

### Fixed

- Corrected cleanup, Kubernetes lifecycle, and nested-command help examples against the signed and notarized 1.4.1 release payload without replacing the host runtime.

## devcontainer-helper 1.1.0 - 2026-09-20

### Added

- Added Dev Container CLI 0.89.0 OCI authentication hardening guidance for bearer realms, registry credential forwarding, token redirects, and exact reviewed cross-origin authentication-host mappings.
- Added hardened configuration/build validation and reporting requirements for externally hosted OCI Features, Templates, and registry metadata.

### Changed

- Added explicit WSL Containers Public Preview version floors of WSL 2.9.3+ and Dev Container CLI 0.88.0+, with target-specific validation instead of implied Docker or Compose parity.
- Documented the Dev Container CLI version boundaries for stable lockfiles, WSL Containers support, and OCI authentication hardening.

## apple-container-skill 1.1.0 - 2026-08-04

### Added

- Added release-aware symptom routing for Apple Container 1.1 and 1.2 fixes, including relative copy paths, non-root Unix sockets, environment inheritance, build contexts, published-port stalls, and machine timeouts.
- Added decision guidance and live-tested workflows for host-created versus container-created Unix sockets, explicit environment passthrough, justified kernel arguments, service-first port diagnosis, and shutdown signals.
- Added diagnostic probes for the shipped `run` command surface and blind forward evaluations for machine automation and socket troubleshooting outcomes.

### Changed

- Replaced the incomplete Alpine machine recipe with a validated `openrc-init` image and documented the PTY-backed first-run initialization boundary for later headless automation.
- Reframed new 1.2 capabilities around when and why to use them, verification steps, security implications, and upgrade-before-workaround decisions instead of merely enumerating flags.
- Updated runtime evidence from the signed Apple Container 1.2.0 payload on macOS 26.5 arm64.

### Fixed

- Corrected shutdown guidance after confirming the shipped 1.2.0 CLI does not expose the release-note-only `container run --stop-signal`; agents now use image `STOPSIGNAL` or `container stop -s`.

## devcontainer-helper 1.0.0 - 2026-07-14

First formal versioned release. Earlier development was unversioned and remains in Git history.

### Added

- An inspection-first workflow that makes agents discover repository constraints before choosing an environment architecture.
- Decision guidance for selecting a base image, Dockerfile, or Compose topology, with databases, caches, brokers, and other supporting services defaulting to sidecars.
- Task-time verification of Ubuntu LTS images and Features against official sources, including architecture support and third-party Feature vetting.
- Security guidance for non-root operation, trusted Features, least privilege, secret handling, Docker socket risk, and justified use of Docker-in-Docker.
- Reproducibility guidance for `devcontainer-lock.json`, frozen-lockfile CI validation, Dependabot's `devcontainers` ecosystem, prebuilt images, and native amd64/arm64 CI.
- Codespaces guidance for prebuild-aware lifecycle placement, `hostRequirements`, recommended-secret metadata, port visibility, mount limitations, and `customizations.codespaces`.
- Compatibility guidance for Docker, Podman, Codespaces, and preview WSL Containers.
- Progressive references for architectural decisions, current configuration patterns, validation, troubleshooting, and scoped cleanup.
- A minimal parameterized starter template whose verified image and context-dependent values must replace explicit sentinels before delivery.

### Changed

- Reframed the skill from a configuration generator into an architecture, security, portability, maintenance, and validation guide.
- Preserved an existing project's distro by default and prohibited silent OS-major upgrades.
- Required explicit Ubuntu release tags; floating `:ubuntu` and `:latest` tags are no longer acceptable.
- Made lifecycle recommendations deterministic and Codespaces-prebuild aware, including the parallel execution behavior of object-form lifecycle commands.
- Routed Playwright environments to the official Playwright image or project-version-matched installation instead of an invented official Feature.
- Preferred the official Node Feature's pnpm option when appropriate.

### Removed

- The stale monolithic cheatsheet and legacy top-level Dockerfile/context examples.
- Hard-coded Feature recommendations that could become stale, including the nonexistent official Playwright Feature.
- Floating Ubuntu defaults and unjustified all-in-one, privileged, or Docker-in-Docker architectures.

## apple-container-skill 1.0.0 - 2026-07-14

### Added

- Established the current skill as its first formal versioned baseline. Earlier unversioned development remains in Git history.

## github-scrum-flow 1.0.0 - 2026-07-14

### Added

- Established the current skill as its first formal versioned baseline. Earlier unversioned development remains in Git history.

## macwhisper 1.0.0 - 2026-07-14

### Added

- Established the current skill as its first formal versioned baseline. Earlier unversioned development remains in Git history.

## ux-designer 1.0.0 - 2026-07-14

### Added

- Established the current skill as its first formal versioned baseline. Earlier unversioned development remains in Git history.
