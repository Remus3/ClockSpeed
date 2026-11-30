# Backlog - aspirational and conditional-trigger items

**Section status: LIVE.** A dated heading in this file records provenance - when a
direction was filed or measured - and never that the section itself is historical.
Nothing here has happened yet; that is what the file is for.

One line each. No acceptance criteria, no schedule, no narrative. Nothing here is being
worked on right now - work in progress lives in `ROADMAP.md`.

An item moves out of this file in one of two directions: to `ROADMAP.md` with an ID and an
acceptance criterion once its trigger has fired and it is genuinely next, or to
`docs/GATED.md` once it is actually attempted and found blocked on a specific external
condition.

**A conditional item is not started early because it looks cheap.** The trigger is the
whole point of writing it down here instead of doing it.

---

## Save reader - CS-831 residuals too small to file

All measured 2026-08-23 by the CS-831 review rounds, none blocking its close. **Trigger for
the first: a consumer actually needs to follow a component to its parent.**

- A component's `parent` is a cross-reference that resolves for every component in the
  library and nothing follows it - the join already exists, only a consumer is missing;
  the strongest sibling CS-831 found - conditional on a consumer needing it.
- `ReferenceResolution.targets` is keyed by PROPERTY NAME, so two reference tags sharing a
  name would collapse and one target would silently become unreachable - measured zero
  occurrences across the whole library, so a latent shape hazard rather than a live defect,
  and `PropertyResult.references` argues against exactly this collapse - conditional on a
  record appearing that bears two references under one name.
- `_ReferenceSweep` is the one new frozen dataclass without `repr=False`, safe today only
  because every field is an int or a tuple of exception type names - conditional on any
  string-bearing field being added to it.
- The CS-831 module's ledger-recording test cannot fail unless another test in the same
  module also fails, so it grades nothing of its own - conditional on someone touching that
  module.
- CS-831's ambiguity margin - how many resolutions land on a name borne by more than one
  record - is asserted but never recorded anywhere a reader sees it without running pytest.
- `read_properties` returns early on a zero-length payload, a third abandon condition the
  CS-831 second join does not mirror; measured zero such payloads, and both passes
  contribute zero from it either way.
- `clockspeed/save/objects.py` is now the largest module in the package by a wide margin
  and is a splitting candidate - conditional on a change that would grow it again.

## CI and toolchain

- Nothing reddens if the `/moon_sync_inbox/` line is removed from `.gitignore`: the
  cross-project channel would go back to untracked and visible, and only the
  pre-commit gate's PII arm would stand between a sibling's note and a commit - which
  is the arm that already fired once, so the missing guard costs visibility rather
  than protection - conditional on a second unguarded ignore entry appearing, at which
  point the arm is worth writing once for the class instead of for the line.
- GitHub's notice, read in session 137 and filed 2026-10-11: `ubuntu-latest` moves to Ubuntu 26
  from 2026-10-19, and every tier1 job and the ubuntu leg of each tier2 matrix run on
  `ubuntu-latest`, so the image changes under an unchanged workflow - TRIGGER: the first tier1
  or tier2 run on Ubuntu 26 fails, or 2026-10-19 passes: re-read tier1 and tier2.
- CS-1386 - move the ubuntu test jobs off the CS-1385 `ubuntu-24.04` pin to Ubuntu 26.04:
  every 26.04 run from 2026-11-12 failed only
  `tests/test_probe_refusal_output.py::test_a_slow_starting_stubborn_sleep_still_ends_by_the_kill`
  (exit 124, 137 expected) yet it passed 6 of 6 under WSL Ubuntu 26.04.1, so first log
  `timeout --version` and `env --version` in the fill shard and adapt the test or its shim to
  what that shows; the moved tier2 legs go in `PENDING_FIRST_RECORD`, never renamed back in
  `tools/tier2_durations.json` - TRIGGER: GitHub announces the 24.04 image retirement, or a
  fill-shard log shows the 26.04 coreutils.
- CS-1387 - `tests/conftest.py::redact_personal_data` raises TypeError under pytest 9.2: the
  terminal reporter hands the redaction hooks a NodeId object, not a str. The global
  interpreter carries pytest 9.2.0 while `pyproject.toml` pins `<9.1` (`.venv` satisfies it),
  so a hook falling back to the global `python` crashes
  `tests/test_cs1172_branch_canaries.py::test_forced_red_output_renders_no_canary` (child exit
  3) and blocks the push - TRIGGER: the pyproject pin admits pytest 9.2, or a hook run without
  `CLOCKSPEED_PYTHON` reaches the global interpreter again.
- CS-1405 - under the machine python the pre-push suite fails
  `tests/test_precommit_gate.py::test_the_format_finding_names_the_repo_relative_label_and_leaks_no_path`:
  the gate finds ruff on PATH first, and the machine interpreter's ruff (0.17.3) is outside
  `pyproject.toml`'s declared range while the `.venv`'s (0.15.22) is inside. Ruled at the session
  159 /done: no machine-tooling change, no frozen-file edit, no skip; pushes put `.venv/Scripts`
  first on PATH and set `CLOCKSPEED_PYTHON` for that one command - TRIGGER: the pyproject range
  admits the machine ruff, or a push run without the `.venv` first on PATH reaches it again.

## Mod content support

Architecture is first-class from phase 0 - namespaced identifiers, unknown classes
tolerated, unmodeled content flagged, feature-flag registry present. The content work
below is deliberately deferred. **Trigger for all three: phase 6 completes.**

- Mod-specific recipe modelling, so modded chains solve rather than merely flag as
  unmodeled - conditional on phase 6 completing.
- Mod-aware advice rules, so advice can reason about modded buildings and logistics -
  conditional on phase 6 completing.
- Per-mod compatibility work, switched individually through the feature-flag registry -
  conditional on phase 6 completing.

## Surfaces

- In-game overlay: transparent, click-through, always-on-top, bound to the game window, as
  a flagged mode of the companion shell - default off, degrading to the companion window
  if window binding fails for any reason, and never blocking input it did not intend to
  receive.

- **RESOLVED 2026-08-29 - the band moved to 8920-8939, and the diagnosis in this row was
  wrong.** It read: port 8901 "has been held since 2026-08-16 by an unrelated process", with
  `scripts/verify_env.py` soft-failing every run. The holder was not unrelated and 8901 was
  never this project's to hold: the whole 8900-8919 range is LegionWallpaper's reserved
  block, negotiated and confirmed in writing on 2026-08-01, and 8901 is its monitor while
  8900 is its rundash. This project allocated 8900-8911 by PROBING for a free listener,
  recorded as "8900-8911 all free and unbound on this machine" - and LW's monitor is an
  operator-launched GUI that is unbound most of the time, so the probe reported a reserved
  block as free. Nothing here had bound a port yet, so the move cost nothing. **The durable
  rule: verify a band against the owning project's registry in SOURCE, never against a live
  scan.** Machine-wide blocks AS RECORDED ON 2026-08-29: RM 8770-8789, LL 8810-8819,
  DS 8860-8879, RC 8888-8895 plus 2999, LW 8900-8919, CS 8920-8939. That list has since
  grown and this copy is NOT maintained - `config/ports.json` owns the record and is the
  only place to read it current. Dated here rather than updated, because a second list
  kept in step by hand is the drift the topology rule exists to prevent.

## Doc topology

**BOTH ITEMS HERE WERE RULED ON BY THE OPERATOR 2026-08-23 AND ARE ANSWERED. Nothing below
is a live trigger; this is the record of a decision already made, kept so the two defects
are not re-filed.** The ruling created `docs/item_notes.md`, which now OWNS live per-item
detail, and `docs/upstream_watch.md`, which owns the CS-486 upstream watch list. Both are
named in the `CLAUDE.md` section 4 and `CONVENTIONS.md` section 2 topology tables and both
carry a doc budget.

**Relocated 2026-08-25, and the record below is left as it was written.** `docs/item_notes.md`
outgrew its budget and was SPLIT: it is now an INDEX over `docs/item_notes/`, one leaf per
phase, and the bodies moved into the leaves byte-for-byte. Where the record below says a body
lives in `docs/item_notes.md`, it lives in the leaf that file's leaf membership rule names. The
ruling itself is undisturbed - what it created still owns what it was given.

- **RULED: `ROADMAP.md` structurally at its ceiling.** The answer is not a bigger number -
  CS-495 settled that and the ruling did not disturb it - and not a manual relocate pass per
  session either. The NOTE BODIES MOVE OUT. `ROADMAP.md` keeps the item LINE alone, plus a
  short pointer where a NOTE was, and every NOTE body lives in `docs/item_notes.md` keyed by
  item ID. The topology tables were amended so a NOTE body is now something `ROADMAP.md`
  never contains, which is what makes this durable rather than another pass.
- **RULED: `docs/history_notes.md` was doing two contradictory jobs.** Its header says the
  file holds nothing current and that was the TRUE half; the live instruction blocks were the
  false half, so they moved rather than the header. Every block whose item is OPEN moved to
  `docs/item_notes.md`. A block whose item is CLOSED stayed, because a closed item's detail
  IS history - that is the rule that keeps the header true from here on, and it is recorded
  in both topology tables.

## Ingestion lanes

- OCR and CV ingestion lane for live and transient state the save file cannot provide -
  built as a real lane if built at all: capture stage, region registry, cheap
  deterministic recognizer first with escalation only on a miss, and a confidence score on
  every extracted field.
- Dedicated server API lane as an alternative world-state source - conditional on the
  operator actually running a dedicated server; the API docs ship with the game and are
  free to read in the meantime.

## Engine

- External linear or integer programming optimizer behind the existing `OptimizerBackend`
  interface - conditional on passing the `CONVENTIONS.md` section 14 license gate, and on
  slotting in without changing a single caller.
- A sink-points-per-raw objective for the optimizer (D67) - TRIGGER: a player target that names sink points.
- A footprint-proxy objective for the optimizer (D67) - TRIGGER: building extents published on the registry route.
- Achieved sink-point throughput (D67) - TRIGGER: a player asks for sink throughput, or the audit body gains sink
  consumption.

## Dashboard as a telemetry HUD - an operator design direction, filed 2026-09-05

**Trigger: the producing endpoint exists.** The two components the direction names cannot be
built before then, and scaffolding against an assumed API surface is ruled out in
`CLAUDE.md` section 5.

- A milestone objective tracker - text progress bar, estimated time to completion, tier-3
  shortfall derivation - conditional on `/api/plan` existing AND on unlock state being
  readable, which `/api/world` currently reports empty because the grammar is unmeasured.
- A live throughput comparison node - stark demand-versus-supply delta, health-shifting
  borders, click to expand the upstream stall trace - conditional on `/api/advice` existing,
  or on some route publishing a recipe set the page can name.
- A shared card style layer - custom properties, monospace alignment, thin geometric
  borders, semantic status colours for optimal, throttled and starved - NOT conditional on
  either, because it does not depend on any payload shape and the overlay problem below is
  worth solving before there is content to lose to it.
- Overlay text isolation, measured 2026-09-05 and the reason the style layer is worth doing
  early: the operator's proposed industrial-orange accent scores 5.88 to 8.51 against every
  candidate dark slate and passes body-text contrast on all of them, but scores 2.22 over a
  white game pixel, which fails even the large-text threshold. A shadow raises perceived
  legibility without changing the measured ratio, so overlay text needs a real backing
  surface rather than a shadow alone.

**The style layer landed, measured 2026-09-05.** `clockspeed/surface/web/app.css` now
declares `--accent-hud`, the three `--status-*` colours with their fills, `--hud-rule` and
`--overlay-ground`, in both schemes, plus `.hud`, `.hud-card`, `.hud-status`, `.hud-figure`,
`.hud-accent` and `.hud-overlay`. NO COMPONENT CONSUMES THEM YET and that is deliberate -
the two named components still wait on their producers. Three things were measured while
building it that whoever writes those components will otherwise re-discover the hard way:

- **The accent fails on the LIGHT SCHEME, not only over a game pixel.** The direction above
  frames #FA9549's 2.22 as an overlay problem. Measured against this page's own light
  grounds it scores 2.22 on `--surface`, 2.07 on `--bg` and 1.96 on `--surface-alt` - it
  fails even the 3:1 large-text threshold on all three, on the page as it ships today. A
  light theme is a white game pixel that is always on screen. The light half holds hue at
  25.8deg and saturation at 0.947 and moves lightness only, to #9f4704.
- **A status colour must be measured on its own tinted fill as well as on the page.** The
  first candidate cleared all three page grounds at 4.56 and then scored 4.18 on the fill it
  was drawn for. The floor across all four is what selects a value, not the page grounds.
- **Overlay contrast is NOT MONOTONIC in scrim opacity.** Accent over `--overlay-ground` over
  a white pixel falls from 2.22 at no scrim to 1.02 near alpha 0.35, where the composited
  ground crosses the accent's own luminance, then climbs back to 8.38 at full opacity. A
  light scrim chosen to keep the game visible lands at the WORST legibility available,
  strictly worse than no scrim. Body text clears 4.5:1 at alpha 0.65, the accent at 0.80.

**The surface law now has an owner file, filed 2026-09-05.** `docs/hud_doctrine.md`
holds what the companion and the overlay are each FOR, which channel may carry what, and
the three shipped arms an overlay will collide with. It was adapted from a doctrine the
operator supplied from another project and records what does NOT transfer as carefully as
what does.

**Three-tier disclosure cannot use `details` or `summary`, measured 2026-09-05.**
`tests/surface/test_web_assets.py::test_the_page_offers_exactly_one_kind_of_clickable_target`
bans `a`, `input`, `select`, `textarea`, `details` and `summary` outright: the only clickable
target the page admits is a `button`, which is what makes the 24px hit-target arm a claim
about the whole page rather than about one selector. So the direction's "click to expand the
upstream stall trace" is a button toggling `hidden`, never a disclosure element.

## Lane - the suite grader does not check how much of the tree was collected

Filed 2026-09-06 out of CS-918's proving work. **Trigger: a run that collects a SUBSET of
the tree and still exits 0.**

- `ops/loop/queue_loop.py::summarize_pytest` grades a run on its summary line AND its exit
  code, which is what catches a truncated run (no summary) and a crashed one (exit 3, and
  `INTERNALERROR> MemoryError` was measured this session). Neither half looks at HOW MANY
  tests ran, so `3402 passed in 826.38s` with exit 0 would grade green even though the tree
  collects far more - the same "nothing failed, so it must be fine" shape one level over.
  The fix must DERIVE the expected count rather than record one: a `--collect-only -q` pass
  before the run, compared against the total the run reports. A number written into a file
  would be a restated measurement and would drift on the next test added.

- THREE LIVE DOC LINE POINTERS ARE STALE AND NO GUARD COVERS THEM, measured 2026-09-09
  during the CS-960 re-check and stale at that item's BASE commit, so nothing this project
  did broke them. `docs/item_notes/phase4.md` cites two declarations in
  `clockspeed/save/objects.py` and `docs/LEDGER.md` cites a third; all three now land
  elsewhere, one of them on a bare comment marker. None is in `UNVERIFIED_LINE_POINTERS`
  or in a disposition, so the citation guard checks only that the line is in RANGE and is
  silent on where it points. Repairing them is NOT the repointing CS-960 did: those five
  moved to byte-identical content and the unchanged digest proved it, whereas these need
  somebody to read each sentence and adjudicate which declaration it MEANT. Deriving the
  target from today's tree instead would bake in whatever the pointer happens to hit and
  ship green on the very defect it was filed for - the objection already recorded against
  a content-anchored resolver.

- THE PUBLISHED PROPERTY MODEL RETAINS ABOUT 7.4x THE BODY IT WAS DECODED FROM, measured
  2026-09-10 under CS-961 S4 and recorded in `docs/LEDGER.md` as that date's MEASUREMENT
  RECORD. One world load holds about 133 MB against an 18 MB decompressed body, agreeing
  to 16 bytes across three `tracemalloc` drops. The dominant site is `ContainerEntry` at
  about 1.08M live instances and about 103 MB - 78 percent of the retained total. The
  decode itself is about 90 percent of a 2.0 s load, roughly nine to ten times the walk.
  **THE AXIS IS THE CONTAINER FAN-OUT AND NOT THE EAGER CHOICE**, which is the whole
  reason this is filed rather than acted on: eager versus lazy was settled by CS-961's
  acceptance, because lazy means retaining the payload buffer, and a session reading only
  the headline number would reopen exactly the wrong decision. A shared or interned
  representation for container entries is the shape to look at first.
  CONDITIONAL TRIGGER: nothing holds a `WorldModel` today, so nothing pays this cost yet.
  Revisit when a consumer above the save layer holds one for the life of a session - the
  companion, the dashboard, or an audit pass over a real world - or when a real load is
  measured against a machine with less headroom than the development box. Until then this
  is a measured fact and not a defect, and it must not be optimised on speculation.

## Lane - driver log retention, filed 2026-09-25

- CS-1192 - the per-night driver logs `ops/loop/queue_loop.py::night_log` writes since
  CS-1018 are retained without bound, roughly 4 KB a night; add pruning by age or by count
  - conditional on the log directory growing past 1 MB.

## External agent tooling - ideas kept from the CS-1099 and CS-1100 declines, filed 2026-09-16

The declines themselves are recorded in `docs/LEDGER.md`. Nothing here is started early.

- Revisit `context-mode`, declined with nothing installed - TRIGGER: upstream ships a
  project-scoped, network-free mode, with no writes to user-level Claude configuration, no npm
  registry call on start and no platform-bridge egress; the section 14 gate and the install checks
  are then re-run at a new pinned SHA, never inherited from the decline record.
- An own-words voice-rules skill - the idea observed in the declined pack's plainspoken and
  writing-for-humans skills, ZERO bytes copied, bounded by `CLAUDE.md` section 2.3 and
  non-negotiable 4 - TRIGGER: a `CLAUDE.md` section 4 owner row for it lands first.
- A Windows media-ingest skill - the idea observed in the declined pack's ingest skill, which is
  macOS-only, ZERO bytes copied - TRIGGER: a work item needs audio or video turned into a text
  note on this machine, and a `CLAUDE.md` section 4 owner row for it lands first.
- Re-measure tier-1 and tier-2 on the Ubuntu 26 runner image - GitHub's notice on run
  36269312405 says `ubuntu-latest` migrates from 2026-10-19; every ubuntu-only arm and the
  420/480 shard budgets were measured on the old image - TRIGGER: the first tier-1 run whose
  runner reports the new image, or a red on an ubuntu job after 2026-10-19.

## Session 122 residuals - filed 2026-10-03 under product before process

None blocks a product item or reddens a suite.

- `tools/main_provenance.py::read_note` opens a note that was never placed with a plain
  blocking open, so a FIFO outside the inbox would hang it on POSIX - predates CS-1232,
  whose pin now refuses a non-regular file inside the inbox - TRIGGER: any POSIX consumer
  that runs the tool over an untrusted path.
- The CS-815 probe's nonce draw fails closed, but a failed `od` draw is reported as "no
  usable python interpreter found" - diagnosis only, never fail-open - TRIGGER: a hook
  refusal on a host where python is present.
- CS-400 S2 join: the identity keying of record positions is unpinned by a test (a
  value-equality mutant survives, equivalent while payload offsets are distinct);
  `ReferenceTarget` has no state-against-indices check; the top-level placement of a
  building's inventory references rests on the CS-830 measurement of 2026-08-23 - TRIGGER:
  two records equal field for field, or a building whose inventory reference is nested.
- Decode the InventoryItem state block, counted undecoded by CS-400 - TRIGGER: an advice
  rule that needs item state.
- CS-400 S2b attribution: a carrier whose parent is a component lands in unattributed
  with no counter of its own; where the reference rule names an actor while the parent
  is ambiguous, the carrier is attributed although it may be a conflict; a future
  buildable without a `Build_` prefix silently counts as non-building - TRIGGER: a save
  showing any of the three.

## Inspiration ingest - process and evaluation items, filed 2026-10-04 under product before process

Ideas only, from an untracked external survey; nothing lifted. The product directives went to
`ROADMAP.md` as CS-1235 through CS-1262.

- A local-only advice regression over the gitignored development-world corpus, diffing card
  sets by card identity, outputs inside the gitignored data tree, world names and account ids
  redacted - TRIGGER: the advisor emits its first card (CS-500).
- A rule census derived from the rule registry: every rule id has a tier-3 renderer, a firing
  fixture, a mute key and a card identity - TRIGGER: the first advisor rule lands (CS-500).
- Confirm and fill test doubles for install and save discovery (fake install tree, obviously
  synthetic numeric account directory, config override) - TRIGGER: the next change to
  `clockspeed/data/locate.py` or save discovery.
- Release tags carry our version and the pinned game build read from the pin, and release
  notes ship inside the artifact - TRIGGER: a release is actually being cut.
- EVALUATE a headless top-down map of buildings, nodes and claims rendered server-side - spike
  on the synthetic map fixture under a second with approved dependencies only, go or no-go in
  an ADR - TRIGGER: node-siting advice is being built (CS-1243).
- EVALUATE a save-to-save diff attributing each audit-metric change to the built objects that
  changed - TRIGGER: CS-1235's flow audit has landed and a consumer asks what changed.
- EVALUATE measured-versus-nominal throughput: probe which per-machine state fields the save
  exposes, record the result, no write to the save - TRIGGER: CS-1235's nominal flow audit
  has landed.
- EVALUATE exact value iteration over discrete unlock states for routing, against the greedy
  router on synthetic targets; adopt only if it wins on a stated metric and stays
  deterministic - TRIGGER: a milestone router exists (CS-1043).
- EVALUATE player-tunable ranking weights per world, stored as exact rationals in the ledger,
  shown in tier 3 - TRIGGER: CS-1244 lands.
- EVALUATE an asynchronous far-target solve with a progress field - TRIGGER: the slowest
  synthetic far-target solve, measured first, exceeds an agreed latency budget.
- EVALUATE per-card before-and-after history in the per-world ledger, never merged with the
  global mutes - TRIGGER: CS-500's ledger lands.
- EVALUATE local config schema validation failing loud on unknown keys, never echoing a value
  - TRIGGER: a product item hits a config bug.
- EVALUATE a pre-release channel that never replaces stable, plus upgrade notes for store
  migrations - TRIGGER: v1 ships.
- Small lessons, each to be applied when its module is next touched - TRIGGER: that module
  changes: card triggers compute from save state at fixture-tested boundaries, never from a
  timer; inventory math reads per-instance capacity; every save field read has a fixture
  proving it is not a neighbour; never assume index zero exists in a save array; advice says
  when it falls back to a default; save-version dispatch flags and skips an unknown future
  version; the save reader records whether a read completed, was truncated or was refused,
  without echoing header bytes; ledger writes are idempotent per card identity and save
  timestamp; writable state lives only in the gitignored data tree; profile registry load and
  ledger writes once and record the number in a generated census; exclude any input not
  reproducible from save, docs and local config; power planning shows supply and demand
  trajectories, never one side; a retired route or surface is announced in
  `docs/OPERATIONS.md`; an API route census test; README states measured save sizes and
  target distances from the census.
- Ingest residuals, adversary findings below blocking - TRIGGER: the owning module is next
  touched: CS-1235 - a lone-machine shortfall names the item but not the recipe (the flow
  audit could name candidate producers from the recipe mapping), and repeated item keys or
  an item on both sides of one recipe are unexercised; CS-1237 - pin by test that caller
  errors (ValueError, ObjectiveUndefinedError, PowerNotComparableError,
  SearchSpaceTooLargeError) pass the ladder unrelaxed, and that a multi-recipe admit records
  every admitted recipe in registry order; CS-1239 - grade the plan-power goldens through the
  optimizer's own total, refuse an unknown clock-case kind, and add tie cases beyond three
  places and just below a tie.
- Decode building connection state (belt and pipe links between buildings) - out of scope of
  CS-400 by its grammar ruling - TRIGGER: an audit or advice rule that needs throughput between
  buildings rather than what each one holds.

## Stale docstrings - filed 2026-10-04 by the CS-500 integration

- `clockspeed/save/header.py` masked_token docstring says the ledger holds the real token -
  stale since CS-500 S3 keys by sha256 digest - TRIGGER: that module is next touched.
- `clockspeed/save/world.py::WorldModel` docstring says unlocks are empty on every path -
  stale since CS-1039 - TRIGGER: that module is next touched.

## Session 124 residuals - filed 2026-10-04 under product before process

- The CS-400 phase 4 gate shards: per-shard CI time unmeasured, round-robin deal uneven about
  1.8x - TRIGGER: a shard nears `_CHILD_TIMEOUT_SECONDS` in a tier2 log.
- The advisor ledger lock is exercised across threads only, never across processes - TRIGGER: a
  second process writes the ledger (CS-500 S6 wiring or the surface).

## Session 125 residuals - filed 2026-10-04 under product before process

- `scripts/verify_env.py` output, from the CS-1186 README walk: a nonexistent override reads
  `not resolved (tried env, ...)`, which suggests a fallback README says never happens; and
  the account-dir redaction over-matches a numeric non-account path segment as
  `<account-dir>` - TRIGGER: `scripts/verify_env.py` is next touched, or a README re-walk.
- `clockspeed/surface/api/map.py` imports `clockspeed.audit` (since CS-977), the one surface
  module that does; its composition could move behind the advisor/audit seam. And the
  importer detector in `tests/surface/test_advice_source.py` misses a relative import
  (`from ..audit import x`) - TRIGGER: `api/map.py` is next touched, or a surface module
  gains a relative import.

## Session 126 residuals - filed 2026-10-04 under product before process

- A generator class a future build adds to the registry but not to
  `clockspeed/audit/placement.py::BUILT_CLASS_ALLOWLIST` is dropped silently from the
  production capacity - TRIGGER: a game build bump, or a new generator group in the docs file.
- CS-1269's same-origin refusal was probed without TLS and without a real browser, and the
  dashboard JS sending the proof header was not checked - TRIGGER: the dashboard gains a
  control that records a card state.

## Session 127 residuals - filed 2026-10-05 under product before process

- `tests/advisor/rules/test_power.py` names its CS-1271 arms "reject" for steps that now record
  the verdict-indeterminate kind; node ids are never rewritten, so the fix is a docstring note,
  not a rename - TRIGGER: that module is next touched.
- An omitted clock is priced at the class default and counted complete inside
  `clockspeed/advisor/rules/power.py::_evaluate_headroom`'s draw read - pre-existing, under the
  CS-1263 ruling - TRIGGER: a measured save where an untagged machine runs off-default.
- `clockspeed/advisor/advise.py::advise_and_record` still has no product caller; GET /api/advice
  runs the read-only advise() - TRIGGER: an item or ruling that names its write path.

## Session 128 residuals - filed 2026-10-07 under product before process

- MAIN 2026-10-05 0300 supply-chain ORDER, measured NOT DONE in session 128: no
  `dependabot.yml`, 0 of 19 workflow `uses:` lines SHA-pinned, unhashed `pip install` lines and
  no CI requirements file, no `codeql.yml`, no fuzzing ruled-out record, `SECURITY.md` without
  the advisories-page link, and no Scorecard before/after ever run (token permissions already
  met) - held here by `CLAUDE.md` section 7 "Product before process", which no MAIN note
  reverses - `dependabot.yml` was decided NOT ADDED (the Dependabot decision record in
  `docs/LEDGER.md`): alerts stay on and each session's first act counts them; reversed by this
  line's TRIGGER. - TRIGGER: one of them blocks a product item or turns a suite red, or the
  operator's own words.

## Session 129 residuals - filed 2026-10-08 under product before process

- The CS-1272 project Stop hook runs `ops/fleet_kit/fleet_done.py`, which
  `tests/test_hook_env_echo.py` never scans - its hook population roots at `tools/` only - and
  the cwd-independence arms of `tests/test_pretooluse_gate.py` cover PreToolUse and PostToolUse,
  not the Stop command - the residual the 2026-10-08 FLEET-KIT v9 grant in `docs/LEDGER.md`
  owes here. The CS-1282 PreToolUse SUBAGENT-FIRST hook, `ops/fleet_kit/fleet_subagent_first.py`,
  sits outside the same env-echo population; it renders only its closed mode word, never an
  env value - TRIGGER: the Stop or SUBAGENT-FIRST command or either kit file changes, or either
  guard goes red.
- `tests/ops/test_headless_spawn_paths.py` `direct_starts()` misses
  `npx @anthropic-ai/claude-code`, `cmd /c claude`, `Start-Process -FilePath claude`, nohup and
  timeout prefixes, `start /b` and aliases, and never scans `.ts`, `.yml`, `.vbs` or
  `package.json` - no such start exists today - TRIGGER: a start path in one of those shapes
  or file types lands, or that scan is next touched.
- `tests/ops/test_shared_slots.py`'s formatter-exclusion check matches a kit entry to the kit
  MANIFEST by file NAME only, never by full path or hash - TRIGGER: two kit files share a
  basename, or a tree-owned module takes a vendored file's name.
- `ops/loop/inbox_responder.py` logs a `retired_skip` line on every pass while a retired
  sibling's note stays unread - TRIGGER: that log grows enough to matter, or the note's owner
  is ruled to acknowledge it.
- CS-1274 lane residual: `ops/loop/claims.py` and `ops/loop/ration.py` delete their lock files
  in one attempt with no retry - TRIGGER: a lock file measured left behind, or either module
  next touched.
- CS-1274 lane residual, pre-existing: an interrupt while the driver waits on a live worker
  releases the lane in the `finally` of `ops/loop/queue_loop.py` `run_cycle`, though
  `holder_pid` now makes holding it safe - TRIGGER: a lane measured FREE behind a live worker,
  or that release next touched.
- CS-1274 lane residual: an undeletable pid-0 lock on a lane's home index refuses the claim as
  `lane_held` although other indexes are free, where the kit's acquirer skips to the next
  index - TRIGGER: such a refusal measured with an index free, or the acquirer next touched.
- CS-1274 lane residual: a lock held open in read-only sharing makes the in-place neutralise
  fail too, leaving the lane RUNNING for the driver's life; the kit shares the gap - TRIGGER:
  a lane measured stuck RUNNING behind a dead worker, or kit v10 changes `_release`.
- CS-1274 lane residual, older than CS-1274: `tests/ops/test_driver_module_binding.py` writes
  its probe file into `ops/loop` while the a6 walk in `tests/ops/test_lane_inbox_surface.py`
  reads that directory - a parallel race failing 22-24 of 25 isolated three-test runs at both
  the pre-CS-1274 base and the CS-1274 tip, while `tests/ops -n 3` was green 10 of 10 -
  TRIGGER: the race reddens a real suite run, or either module next touched.
- CS-1272 responder residual, round 3 - the adversary loop stopped by cost against risk, 0 of
  511 live names affected: `ops/loop/inbox_responder.py` `is_damped` matches "terminal" and
  "noreply" as a substring and damps a MAIN ORDER or FIX whose name carries either, while the
  kit never skips an ORDER, FIX or RULING - TRIGGER: a live MAIN note so named, or `is_damped`
  next touched.
- CS-1272 responder residual, round 3: the kit's `note_sender` in
  `ops/fleet_kit/fleet_headless.py` also reads a title line (`# From LL - ORDER`) when the
  filename names no sender; the responder judges the filename only - TRIGGER: a live note
  whose sender only its title line names.
- CS-1272 responder residual, round 3: a judge word outside the vocabulary is treated as live
  (fail open; unreachable with the real verdict, and pinned by no arm) - TRIGGER: the verdict
  vocabulary changes, or the responder's judge next touched.
- CS-1272 responder residual, round 3: a sender-leading MAIN ORDER name gets sonnet, not the
  code model, because the kit finds no ORDER class there - TRIGGER: a live MAIN ORDER so
  named, or the responder's model choice next touched.
- The `docs/ARCHITECTURE.md` row of the `CLAUDE.md` section 4 table, and its copies in
  `.claude/agents/doc-sync.md`, `.claude/commands/sync-docs.md` and `CONVENTIONS.md`, still read
  "Module map, data flow, seams, ownership" and do not name the tooling map CS-1272 moved to
  that file's section 6, which its own header already claims - TRIGGER: the next edit to any of
  those rows, or a doc-sync run that routes a tooling fact by the table.
- `tests/test_subprocess_timeouts.py` keeps its own uncached `scan_repository()`, called about
  six times per run - the per-file floor CS-1277 cached away in `tests/toolpath_guard.py` -
  TRIGGER: the hook shard nears its tier-1 budget, or that module is next touched.
- The responder's item 13a printed checklist is not wired - only the progress-file checklist
  is - and printing the U+2610 box to a redirected cp1252 stdout can raise an encode error -
  TRIGGER: the headless path is ordered to print it (a kit v10 or a MAIN note), or the
  responder's output is next touched.

## Session 131 residuals - filed 2026-10-08 under product before process

- README says verify_env's `config/ports.json` row prints the dashboard's port and calls
  `<port>` "that `allocations` entry"; the row prints only base and band, and the port table
  names the dashboard (walk 2, R2) - TRIGGER FIRED in session 150: the R1 clone-command edit after the CS-700 flip landed as CS-1333
  (`docs/LEDGER.md`, 2026-10-21, CS-1333); OWED: this fix, or its move to `ROADMAP.md` once next.
- README's openssl hint "`git --exec-path` prints a path that starts with it" is ambiguous: Git
  prints `<Git install>/ucrt64/libexec/git-core`, two leading folders qualify, and only the
  outer one has `usr\bin` (walk 2, R3) - TRIGGER FIRED in session 150: the R1 clone-command edit after the CS-700 flip landed as CS-1333
  (`docs/LEDGER.md`, 2026-10-21, CS-1333); OWED: this fix, or its move to `ROADMAP.md` once next.
- `docs/OPERATIONS.md` section 1 has no venv or pip step, so a reader arriving from
  `.github/CONTRIBUTING.md` runs the bootstrap under the base interpreter and verify_env fails
  loudly (walk 2, O1) - TRIGGER FIRED in session 150: the R1 clone-command edit after the CS-700 flip landed as CS-1333
  (`docs/LEDGER.md`, 2026-10-21, CS-1333); OWED: this fix, or its move to `ROADMAP.md` once next.
- No walk has exercised a real browser's certificate warning, Python at the requires-python
  floor, or Windows 11; all four used `curl.exe -k`, the newest Python and Windows 10 build
  19041 - TRIGGER: the post-flip public-clone walk.
- A property-body walk that stops with bytes left over drops records from the object table
  entirely, so the clocked draw can still read complete - TRIGGER: a library save logs that
  warning.
- The adversaries' save-library sweeps copied real saves into the session scratchpad, recycled
  by the merger; an adversary brief must keep save copies under the gitignored `work/`
  directory - TRIGGER: the next adversary brief that sweeps the library.

## Session 132 residuals - filed 2026-10-08 under product before process

- The pre-push hook runs no ruff, while tier1's `Lint (ruff check)` step runs
  `python -m ruff check .` over the whole tree, so a lint fault the push passes reddens tier1:
  CS-1282's adoption pushed an I001 import order in `tests/test_claude_hook.py`, repaired by a
  second commit. Builder briefs now name the command - TRIGGER: a second tier1 red on lint
  alone, or the frozen pre-push hook next touched under a grant.
- Two stubbed diagnostic responder passes wrote zero-duration inbox lines into the gitignored
  headless usage log, which the weekly build-versus-inbox split reads - TRIGGER: that split is
  next computed, or a diagnostic pass is next run against the live log.

## Session 135 residuals - filed 2026-10-09 under product before process

- CS-1305 - `child_failure` in `tests/test_cs1172_branch_canaries.py` and
  `tests/test_cs1175_rule_narrowing.py` joins its redaction pattern from the canaries in
  their own order, not longest-first, so where one canary is a prefix (2 pairs) or a
  substring (5 pairs) of another a shorter match can win and leave a tail unredacted;
  unreachable today (CS-1301 adversary pass) - TRIGGER: a canary added, or `child_failure`
  rendering more than identifiers.

## Session 136 residuals - filed 2026-10-10 under product before process

The first five are residuals an adversary or MAIN named against slices of the unpushed
landing branch `s136-land`; the last is a process finding. None blocks a product item or
reddens a suite.

- From the TIER2-RED and CS-1300 concurrency adversary: the 5 s live-sibling retry in the quiet barrier can hide a sibling
  that stops inside it; it cannot turn a failing run green - TRIGGER: a tier2 or pre-push red
  traced to a sibling the barrier did not wait for.
- From the CS-1280 adversary: the end-to-end arm in `tests/surface/test_advice_source.py` does not check the
  4.00 MW figure in the card's reason (`tests/audit/test_balance.py` does) - TRIGGER: the
  reason text of that card next changes.
- From the CS-1285 slice A rounds: the A11 detail text can name the wrong field (cosmetic); a non-string
  ClassName in an unmodeled group is not flagged - TRIGGER: a registry with a non-string
  ClassName, or slice B v2 reading that detail.
- From the CS-1292 lenses: the SHA citation gate does not see a citation added and removed in a commit behind
  HEAD, a `..` spelling of the checkout path, or a forged commit-graph; only git 2.53 was
  tested; the docs tests match exact strings, so a rewording passes them; the banner text
  reads "no LLM in the advice path" - TRIGGER: the CS-700 S7a history rewrite, a git upgrade,
  or the README or banner next edited.
- MAIN's note that the repository description is about 300 characters, where GitHub shows
  about 160, is unaddressed - TRIGGER: the CS-700 S12a settings re-apply.
- 67 tests fail rather than skip when the shell's PATH lacks Git's usr/bin (openssl, sh): the
  session 136 landing suite, run from an agent shell, read them red; they pass with it -
  TRIGGER: a clean-machine walk or CI image without Git's usr/bin, or a third such red.
- Process: agents of one session shared the session scratchpad and overwrote each other's
  `prog.py`, `msg.txt` and possibly `freeze.json` - the session 135 shared-helper trap one
  level wider. Every agent brief names unique scratch file names - TRIGGER: a progress file,
  commit message or freeze witness read back with another agent's content.

## Session 137 - filed 2026-10-11 under product before process

Three conditional items from session 137: two from its rulings and one CS-1309 residual. None
blocks a product item or reddens a suite.

- CS-1311 - pin one diagnosed third-party save out of the library sweeps by content, size AND
  SHA-256, in a strict expected-refusal control; moved here under Ruling 4's reversal clause when
  the refused file left the library before the pin was built - TRIGGER: a refused library save
  reddens the sweeps again. The pin design and its precondition evidence: `docs/LEDGER.md`, the
  2026-10-11 CS-1311 record.
- Fuel derating, CS-1285's option C, deferred by Ruling 5: a derated fluid supply in place of the
  `supply-input-uncovered` indeterminate wherever every chain leaf is rated, its solver in
  `clockspeed/solve/` - TRIGGER: a measured source for extractor rates (CS-1048). The ruling:
  `docs/LEDGER.md`, the 2026-10-11 CS-1285 slice B v2 record.
- CS-1309 residual (a): save file paths, which can carry a world name, sit in the world
  provider's memo keys and in the fallback walk's frame locals. They are reachable only through
  a repr of the provider's attribute dict or a traceback rendered with its locals, and nothing
  renders either today; the base held one such path, the slice one per refused or identified
  save - TRIGGER: a locals- or vars-rendering path reaches a log, report or response. The
  close: `docs/LEDGER.md`, the 2026-10-11 CS-1309 CLOSED record.

## Session 138 residuals - filed 2026-10-12 under product before process

The CS-1285 close's residuals: the slice C rulings G1 to G6, the two adversary refutations and
the verifier are its records in `docs/LEDGER.md`, 2026-10-12. None blocks a product item or
reddens a suite.

- From the CS-1285 slice C rulings: the fuel demand card's subject is the sorted set of its fired
  classes (G1), so a dismissed demand card shows again whenever that set changes - TRIGGER: the
  engine issues one card per subject per rule (G1's reversal), or a dismissed fuel card is
  reported back.
- From the CS-1285 slice C rulings: a world with a built solid burner never auto-completes the
  fuel supply card, since `power.fuel_supply` records an indeterminate step for every
  indeterminate class and solid fuels are never measured (G2) - TRIGGER: a measured source for
  solid supply, or per-subject settlement in the ledger.
- COMMON-MODE, from the CS-1285 close: the fuel supply FIRE path has one reachable vanilla class,
  the liquid-fuel burner, and no library save builds one, so no real save has driven a fuel FIRE
  or REJECT; the rule's recomputation shares the fuel audit's formulas, so their agreement
  catches wiring faults, not formula faults; and the v2 ruling's `Desc_LiquidFuel_C` residual
  check is unmeasured for the same reason - TRIGGER: the first library save with a liquid-fuel
  generator built: probe both fuel cards read-only.
- From the CS-1285 adversaries: the fuel demand card's tier-2 "N built generators were never
  read" sums over every fired class without naming the class - TRIGGER: that reason text next
  changes, or a reader asks which class.
- From the CS-1285 adversaries: which reason the fuel demand card's tier-2 detail cites when a
  class carries several is not ruled (the rulings are silent) - TRIGGER: a ruling on reason
  precedence, or that detail text next changes.
- From the CS-1285 adversaries: a known demand beside an `instances-omitted` reason fires a
  settled fuel demand card, reachable from synthetic inputs only - TRIGGER: the fuel audit lets a
  class with an omitted instance keep a known demand.
- From the CS-1285 adversaries: the import detector in `tests/surface/test_advice_source.py`
  misses relative imports, and none exist today - TRIGGER: the first relative import in the code
  it scans.

The CS-1288 close's residuals: the slice C rulings F1 to F9, the F8 amendment, the /api/map scope
decision, the adversary refutation and the verifier are its records in `docs/LEDGER.md`, 2026-10-12.
None blocks a product item or reddens a suite. Its common-mode residual is CS-1315 and its /api/map
residual CS-1316, so neither has a line here.

- From the CS-1288 slice C rulings: tier 1 carries no build marker (ruling F5), so any renderer
  that shows headlines only - the overlay among them - must still show the build-mismatch state, or
  it presents an off-pin card as the save build's own - TRIGGER: a headline-only surface ships (F5's
  reversal), or the overlay mode is built.
- From the CS-1288 adversary: the F7 arm 2 census in `tests/advisor/test_every_rule_fires.py`
  counts `Recommendation(` calls by callee name, so a rule module binding `Recommendation` under
  another name could add a return site without the build caveat that no arm counts; decided a
  residual, not hardened - TRIGGER: the next rule module added to `RULE_MODULES`, or any rule module
  binding `Recommendation` under another name.
- From the CS-1288 adversary: with no pin, a card's tier 2 says the save build was never compared
  "as no pinned build exists", while its tier 3 carries the audit's `build-uncompared` detail, which
  says every nameplate figure is priced at the pinned build; reachable only if the pin fails to
  parse - TRIGGER: `GAME_CHANGELIST` in `clockspeed/data/version.py` reads None, or either text next
  changes.
- From the CS-1288 adversary: `tests/advisor/test_build.py`'s adapter arm, exactness-walk arm and
  forged-input rows run only at the pin plus one, while fix 1 put its off-pin caveat arms on both
  sides of the pin - TRIGGER: the next edit to `clockspeed/advisor/build.py`.
- From the CS-1288 adversary: an off-pin run reopens a completed card, completed back to new,
  until the next on-pin run, since an off-pin rule never settles (ruling F1); `advise_and_record` in
  `clockspeed/advisor/advise.py` has no production caller - TRIGGER: `advise_and_record` gains a
  production caller.
- From the CS-1288 adversary: the build caveat checks the warning detail's type only; the audit's
  detail table is private to `clockspeed/audit/build.py`, so a forged detail is not reachable from a
  real input - TRIGGER: a build warning detail built from anything but that table, or the table made
  public.

The CS-1298, CS-1313 and CS-1314 closes' residuals: the rulings Q1 to Q3, the Q3(a) amendment, the
batch adversary, both fixes and the verifier are their records in `docs/LEDGER.md`, 2026-10-12.
None blocks a product item or reddens a suite.

- From the CS-1313 batch adversary (its F4): the closed equipment-group list in
  `clockspeed/data/registry.py` is held to the game's own docs only by the two installed-document
  arms of `tests/data/test_registry.py`, which skip where no game is installed, so CI never checks
  it; a patch adding an equipment group, or giving a second equipment class a power field, reddens
  only on a machine with the game - TRIGGER: a pin move.
- COMMON-MODE, from the session 138 rulings: `Desc_Locomotive_C`, a vehicle descriptor the registry
  carries in its consumer namespace with no power figure, is not equipment under ruling A1, so a
  record of it would count as a built consumer through a draw gap; no library save holds one, 0 of
  41 read - TRIGGER: the first library save holding a locomotive record.
- From the session 138 rulings, the dropped-recipe blind spot: a recipe the registry dropped hides
  its producer class from the flow and from starvation, so a record of that class is not named and
  the flow can read complete; pinned as current behaviour by
  `tests/audit/test_flow.py::test_residual_a_recipe_the_registry_dropped_hides_its_producer_class_from_the_flow` -
  TRIGGER: a registry change to which recipes it keeps or drops, or that arm reddening.
- From the session 138 rulings: the hover-pack save shape is unmeasured - no library save holds an
  `Equip_HoverPack_C` record, 0 of 41 read, so its exclusion is proved on synthetic records only,
  while every other equipment record the library holds reads as a top-level actor - TRIGGER: the
  first library save with a hover-pack record: confirm it is an actor record and still excluded.
- From the CS-1314 fix verifier, two text leftovers: the CS-1314 starvation section comment in
  `tests/audit/test_balance.py` still says "a built record of a class that runs recipes", and the
  CS-1313 equipment text in `clockspeed/audit/balance.py` still calls equipment records "built
  records" - TRIGGER: the next edit to `clockspeed/audit/balance.py`.

## Session 139 residuals - filed 2026-10-12 under product before process

The CS-1318 repair's residuals; its record and the session 139 rulings are in `docs/LEDGER.md`,
2026-10-12. Neither blocks a product item or reddens a suite.

- From the CS-1318 refutation: `tools/freeze_witness.py` counts untracked bytecode in its digest, so
  it can report MOVED while every tracked byte is unchanged - TRIGGER: a witness reads MOVED on a
  candidate whose tracked bytes are unchanged, or the next edit to `tools/freeze_witness.py`.
- From the CS-1318 adversary: the reap check in `tests/test_hook_probe_bound.py` falls back to a
  one-shot `kill -0` where there is no proc filesystem (macOS), so a zombie there still reads as a
  survivor; latent while no CI job runs on macOS - TRIGGER: the first CI job on macOS.

The CS-1323 close's residuals; its record and its stop ruling are in `docs/LEDGER.md`, 2026-10-12.
None blocks a product item or reddens a suite.

- From the CS-1323 adversaries: the KEEP RULE's Recycle Bin call in `.claude/commands/done.md`
  passes `OnlyErrorDialogs`, which can block a headless run on a dialog, and a relative folder path
  resolves against the .NET working directory, not the shell's; both fail safe, keeping the folder -
  TRIGGER: the KEEP RULE next runs at S12a, or the next edit to its recycle step.
- From the CS-1323 adversaries: `tests/test_done_ritual_arms.py` pins done.md's step order by
  position and some clauses by phrase, so mutants survive: "but only the records" in KEEP RULE step
  (1), dropping "recorded deletion is still absent" in step (4), and "unless the reset already
  ran" - TRIGGER: the next edit to the KEEP RULE or to those arms.
- From the CS-1323 6.1 ruling: `memory/full-authority-adjudicate-do-not-ask.md` still states
  `CLAUDE.md` section 6.1's push rule as absolute, without the /done cases done.md names - TRIGGER:
  the next memory staleness scan, or the next edit to that leaf.

## Session 140 residuals - filed 2026-10-13 under product before process

The game patch's residuals; the CS-1315 and CS-1316 R3 reversal record and the CS-1324 re-pin
record are in `docs/LEDGER.md`, 2026-10-13. Neither blocks a product item or reddens a suite.

- From the session 140 R3 narrowing: install-side inputs other than the docs file moved with the
  patch and carry no pinned digest - the usmap read from the install
  (`clockspeed/save/usmap.py::USMAP_RELATIVE`) and Headers.zip
  (`clockspeed/data/assets.py::HEADERS_ARCHIVE_PARTS`, 104 bytes larger than at ADR 0005); with no
  earlier digest, whether saves written at the previous build now decode differently is unknown -
  TRIGGER: a change in parse warnings on a save written at the previous build.
- From the session 140 R3 narrowing: `tools/drift_guard.py::_live_differences` prints "only the
  bytes moved" whenever the census is unchanged, which is false when only the build string moved -
  TRIGGER: the next guard (h) work.
- From CS-1325: `scripts/verify_env.py::MIN_PYTHON` asserts only the Python floor, not the
  `requires-python` ceiling in `pyproject.toml` - TRIGGER: the next `scripts/verify_env.py` work,
  or the cap moving.
- From CS-1325, a residual: `README.md` is at its 220-line budget and its Quickstart at its 10-line
  budget; the deferred clone command (CS-1333) will
  push both over, and its `git clone` line must sit in its own fenced block or
  `tools/flip_checks.py::command_lines` (check 5 reads python-only blocks) finds 0 commands again -
  TRIGGER FIRED in session 150: CS-1333 landed inside both budgets, README 220 of 220 lines and
  Quickstart 10 of 10, by relocation, with its clone line in a fenced block of its own, so check 5
  reads 4 commands (`docs/LEDGER.md`, 2026-10-21, CS-1333); nothing is owed - the next README
  addition presses both budgets again.
- From the CS-1315 slice A review (g2): `clockspeed/surface/providers.py::InstalledRegistryProvider`
  rebuilds the registry and re-hashes the whole multi-megabyte docs file (the pin's docs_bytes owns
  its size) on every request, and `clockspeed/data/registry.py::build_registry_from_bytes` keeps the
  raw bytes alive through decode, parse and normalize - TRIGGER: a measured latency or memory
  regression, or a cache item.
- From the CS-1315 slice A review (g3): `clockspeed/data/version.py::DOCS_SHA256` turns a null
  docs_sha256 in the pin into the string "None", which reads as registry-mismatch, not
  registry-unverified (it fails loud) - TRIGGER: a generator that can write a null docs_sha256.
- From the CS-1315 and CS-1316 close (K4): `tests/surface/audit_harness.py::_canned` serves the
  /api/solve and /api/optimize stand-in bodies with no build_state and no warnings, under a stale
  docstring, and no guard pins their key set to what the real doors serve - TRIGGER: the next
  `tests/surface/audit_harness.py` work.
- From the CS-1315 and CS-1316 close (K4): `registryLine` in
  `clockspeed/surface/web/panel_power.js`, `clockspeed/surface/web/panel_solve.js` and
  `clockspeed/surface/web/panel_optimize.js` prints "UNVERIFIED" with the served code for a
  registry-mismatch, less specific than the map panel's "bytes DIFFER" - TRIGGER: the next panel
  wording pass.
- From the CS-1315 and CS-1316 close (K4): `tests/surface/test_power.py::bare_rate_paths` would
  pass a top-level key spelled literally "warnings[0].count", since its exemption matches the path
  string, and passes a float anywhere (pre-existing) - TRIGGER: the next edit to that walker.
- From the CS-1315 and CS-1316 close (K4): the empty-throughput line in `mountMap`
  (`clockspeed/surface/web/panel_map.js`) lists every served warning code, the build codes
  included, as "the reason" no throughput was served - TRIGGER: the next
  `clockspeed/surface/web/panel_map.js` edit.

## Session 141 residuals - filed 2026-10-14 under product before process

The push 1 rulings' residual; the CS-1317 and CS-700 record is in `docs/LEDGER.md`, 2026-10-14. It
blocks no product item and reddens no suite.

- From the CS-1317 session 141 ruling: the canary pristine fixture's 300 s timeout
  (`tests/test_canary_population.py::TIMEOUT`) has about 1.8x headroom - TRIGGER: an error in
  `tests/test_canary_population_forced.py` on a runner whose install step is 10 s or under; then
  measure locally under a CPU cap before changing the timeout.

## Session 142 residuals - filed 2026-10-15 under product before process

The CS-1327 round-2 residuals; the route ruling and the round verdicts are in `docs/LEDGER.md`,
2026-10-15. None blocks a product item or reddens a suite.

- From the CS-1327 session 142 lens-1 residual: with a non-UTF-8 LANG, LC_ALL or LC_CTYPE set for
  git, .githooks/pre-push BLOCKS when the venv's own path is non-ASCII, because MSYS re-decodes the
  captured sys.executable bytes - TRIGGER: a push refused that way, or such a locale set for git;
  then a distinct adjudicator rules on a grant extension for Python starting the gate with
  sys.executable.
- From the CS-1327 session 142 adversaries: no test catches a success-path echo of the
  interpreter path the pre-push hook resolves (only the BLOCKED refusal's no-echo arm exists) -
  TRIGGER: the next `.githooks/pre-push` edit, or any hook test change near the resolve.
- From the CS-1327 session 142 adversaries, pre-existing: the pre-push hook's FLEET-COMMON 17
  identity check runs a bare `python` before the interpreter ladder, so a POSIX machine with only
  python3 cannot push - TRIGGER: a push refused on such a machine, or the next frozen-file grant
  for `.githooks/pre-push`.

## Session 143 residuals - filed 2026-10-16 under product before process

Process findings of session 143; the CS-1329 records are in `docs/LEDGER.md`, 2026-10-16. None
blocks a product item or reddens a suite.

- From a session 143 agent (agent-reported): the kit claims hook `ops/fleet_kit/fleet_claims.py`
  misreads quote-wrapped less-than and greater-than characters inside a sed command as redirects
  and claims bogus paths - a kit defect, owed to MAIN as ONE outbound note batched with any other
  answer under the 6-per-day cap, never edited here (FLEET item 11) - TRIGGER: MAIN's kit version
  fixing it, or such a claim blocking a real edit.
- From a session 143 freeze (agent-reported): the bytecode half of `tools/freeze_witness.py` reads
  MOVED while a concurrent suite run rewrites the bytecode caches - take a freeze record only after
  a full pytest collect-only run, with no suite running - TRIGGER: a MOVED reading with no source
  change, or the next edit to `tools/freeze_witness.py`.
- From the CS-1329 closing verifier (CS-1329 CLOSED 2026-10-16): the 120 s
  `NODE_START_TIMEOUT_SECONDS` in `tests/surface/test_panel_seam.py` is not pinned by its
  acceptance -
  `tests/surface/test_cs1329_driver_timeout.py::test_the_start_budget_is_a_separate_positive_budget`
  asserts only that it is positive, so 120 to 60 stays green - TRIGGER: a tier2 probe start-up
  reading at or over the 15 s slow-start line, a second 60 s red, or any edit to that constant.

## Session 145 residuals - filed 2026-10-17 under product before process

Process findings of session 145; the CS-1328 and CS-1307 records are in `docs/LEDGER.md`,
2026-10-17. None blocks a product item or reddens a suite.

- From the CS-1328 round-2 adversary (loop stopped by cost against risk, session 145): the sidecar
  detector misses a quoted two-part root whose folder continues, ends in a separator or is
  backticked (TWO_PART_SIDECAR_RE, same gap as TWO_PART_CHECKOUT_RE), a Git Bash backslash-escaped
  space, a doubled space, a PowerShell backtick-escaped space and a quote around one segment; plus
  the CS-1308 residuals (code joins, drive-relative forms, hashed 8.3 names). Trigger: a hit, or the
  public flip's outsider read.
- CS-1307 residual: the env-echo guards in tests/test_claude_hook.py (call_closure) follow callers by
  bare name only, so an alias, functools.partial, lambda, fixture, parametrized or argument-passed
  driver, or an inlined hooked git commit reaches a hook unseen - ten planted arms stayed green
  (session 145 acceptance adversary); trigger: an indirect caller of commit_through, push_through or
  run_wrapper lands, or a git-hook arm flakes under load.

## Session 149 residuals - filed 2026-10-19 under product before process

- CS-1330 residual: no test in this tree proves the vendored fleet_headless.spawn() refuses
  "halted" when a declared stop sentinel exists - a mutant `hit = None` stayed green except the two
  byte pins (session 149 S3b); trigger: the next FLEET-KIT re-pin, unless MAIN's kit suite is read
  to cover it.
- CS-1330 residual: the CS-1116 plant in tests/test_conftest_run_git.py uses _planted_bounds() but
  no arm asserts it does - a constant 30 s sleep or a constant 20 s assert survives at load factor
  1 (session 149 S3b M3d, M3e); trigger: the plant flakes under suite load, or the next edit to it.
- CS-1331 residual: the os.lstat half of the CS-1312 denial in
  tests/save/test_workdir.py::deny_stat_of was already vacuous at base - a forward-everything,
  deny-nothing stand-in leaves the CS-1312 partial-name cases green at base and at CS-1331, on
  Linux and on Windows (session 149 adversary), so "the denial is unchanged" proves nothing about
  that half; trigger: the next edit to deny_stat_of or to the CS-1312 cases.
- CS-1331 residual: the kit's fixture order (_fleet_headless_route asks for monkeypatch before
  _fleet_runtime_roots asks for tmp_path) keeps a test's patches live through tmp_path's teardown
  rmtree, so a narrow os stand-in can pass on Windows and fail only on Linux CI, and no guard here
  catches it; trigger: the next FLEET-KIT re-pin - re-check the order there.

## Session 150 residuals - filed 2026-10-20 under product before process

Commit B's lines (A-S12a ITEM 2 step 17, A-432 step 15; the CS-700 record in `docs/LEDGER.md`,
2026-10-20), then the session 150 merger's. None blocks a product item or reddens a suite.

- CS-704 tidy (A-S12a ITEM 4.5 and 4.6, ruled no edit owed): the trailer-baseline accept set in
  `.github/workflows/tier1.yml` and `tests/test_trailer_routes.py` still lists its pre-rewrite
  member beside that member's S7a image, and `tools/sha_citation_gate.py` still holds the
  S7A_IMAGE_ROWS allowlist rows; tier1 resolves the image as its baseline, so dropping them would
  amend the 2026-10-04 CS-704 ruling (the accept set is exactly two) in a workflow and a test
  module; trigger: a tier1 red on that step, or the next edit to either file.
- CS-700 cleanup item (A-S12a ITEM 2 step 17; CS-NEXT-SESSION.txt C13): retire or reset the
  old-history linked worktrees one at a time, each classified by content and bundled before its
  removal, its M2 push guard taken off only as it retires and never pushed from; then prune the
  pre-rewrite local refs in one update-ref --stdin transaction after a fresh bundle, never
  tagged; never a bulk prune, never a live agent's tree (session 165 read, after CS-1449 retired
  the no-unique-patch class: every remaining unmerged branch holds a unique patch by git cherry
  and none reverse-applies whole on main; the branches whose every unique commit has a subject
  twin on main need an adjudicator superseded-by-content ruling before any retire, under the
  CS-1449 compare-and-delete fence; the session 152 sweep archive and its ref stay while CS-1295
  reads them); trigger: the lanes need the worktree
  slots or the disk, or C13 is worked.
- Outbound send bypass (session 150): on 2026-10-19 a sub-agent delivered an outbound note to
  MAIN by writing the destination copy directly instead of through `tools/outbound_send.py`; it
  ran the outbound gate standalone first, so nothing leaked, and the note re-gated CLEAN on
  2026-10-20, but no delivery record was written for it; trigger: an outbound send bypasses the
  send tool again.
- CS-1317 deferral, tier1 growth (the session 150 ruling (C); `docs/LEDGER.md`, 2026-10-20,
  CS-1317): the tier1 readings refresh waits - the measurement record's digest-pinned seed rows
  anchor on the superseded tier1 window, so a refresh re-anchors them across the CS-1223 F1
  fence, and the scan shard stays in `PENDING_READINGS` in `tools/tier1_growth.py`; trigger: five
  green tier1 runs on main, all on 4-vCPU runners, or any tier1 budget line over 420 s.
- CS-1317 deferral, tier1 concentration (the same ruling): the profile refresh waits, and the scan
  shard stays in `PENDING_PROFILE` in `tools/tier1_concentration.py`; trigger: the growth line's
  trigger plus a measurable before/after pair.
- From the CS-1332 correctness round: JSON loaders that feed a pin or an allow decision keep the
  last row of a repeated key without refusing it - `tools/freeze_witness.py::load_record`,
  `tools/drift_guard.py` (the port record), `tools/licence_audit.py`, `tools/main_provenance.py`
  and the frozen `tools/precommit_gate.py` - the shape `tools/sha_citation_gate.py::refusing_repeats`
  closes for the binary pins; trigger: a repeated key found in a file one of them reads, or the
  next edit to one of those loaders (the frozen one through the `CLAUDE.md` section 6 route).
- From the session 150 CS-700 close: THE CS-700 WINDOW block of `.claude/commands/done.md` - the
  window-signal read in its step 0, the KEEP RULE and the window clauses in the steps after it - is
  dormant now that the flip block's window has passed, yet its signal still reads OPEN on any HEAD
  whose own commit touches `tools/sha_citation_historical.json`, and that /done would then commit
  nothing, run no suite and push nothing; retire it; trigger: a commit that touches that file, or
  the next edit to `.claude/commands/done.md`.
- CS-G03 residual, walk evidence held by digest only (the 2026-10-20 CS-G03 record in
  `docs/LEDGER.md`): the session 146 walk that record carries to T2 is held in the tree by sha256
  alone - its grade and its walk log are files outside the tree - so no reader of the public
  repository can re-check the walk itself; trigger: the CS-1334 walk is recorded, or anyone asks to
  re-check the session 146 walk.
- CS-G03 residual, ExecutionPolicy Bypass untested (the same record): the session 146 walk's
  Sandbox runner was started with `-ExecutionPolicy Bypass`, so no walk has run the README
  Quickstart, its process-scope `RemoteSigned` line and the venv activation after it, from the
  default execution policy a new PowerShell starts with; trigger: the CS-1334 walk, whose runner
  then starts without Bypass, or the Quickstart's PowerShell lines next touched.
- From the session 150 G review: `tools/outbound_send.py` never calls
  `ops/fleet_kit/fleet_inbox.py::OutboundCap` - its `main` asks no `allow` and its
  `perform_send` appends no `record` row - so no note this tree sends counts against the FLEET
  item 14 c daily outbound cap, and no send is refused at it. The owner is this tree, not the kit
  (`docs/LEDGER.md`, 2026-10-21, the CS-700 correction record). Two uncounted non-exempt sends
  are measured: the 2026-10-18 1330 ANSWER and the 2026-10-21 1312 ANSWER. It stays here under
  the CLAUDE.md section 7 product-before-process fence; trigger: the next edit to
  `tools/outbound_send.py`, or a local day on which this tree sends more non-exempt notes than
  that cap allows.
- From the session 150 H pointer sweep: the frozen `.githooks/commit-msg`'s CS-813 comment
  block points at `docs/item_notes/phase7.md` for CS-813's four leaks, but CS-813 closed and
  its section moved to `docs/history_notes.md` (its record: `docs/LEDGER.md`, 2026-09-25,
  CS-813); repoint it there; trigger: the next adjudicated grant that touches
  `.githooks/commit-msg`.
- From the CS-1231 slice C landing (the CS-1231 L1 DEVIATION record in `docs/LEDGER.md`,
  2026-10-21): a tree-side Windows job object, started by `ops/loop/run_lane.ps1`, that kills the
  worker's orphaned descendants when the driver's backstop kill fires - today an orphan holding
  the CLI's output pipe survives the backstop; trigger: MAIN declines the kit FIX, or a real lane
  log shows an orphan.
- Repo-casing residual (the CS-1333 landing): `CITATION.cff`, `tools/measurement_record.py`'s
  `REPOSITORY_URL` (which `tests/test_measurement_record.py` binds to `CITATION.cff`) and the
  origin remote still spell the repository in the old casing, which the forge redirects; trigger:
  the forge stops redirecting the old casing, or the next measurement-record change.
- From the CS-1234 close (`docs/LEDGER.md`, 2026-10-21, CS-1234): two `ops/loop/inbox_status.py`
  ETA mutants survive the suite - the ten-run window widened (`ETA_KEEP` raised) and the
  even-count median taken high (`statistics.median_high`) each leave
  `tests/ops/test_inbox_status.py` and `tests/ops/test_inbox_responder.py` green, re-measured by
  the session 150 merger against a kill control; an adversary's probe kills both (agent-reported);
  trigger: the next edit to `ops/loop/inbox_status.py::TaskClock`, or a published `task_eta_s`
  that is not the median of the last ten completed runs.
- From the CS-1234 close: a worker that crashes within seconds exits on its own as failed, which
  `ops/loop/inbox_responder.py::COMPLETED_OUTCOMES` counts as a completed run, so its few seconds
  enter the Running Session ETA; trigger: a published ETA pulled down by fast failures, or the
  next edit to `COMPLETED_OUTCOMES`.
- From the CS-1318 rework's adversary (agent-reported): `tests/test_hook_probe_bound.py::ZOMBIE_MAKER`
  left no zombie in 5 of 28 MSYS runs, so its zombie arm sometimes grades a process that is
  already gone; the session 150 merger's 28 unloaded runs through the arm's own spawn read a
  zombie in all 28, so the miss is unreproduced off load; trigger: the next edit to that arm, or
  the CS-1318 rework's next round.
- From the CS-1043 landing (`docs/LEDGER.md`, 2026-10-21, CS-1043): 2 of the 96 distinct
  schematic-cost item classes resolve to no registry item, and no group of the docs file
  defines either; they carry 180 cost-blob references (179 on parsed cost lines, 1 inside
  the amount-less cost). `clockspeed/progress/milestones.py::unresolved_cost_items` flags
  them and their milestones' rates publish None; trigger: the next docs-file version bump,
  or a registry item-coverage item.
- From the session 150 lane cycle: `ops/loop/run_lane.ps1` passes no `--slot`, so a lane
  usage line's `slot` is never the lane's own id - it falls back to the governor slot's name or
  to null - and `ops/fleet_kit/fleet_headless.py` documents null as a valid `slot`; trigger: MAIN
  names a slot convention, or the kit makes `slot` required.
- From MAIN's 2026-10-21-1508 RULING, whose CS-1342 part is CLOSED (`docs/LEDGER.md`,
  2026-10-21, CS-1342): once kit v21 is adopted, remove the CS-1331 helper fix and the
  `tests/conftest.py` extra_ignore of the board's `state.json` and `status.json`, and carry the
  landed CS-1342 read-back ("halt_file change: commit, responder no longer halted") in the v21
  adoption ANSWER, no separate note; trigger: kit v21 adopted, after 2026-10-26.
- From the session 150 lane scopes (`docs/LEDGER.md`, 2026-10-21, the SESSION 150 LANE SCOPES
  record): the queue-b and queue-c lanes are not wired - `ops/loop/lane_launcher.py::LANE_COMMANDS`
  names queue alone - so the `registry-audit` and `ratio-settle` scopes in
  `config/lane_scopes.json` reach no lane; trigger: a second lane is started, or the next edit to
  `LANE_COMMANDS`.
- From the same record: `tools/headless-queue.md`'s scope step runs `python -m ops.loop.scope`
  without `--lane`, and the module's `--lane` default is the queue lane, so a queue-b or queue-c
  worker following that prompt would read the queue lane's scope; trigger: queue-b or queue-c
  wired, or the next edit to that step.
- From the same record: the main session cannot claim a row - `ops/loop/claims.py::try_claim_row`
  refuses the main tree through `ops/loop/lanes.py::require_worktree` - so a row the main session
  works is never claimed and a lane can take it at the same time, the root of session 150's
  CS-1043 collision; trigger: a second main-versus-lane collision on one row, or the next edit to
  `try_claim_row`.
- From the CS-1337 close (`docs/LEDGER.md`, 2026-10-21, CS-1337): the README's How this repo is
  built section repeats `.github/CONTRIBUTING.md`'s precedence rule, that the owner file a rule
  names governs - a restated rule with somewhere to drift; trigger: the next edit to that README
  section or to the rule in `.github/CONTRIBUTING.md`.
- From the CS-1338 outsider read (`docs/LEDGER.md`, 2026-10-21, CS-1338 part A), O1 to O4, O6 and
  O7, owned by the hand-off rewrite: the hand-off calls CS-1231 slice C unbuilt, restates
  CLAUDE.md's byte headroom instead of naming `tools/doc_budget.py`, gives zero open alerts as a
  triage, and carries a stale next-free-ID line; the session 149 `WAKEUP_NOTES.md` entry asserts
  both states, and its entries break the file's ids-plus-pointer Shipped shape; trigger: the next
  /done.
- From the same read, O10: `.claude/commands/drift-guard.md` restates the port band
  `config/ports.json` owns and other trees' bands; point at the owner instead; trigger: the next
  edit to that command or to `config/ports.json`.
- From the same read, O11: `.claude/commands/orchestrated-run.md`,
  `.claude/commands/drift-guard.md`, `.claude/commands/weekly-hygiene.md` and
  `.claude/commands/sync-docs.md` describe a semantic memory store, while `tools/memory_sync.py`
  says none is wired; one clause in each saying so, else grep `memory/`; trigger: the next edit to
  any of the four, or a store wired.
- From the same read, O12: all nine `.claude/commands/` files open with a kit-version banner that
  reads to an outsider as the current kit version; reword it as "since" that version; trigger: the
  next kit adoption that touches those files.
- From the same read, O13 and O14: `.claude/commands/done.md` says the operator pastes the hand-off
  into a cold session, where the rest of the file says the session starts from continue; and
  `.claude/commands/tdd.md` step 5 runs mypy with a target, which replaces config discovery and
  cannot see `tests/`, so it should be bare `python -m mypy`; trigger: the next edit to either
  command.
- From the same read, O15: `.claude/commands/audit.md` restates which save versions the operator's
  library holds, a measured fact that drifts as the library changes; point at the save layer's
  version dispatch instead; trigger: the next edit to that command, or a save version bump.
- From the same read, O16: the CLAUDE.md precedence paragraph's clause (b) does not parse as a
  sentence; reword it to say FLEET item 13 now carries the checklist section 2.3.1 applies;
  trigger: the next edit to that paragraph.
- From the CS-1342 close (`docs/LEDGER.md`, 2026-10-21, CS-1342): `ops/stop_sentinels.json`
  still declares INBOX_STOP tree-wide, so a standing INBOX_STOP stops the lane spawns as well as
  the inbox responder - the mirror of the QUEUE_STOP case MAIN's 1508 RULING moved onto the lane
  halt_file, and not ordered; trigger: MAIN orders it, or the next edit to
  `ops/stop_sentinels.json`.
- From the same close: a mutant deleting the `os.path.lexists(halt)` re-check in
  `ops/loop/queue_loop.py::kit_spawn` survives the suite; it matters only in the rare race where
  QUEUE_STOP is removed between the kit's own halt check and that re-check; trigger: the next
  edit to `kit_spawn`, or a lane night recorded as `queue_stopped` with no QUEUE_STOP standing.
- From the CS-1336 close (`docs/LEDGER.md`, 2026-10-21, CS-1336): the Conventional subject rule
  and the hand-written merge, revert and cherry-pick subject rules in `.github/CONTRIBUTING.md`
  section 4 are documented, not enforced - `.githooks/commit-msg` (frozen) never reads a type,
  and a bare `git revert` or `git cherry-pick` commits without running it; trigger: a subject
  that is not Conventional, or a merge commit, lands on main after the cutover.
- From the CS-1244 close (`docs/LEDGER.md`, 2026-10-22, CS-1244): `clockspeed/solve/relax.py` and
  `clockspeed/audit/flow.py` have NO row in `docs/ARCHITECTURE.md` section 1.1's module map and no
  entry in its package-topology tree, despite having landed, and that table is effectively FROZEN
  against new rows because two live `file:line` pointers cite lines below it by NUMBER -
  `tests/test_precommit_gate.py` and one in append-only `docs/LEDGER.md` - so every future module
  accumulates in pillar prose instead, as CS-1244's own `clockspeed/solve/strategy.py` did; the
  repair is by-name citation at both sites, the second needing an appended correcting record
  because that file is never edited where it stands; trigger: the next edit to that table or to
  either citing site.
- From the same close: `tests/solve/golden/ratio.json` carries no C5 case at all, so the C5
  chain's machine counts, ore demand and byproducts have no ratio golden, and the CS-1244 strategy
  corpus solves that chain from an inline request instead; trigger: the next edit to the C5
  constants in `tests/solve/synthetic.py`, or a second consumer needing a C5 ratio figure.
- From the same close: `clockspeed/solve/strategy.py`'s docstring claims no division appears
  anywhere in the module; that is true today and is graded only by its CONSEQUENCE - the
  zero-scored-reference arms - and never structurally, so an `ast.Div` ban over the module body
  would grade the spelling claim directly rather than through what it causes; trigger: the next
  edit to `clockspeed/solve/strategy.py::check_threshold`, or a second module making the same
  spelling claim.
- From the same close: the intersection of the unpriceable-power domain and the
  zero-scored-reference domain is UNGRADED - an unpriceable reference short-circuits before any
  comparison is reached, so the two domains never meet in a test; trigger: the next edit to
  `clockspeed/solve/strategy.py::check_threshold`'s refusal handling, or a world producing an
  unpriceable recipe at a requested rate of zero.
- From the CS-1343 close (`docs/LEDGER.md`, 2026-10-21, CS-1343):
  `clockspeed/progress/milestones.py::milestone_requirement` and `::milestone_requirements` still
  take a bare `SchematicCatalog` rather than a `SchematicSource`, and the module docstring of
  `clockspeed/progress/milestones.py` overstates that the catalog arrives through the source;
  trigger: CS-1046 wires a concrete `SchematicSource`, or the next edit to either function.
- From the same close: the WARN code spellings in `clockspeed/progress/milestones.py`, among them
  `WARN_ASSET_PATH_UNKNOWN` and `WARN_UNMATCHED_PURCHASED_PATH`, are unpinned - no arm reddens
  when a spelling changes; trigger: a consumer matches on a WARN code, or the next edit to those
  constants.
- From the CS-1334 walk (`docs/LEDGER.md`, 2026-10-22, CS-1334): the `docs/OPERATIONS.md`
  section 1 bootstrap leaves openssl off PATH, so `scripts/verify_env.py` reports it MISSING
  (soft) on a fresh machine; trigger: the next edit to `docs/OPERATIONS.md` section 1, or
  CS-1334's re-walk.
- From the CS-1349 landing (`docs/LEDGER.md`, 2026-10-23, CS-1349): a non-ASCII environment name
  that Windows Python upper-cases to CS_PUSH_REPORT (U+017F) survives the `.githooks/pre-push`
  unset and aims the report at its path, fail-closed; action: unset every inherited name with a
  byte above 0x7F, with a U+017F arm and a ProgramFiles(x86) control; trigger: such a name seen in
  a real environment.
- From the CS-1340 close (`docs/LEDGER.md`, 2026-10-24, CS-1340): `clockspeed/save/objects.py`
  collapses repeated tag names last-wins and drops the array index, top level and struct
  interiors, for every reader; promote when a reader consumes a repeated name.
- From the same close: CS-1340 reopen trigger: a library save holding a part-paid phase, or a
  1.0-native world that writes `mGamePhaseCosts` - re-measure; never map `EGP_` names to `GP_`
  phases without measuring.
- CS-1347 residual (`docs/LEDGER.md`, 2026-10-24, CS-1347): if power requests on real game data
  start refusing (PowerNotComparableError at POST /api/optimize), consider skipping unpriceable
  candidates at the door in both backends (adjudicated option (d), out of CS-1347's scope).
- From the CS-1240 adjudication (`docs/LEDGER.md`, 2026-10-24, CS-1240): the Unmodelled content
  panel's first-read history lives in the dashboard provider's memory, so a restart forgets it
  and a class first read in an earlier server run shows "this save"; a history that survives a
  restart needs an ADR allowing a GET to write before any store is built; trigger: the operator
  asks for first-seen to survive a restart.

## Session 151 CS-1295 review findings - filed 2026-10-24 under product before process

The PROPOSED rows of the first CS-1295 review run, one line each, cited by finding id. The
findings file is `docs/_archive/2026-10-24-cs1295-repo-review-findings.md`; the record, with
the verifier's corrections, the operator-gated ids and why F028 is not filed, is in
`docs/LEDGER.md`, 2026-10-24, CS-1295. None blocks a product item or reddens a suite.

- CS-1295 review F001: CLAUDE.md measured 40767 bytes on 2026-10-24 against the 40960-byte hard
  fail in `tools/doc_budget.py`, about 190 bytes of headroom, so the next CLAUDE.md edit that
  adds text fails CI; first relocate a section 7 entry or section 2 prose to
  `docs/history_notes.md`, never touching the FLEET-COMMON block; trigger: the next edit to
  CLAUDE.md.
- CS-1295 review F002: BACKLOG.md and THIRD_PARTY.md, about 76 KB and 71 KB measured 2026-10-24,
  have no row in `tools/doc_budget.py`; add a budget row for each, or split THIRD_PARTY.md per
  dependency; trigger: the next edit to `tools/doc_budget.py`, or either file passing 100 KB.
- CS-1295 review F004 (INFERRED by the review): the tracked `memory/` store and the harness-side
  memory store outside the repo, about 70 leaves, overlap in topic and no line records which
  store owns which fact class; write that line; trigger: one fact found in both stores, or the
  sidecar consolidation worked.
- CS-1295 review F008: `.claude/scheduled_tasks.lock` is excluded only by the local
  .git/info/exclude, so a fresh clone or a new worktree shows it untracked; add it to
  `.gitignore`; trigger: the next edit to `.gitignore`, or the lock seen untracked in a clone.
- CS-1295 review F009, WEAK (the session 151 verifier): the report list in
  `.claude/commands/weekly-hygiene.md` names a bare verify_env.py where its run step already
  spells scripts/verify_env.py - a label, not a broken command; spell the path there; trigger:
  the next edit to that command.
- CS-1295 review F012: `.github/workflows/tier1.yml` (about 91 KB) and
  `.github/workflows/tier2.yml` (about 61 KB) are single workflow files; factor their shared
  steps into composite actions; trigger: the next structural edit to either workflow.
- CS-1295 review F017: `clockspeed/audit/collectibles.py`, `clockspeed/audit/footprint.py` and
  `clockspeed/data/blobs.py` are not mentioned in `docs/ARCHITECTURE.md`; add module-map rows,
  minding the line-number freeze the CS-1244 close line above records; trigger: the next edit to
  that module map.
- CS-1295 review F022: the gitignored data/social-preview.png and
  `docs/assets/social-preview.png` differ in bytes, and `tests/test_readme_audit.py` names both;
  keep one; trigger: the next edit to either image or to those names in that test.
- CS-1295 review F024: `docs/item_notes/phase4.md` measured about 100 KB on 2026-10-24; check it
  against the item-notes leaf-size rule (ADR 0010 and 0011); `docs/history_notes.md` also names
  two C: folders that no longer exist; trigger: the next edit to that leaf.
- CS-1295 review F030: stale lane claims for CS-301, CS-870 and CS-892 name a C: worktree that no
  longer exists, and the gitignored claims.jsonl and subagent_first.jsonl under ops/loop/control/
  have no rotation; clear the stale claims and rotate both logs; trigger: a lane refused on a
  stale claim, or either log passing 10 MB.
- CS-1295 review F032: the gitignored cs1275_cutover.py under ops/loop/control/ is the finished
  one-shot C-to-E move script and hardcodes C: paths, and only `docs/history_notes.md` mentions
  it; move it to the sidecar folder or send it to the Recycle Bin; trigger: the next cleanup of
  that folder.
- CS-1295 review F035: the tests/ root holds about 14 guard helpers, a JSON fixture and
  xdist_quiet.py beside about 120 test modules, several helpers import from test modules, and
  `tests/conftest.py` is imported as a library for run_git and walk_inventory; create
  tests/_support and move the helpers there; trigger: the next new helper at the tests/ root, or
  a helper import cycle.
- CS-1295 review F036: tests filed under the wrong layer - the drift-guard and item-notes-index
  tests under tests/data, the absolute-claims and oracle-citations tests under tests/save - and
  about 12 modules named by CS id rather than by topic; re-file each by layer and topic; trigger:
  the next edit to one of them.
- CS-1295 review F037: about a dozen test modules exceed 150 KB - the docs-citations,
  precommit-gate, queue-loop and tier1-budget modules lead, and the save world and properties
  tests pass 5.6k lines - split candidates; the inventory-library test needs the real save
  library and skips on a clean clone; trigger: the next edit that grows one of them.
- CS-1295 review F038: `tools/headless-queue.md` and `tools/headless-inbox.md` are not in the
  CLAUDE.md section 4 owner table; add them or relocate them, minding F001's headroom; the same
  finding lists data blobs beside code in tools/ and `tools/action_runtimes.py` with no caller
  beyond its test; trigger: the next edit to the section 4 table, or to either prompt's location.
- CS-1295 review F040: four ruling files exist only in gitignored work/ scratch - the session 137
  rulings, whose header says recording pends, and three session 138 rulings for CS-1285 part c,
  CS-1288 part c and CS-1313; confirm each reached `docs/LEDGER.md` or an ADR, else archive it to
  docs/_archive, before any prune of work/; trigger: any work/ prune (F039),
  or a reader needing one of those rulings.

## Session 151 residuals - filed 2026-10-24 under product before process

From the session 151 work and its /done (`docs/LEDGER.md`, 2026-10-24, the session 151 /done
record). None blocks a product item or reddens a suite.

- CI runs Python 3.14 only: every python-version key in `.github/workflows/tier1.yml` and
  `.github/workflows/tier2.yml` read 3.14 on 2026-10-24, while `pyproject.toml` declares
  requires-python from 3.13, so the 3.13 floor is never tested in CI; add one floor job; trigger:
  a failure seen only on 3.13, or the next structural edit to either workflow.
- The queue lane's progress file stops updating while the lane's builder runs: in the CS-1245
  cycle on 2026-10-23 it sat stale about 3.5 hours, past twice its own ETA step, so FLEET item
  12's staleness rule reads a healthy cycle as failed; have the driver refresh it while it waits
  on the builder; trigger: a cycle judged failed on that file's age, or the next edit to the lane
  driver's wait loop.
- `tools/sha_citation_gate.py::ALLOWLIST` gained 23 rows in session 151 for the worktree ids the
  dated CS-1295 review files under docs/_archive cite; CLAUDE.md section 4 excludes dated archives
  from search, so a distinct adjudicator rules whether the gate should skip docs/_archive instead
  of allowlisting each id; trigger: the next archive file citing a worktree id, or the next edit
  to that table.
- The first CS-1295 review spawn ran only with four switches beyond its ruled command - --root,
  --prompt-file, bypassPermissions and --floors-in-hooks; write the working command into the
  CS-1295 section of `docs/item_notes/phase7.md` before the next run; trigger: the next CS-1295
  review run.

## Session 155 residuals - filed 2026-11-03 under product before process

From the CS-1350 and CS-1351 orchestrated run (`docs/LEDGER.md`, 2026-11-03). None reddens a suite.

- A power rung with an unpriceable reference withholds the plan's own exact figure (CS-1351); publish it when
  tier 3 reaches a player; 0 unpriced rungs among 46 ranked targets on the richest world at CS-1371's
  close; trigger: a ranked library card with an unpriced rung.
- `clockspeed/solve/ratio.py`, `_plan_from` raises ValueError from zip on optimize_plan with no
  targets and a reachable candidate, under greedy or sinkable; it predates CS-1350, and the bound
  now answers first except under greedy with an unrecognized policy, pinned by
  `tests/solve/test_bound.py::test_no_targets_over_a_usable_set_answer_where_optimize_plan_crashes`;
  trigger: the next edit to that function.
- Under greedy a no-plan's trace names no backend, and 52 of 780 fuzzed greedy no-plans had a plan by
  brute oracle; the reason stays true of the search; trigger: greedy becoming a default.
- A zero-duration automated recipe drops at the door with no flag on the plan path; 0 of 291 on the
  real docs; trigger: a real count above zero.
- The plan subject key joins targets with a plus sign, so an item key holding one could share a card
  id; by reading only, 0 such item keys in the real docs; trigger: a mod item key with a plus sign.
- `docs/ARCHITECTURE.md` sections 2, 3 and 5 still read pillars 3 to 5 as not built, with no
  advisor-to-solve edge, and its tree omits `clockspeed/advisor/advise.py`,
  `clockspeed/advisor/build.py` and `clockspeed/advisor/plans.py`; rewrite to the built state;
  trigger: the next structural edit to that file.
- `clockspeed/solve/relax.py`'s docstring still says the advisor holds no rule trace; trigger: the
  next edit to that module.
- `clockspeed/audit/machines.py` joins unlocks by trailing token beside the whole-path rule (0
  disagreements, 132 of 157 by either route, one world); trigger: a measured path divergence.
- `docs/LEDGER.md` pins line numbers in `clockspeed/data/docs_extract.py`, which forced the FullName
  block to that file's foot; trigger: the next reorganisation of that module.
- CS-1371 lowered "any item the registry produces" in its clause 2, ground no machine makes them:
  recipe outputs no automated recipe makes are not selectable, 577 of 719 outputs less the resource
  group (547 building, 16 equipment, 8 vehicle, 4 item and 2 consumable descriptors), leaving 142,
  of which 28 read no-route on every world measured; trigger: a ruling that a target may be a
  hand-crafted or build-gun output.
- CS-1371 orders no cache: each stated derivation or state call re-solves the world, seconds on a
  real save, and the threading server does not stop other routes stalling: /api/health read 64 ms
  idle, 1571 ms median with one stated request in flight, 3671 ms with two, against the companion's
  2000 ms PROBE_TIMEOUT_MS; trigger: a companion probe off its start path, or a measured wait a
  player reports.
- 6 sinkable targets read route-refused: pillar 1 raises InfeasibleChain because
  Recipe_AluminaSolution_C's silica runs Recipe_Silica_C backwards; trigger: a player reports one,
  or a ruling that a route may take a second producer.
- Four 503 no_save from four fresh listeners on one clone, 200 on retry, cause unproven; trigger: one
  reproduction on a single listener or on the parent commit.
- CS-1371 surviving mutants, each one row: removed order, negative-machine guard, unmade beside other
  statuses, blank ClassName in the group, route machine figure;
  trigger: the next change to those lines.
- Plan outcome lines outweigh tier 2; the byproduct select reads 537 wide against 218 at 768; the
  advice panel sits below a 900-high fold; trigger: the next panel audit.
- A plan card's id moves with no rate, direction or policy, as CS-1371 clause 2 orders, so a dismissal
  at one rate hides the card at every other; the body is true, and the panel reads "no visible card
  answered this request" beside status ranked; CS-1380's panel line fired the old trigger, and an
  adjudicator re-filed it, a product defect CS-1371 clause 2 orders; trigger: a player reports a
  dismissed plan that will not return, or the next change to dismissal code.
- `clockspeed/data/registry.py::build_cost` takes the first of several build recipes for one
  descriptor, so a mod's machine with two can read locked; 0 on the pinned docs; trigger: a re-pin or
  mod content with two for one machine.
- plan_outcome_of carries no plan.unchecked, so a refused stated request never says recipes went
  unchecked; 0 on the pinned docs; trigger: a re-pin with any automated recipe unchecked.
- plan_offer runs its recipe join outside its try, so a hand-built registry naming an unmodeled
  machine can raise instead of reading a status; unreachable on a built registry; trigger: an entry
  point that skips build_registry.
- Pillar 1 gives a raw item no row, so a raw byproduct passes the balanced policy and tier 3 shows it
  as a negative raw input; unmeasured on a real world; trigger: a real chain measured reading this way.
- Stale prose, none shipped to a player: `clockspeed/surface/web/panel_scope.js`'s closing note names
  only the solve bench; trigger: the next edit to that file.
- `/api/advice` has no test on multi-card order: a card sort planted in `_listing` survives
  test_advice.py, test_advice_source.py and test_advice_golden.py; trigger: the next change to that
  function.
- a hardcoded direction check planted in `_stated_plan` survives, against the module's no-vocabulary
  claim; add a spy source accepting an off-list direction; trigger: the next change to that function.
- a cross-site GET to `/api/advice` with the four parameters runs the solve and can be repeated,
  unreadable there and the same class as `/api/solve` and `/api/optimize`; trigger: a ruling on a
  Sec-Fetch-Site refusal for all solver doors.
- The plan outcome's trimmed and unmade lines read ClassNames, outside CS-1379's clause, which is tiers 1
  and 2 alone; trigger: a player reports one, or the next panel audit.
- CS-1388 - CS-1382's owed real-world re-read: every library unlock set, every target and every byproduct
  policy; plan.adopt and plan.redesign card ids, routes and locked counts compared with the pre-CS-1382
  parent; rule errors 0; every difference traced to an extractor the world does not hold - TRIGGER: a
  library save holds a Mk3 miner or Resource Well recipe, or `plans.py` supply or `bound.py` changes.
- `clockspeed/audit/fuel.py::_extractable_by` reads forms on an entry whose resource restriction is unknown
  (empty, garbage or a flag of Maybe), and counts the portable miner and non-resource solids where a
  supply join would not; 0 disagreements over the pinned resource items; trigger: a fuel figure wrong on one.
- Weighed at the session 155 /done: `ops/loop/inbox_responder.py::_locked_pass` records a note's digest on
  any exit 0, handled or not, so an ok exit with no ANSWER never retries that ORDER by itself; read in
  session 153, no note lost so far (the 1535 pass timed out, no digest); trigger: an ORDER found
  unanswered after an ok exit.

## Session 155 rulings - filed 2026-11-03 under product before process

From the CS-1344 and CS-1295 rulings (`docs/LEDGER.md`, 2026-11-03). None runs this session and none
reddens a suite. Every CS-1295 line: a consumer check per group first, Recycle Bin only.

- The sidecar Temp tree is not bounded and not per session: 32,258 files and 24,835 dirs read for the
  ruling, cs-fleet9-adv-tmp plus cs-fleet9-adv-clone holding 20,082, so clause 2 of CS-1344 does not
  reach it and the ANSWER discloses it; a sweeper is new tooling; trigger: a MAIN FIX or RULING
  naming the tree, a measured logon cost from E:, or a headless scratchpad at 5000 or more.
- CS-1295 review F003: remove the ignored root log adj55_node_floor.log; precondition: it is still
  present, the LEDGER line naming it is history and not a consumer; trigger: an operator or MAIN
  order, a red suite, or disk pressure.
- CS-1295 review F021: prune dated scratch under the ignored data/; precondition: LEDGER cites
  data/rulings by sha256 and the CS-1334 harness stays, and the session 149 bundles stay until a
  per-tip proof is recorded; trigger: an operator or MAIN order, a red suite, or disk pressure.
- CS-1295 review F031: prune old logs under ops/loop/reports; precondition: spare queue_loop.jsonl
  and anything newer than 30 days; trigger: an operator or MAIN order, a red suite, or disk pressure.
- CS-1295 review F039: prune work/ scratch, flat top-level files only; precondition: F040 settled
  first, and `clockspeed/save/workdir.py` owns work/ and work/saves, and the sweep archive sits
  there; trigger: an operator or MAIN order, a red suite, or disk pressure.
- CS-1295 review F043: remove the three stray scratch files the first review run left in a system
  Temp folder; precondition: they are still those three; trigger: an operator or MAIN order, a red
  suite, or disk pressure.
- The installed ruff drifted OUT of the range `pyproject.toml` declares and nothing on this machine
  compares the two, which is the part still open. Measured 2026-11-12 by the lane: installed 0.17.3
  against a declared `ruff>=0.13,<0.16`, with TWO symptoms from ONE cause - 31 `ruff check .` findings,
  13 of them inside the byte-pinned `ops/fleet_kit/`, AND a RED suite at
  `tests/test_precommit_gate.py::test_the_format_finding_names_the_repo_relative_label_and_leaks_no_path`, the arm that plants a dirty file and asserts the gate NAMES it.
  `tools/precommit_gate.py` matches the prefix `Would reformat: `; 0.17 prints a different shape, so the
  gate still BLOCKED correctly - its verdict is ruff's EXIT CODE, never the message - but could match no
  filename. That red blocked every push from every tree, the lane's included.
  REPAIRED INTO THE BASE ENVIRONMENT, and that is disclosed rather than buried: the lane ran
  `pip install "ruff>=0.13,<0.16"` (0.17.3 out, 0.15.22 in) inside a `fleet_suite_gate --exclusive` slot.
  The session 156 hand-off has SINCE ruled that pip installs go only into `.venv` and never into base, and
  that ruling was not in the lane's tree when it acted. The outcome is benign and was checked: the main
  checkout's `.venv` already carries ruff 0.15.22, so base now matches the venv rather than diverging from
  it. A session following the hand-off is unaffected either way; the lane worktree has no `.venv` and runs
  base python, which is why base was what blocked it.
  Read back after the repair: `ruff check .` exit 0 `All checks passed!` - so all 31 were the skew and none
  was a real fault; `ruff format --check .` exit 0 over 449 files; `pytest tests/test_precommit_gate.py`
  exit 0 at 161 passed; `scripts/verify_env.py` VERDICT PASS. `pip check` reports one unrelated
  pre-existing conflict, pyinstxtractor-ng against xdis, not ruff.
  THE FENCE THIS CONFIRMS RATHER THAN CHALLENGES: `pyproject.toml` lines 132 to 148 already record this
  exact incident and say DO NOT WIDEN THIS BACK, because 0.16 reworded that very line. The upper bound is
  load-bearing; the in-range version is the contract.
  WHAT IS STILL OPEN. `scripts/verify_env.py` asserts only that ruff is importable, and
  `tests/test_dev_dependency_bounds.py` grades the declared STRING, so neither compares the INSTALLED
  version to the bound. CI installs the dev extra, resolves in range, and can never see the skew - which is
  why a 2026-11-05 install sat unnoticed for a week and why any `pip install -U ruff` reinstates it
  silently. The `.venv` ruling narrows the exposure without closing it, exactly as the bound narrows CS-484
  without closing it. The durable repair belongs to CS-484, whose own note already nominates
  `scripts/verify_env.py` as the site: an arm asserting the installed ruff falls inside the
  `pyproject.toml` range. Trigger: CS-484 being worked, or the skew recurring.
- CS-1361 residual: `isDisplayId` exists twice with two definitions - `shell/lib/geometry.js` takes an integer
  above 0, `shell/lib/state.js` takes a safe integer at or above 0. No live fault, because `serialize` refuses
  an unsafe integer to the 0 sentinel; one rule in two places is how the two come to disagree. Trigger: a third
  copy appearing, or either module changing its predicate.
- CS-1361 residual: `shell/main.js` passes only `displays` now, so `resolveBounds`'s documented `workAreas`
  fallback is unexercised by the application and lives only under test. Trigger: a second caller appearing, or
  a decision to drop the dual argument.
- CS-1361 residual: `main.js` never reads `placement.reason`, so all six of `geometry.js`'s reasons serve tests
  only and `DISPLAY_ID_GONE` has no production consumer - the module's own doctrine is that the reason is what
  makes it testable rather than merely exercised. Trigger: a diagnostic surface that would show the operator
  why the window moved.
- CS-1361 residual: that `screen.getDisplayMatching(bounds).id` draws from the same id space as
  `screen.getAllDisplays()[].id` is true of electron's API and unreachable in CI, and the whole saved-id round
  trip rests on it. Trigger: a launched-application check becoming cheap, or a report of a window forgetting
  its monitor.

## MAIN ORDER 0931 - filed 2026-11-14 under product before process

MAIN ORDER 2026-11-14 09:31 items 1, 3 and 4 open new tooling or guard work that neither blocks a product
item nor reddens a suite, so CLAUDE.md section 7 files them here; a MAIN note does not reverse that fence.
Trigger for all three: the operator's own words in the main session, or a measured product block.

- CS-1391 - ORDER item 1: the lane prompt template stops a build at 40 minutes, suite-gate waits included,
  after committing and writing its item-12 progress file per slice; the queue respawns the same item as
  the next slice, which reads that file. The kit spawn timeout stays 3600 s. Acceptance: the template read
  back with the stop line, and a test that a stopped slice respawns the same item.
- CS-1392 - ORDER item 3, the check half (the relocation half landed 2026-11-14): /done runs wc -c on
  the hand-off and above 25000 prints the five largest sections with byte counts and stops until one is
  relocated to docs/history_notes.md.
- CS-1393 - ORDER item 4: a new session-start reads script (MAIN names it session_start_reads) prints one line - remote equals HEAD or not, the
  CI conclusion for the full SHA, the timing record's blocked_by_flake - called from act 1 of the
  hand-off.

## Session 157 residuals - filed 2026-11-15 under product before process

From the CS-1384 close (`docs/LEDGER.md`, 2026-11-15). None reddens a suite.

- Display-name rule boundary tests: add \x01, \x08, \x0e, \x1b (refused) and "~" (quoted) to PARITY_NAMES in
  tests/advisor/test_display_name_keying.py; kills the CS-1384 adversary's surviving bound mutants in
  clockspeed/advisor/rules/display_names.py::usable_name.
- CS-1378 multi-hop consumer: the one-hop rule read 0 of 142 arm 2 targets gaining a route card on one library save
  (50 got a consumer but the second solve still refused, 3 found none; Plastic and Rubber need the consumer's own
  leftover eaten). Trigger: a product need for those targets; the session 157 adjudicator ruled a multi-hop follow-up
  belongs here only if the read-back read zero.
- CS-1373 arm gap: no fixture item has a recipe but no automated maker, so the clause's 'an item no automated recipe
  makes' case is reached only through plan_targets marking it raw; add one such item to the synthetic plan world and
  an arm naming it.
- CS-1376 token seconds: pin each SNOOZE_DURATIONS token to a literal number of seconds in
  tests/advisor/test_ledger.py; kills the surviving 3600 to 3601 mutant.
- CS-1376 comment: clockspeed/surface/web/app.js near the actions object still says "FIVE DOORS AND NOT ONE" with six
  doors present; correct it.
- CS-1374 follow-up: pin the machine choice for a held stage that several machines run (amend the clause with "where
  several machines run it, the first in its produced_in order that joins a build recipe with a path") with one arm; no
  installed case today.
- CS-1374 follow-up: render plan.redesign.unlocks in tier 3 as one line per locked stage, still generated from the
  trace.
- CS-1397 panel: the no-target "Advise on this world" press is hidden when /api/registry serves no plan_targets, though an act needs no target.
- CS-1246: AGING_EVALUATIONS has no value pin by design, because the clause names the constant; pin it only if a stated reason ever fixes the value.
- CS-1375 follow-up: a plan step with zero machines whose recipe has built machines reads replace as if off the route; pin whether a zero-count step counts as on the route.
- CS-1375 follow-up: a fresh world with zero machines reads unmeasured rather than more by the whole count; revisit if the operator wants that told apart.
- CS-1375 follow-up: a refused recipe tag is counted in both refused_recipe_tags and untagged_machines; decide whether tier 3 says the two overlap.
- CS-1375 follow-up: no real-save check yet that recipe_class_name and overclock_elided mean what the fixtures assume; add one to the gitignored-corpus probe.
- CS-1396 follow-up: neither installed provider (registry or schematic catalog) caches, so /api/registry and every advice request stating a schematic re-parse the docs file each time (about +40 ms measured); no budget is stated in BOOTSTRAP.md or docs/hud_doctrine.md.
- CS-1396 follow-up: the CS-1171 no-open twin does not cover the advice routes; widening it is a guard, so it waits under product before process.
- CS-1396 follow-up: red-first rests on the builder's report; the adjudicator re-measured only the repair mutant.
- Session 157 push: the first pre-push of the session batch was BLOCKED by memory pressure under load (MemoryError in tests/save/test_trailing_run.py::test_the_sweep_reaches_every_pair_this_item_covers, WinError 1455 in tests/test_claude_hook.py::test_the_settings_commands_run_under_a_shell_like_the_harness); both passed alone and on a quiet-box retry. Trigger: a repeat under load.
- UI audit harness: tests/surface/audit_harness.py serves no state route (404 no_such_route), serves the derivation's flow as null and answers a schematic act with 400 invalid_parameter, so a browser audit of the advice panel has to mock those states in the page, as UI-157 did. Trigger: CS-1400's re-audit, or the next panel audit.
- Lane governance: queue lanes push straight to origin/main (tools/headless-queue.md item 9), so a lane can falsely close an item and the close reaches the remote before any grading; CS-1246 was lane-closed, adjudicated NOT A COMPLETION and reopened. Session 157 graded lane landings after the fact. Candidate: a lane pushes to a lane branch only, and the main session lands it after an adversary and an adjudicator. Trigger: a second false lane close, or the operator's words.

## Session 158 residuals - filed 2026-11-16 under product before process

- CS-1400 follow-up: at 320px the advice card's inner width (179px) is under the snooze row's (214px), so the Snooze button wraps below its select; visible and usable, measured by the session 158 re-audit. Trigger: a phone-width pass over the panel.
- CS-1400 follow-up: the flow block's "Boundary flow" label is a body-weight p.note, the same weight as the text around it, so it reads as a note rather than a heading. Trigger: the next panel typography pass.
- CS-1394 follow-up: the transport rate pattern has no sentence anchor, so a stray rate phrase in unrelated description prose would be read as the class's capacity (two phrases are refused, a group whose ratios disagree is withdrawn). Trigger: a docs patch that adds rate prose to a transport description.
- CS-1360 follow-up: in the advice flow block a wrapped line restarts at column 0, so at narrow widths its continuation reads as a new edge line; it needs a CSS continuation indent (a hanging indent on the flow pre). Measured by the session 158 ui-auditor. Trigger: the next panel typography pass.
- CS-1360 follow-up: flow line legibility at 320px - each line now carries its unit, percent, fitting carrier and fastest carrier, and at narrow widths the chain block opens on a blank-looking wrapped first line. Trigger: a phone-width pass over the panel.
- CS-1360 follow-up: the bottleneck's denominator is the fastest carrier the registry publishes for the unit, not the fastest the world has unlocked; a world-aware denominator needs the unlock state among clockspeed/solve/carry.py's inputs. Trigger: a marked line names a carrier the world cannot yet build.

## Wave 0 close-check sweep residuals - filed 2026-11-19 under product before process

Each is a residual of an item the wave 0 close-check sweep CLOSED; the close records are in
`docs/LEDGER.md`.

- CS-425 residual - no visible console on hook spawns (sh, bash kit launcher) is human-eyes only; trigger: an observed flash; kit-hook part goes to MAIN's next kit version.
- CS-448 residual - a checkout cloned under the temp root re-arms the rootdir climb; trigger: test_the_save_suite_passes_with_no_install_and_no_save red with FileNotFoundError.
- CS-614 residual (closed as a duplicate of CS-987) - the planted lingering serve thread proof is manual (LEAKPLANT), not a committed arm; trigger: CS-600 roll-up requires it.
- CS-839 residual - a shell that resolves but does not work is not graded; trigger: a two-shell divergence with sh on PATH.
- CS-842 residual (closed narrowed per D87) - the criterion check is a substring floor, not a reader; adversary loop stopped by cost; trigger: a reworded criterion passes.
- CS-941 residual - an item listed, never acknowledged, then pulled has no arm; trigger: a pulled deliverable not reported.

## Wave 0 relocations - filed 2026-11-19 under product before process

Rows the session 159 plan ruled off the build set and wave 0 unit U-052 (CS-1406) applies, one batch per part. None is
a completion: each leaf section is moved byte-for-byte to `docs/history_notes.md` under the row's id, each batch has
one DECISION RECORD in `docs/LEDGER.md`, and the trigger on each line is the ruled one.

- CS-441 - Extend the exception-rendering sweep to a helper that takes the exception as a PARAMETER - TRIGGER: a real helper enters the blind spot (a cheap census over exception-typed parameters); the cut holds only while a counts-only re-measure shows the trigger has not fired (D76) - Rev: the trigger firing, or an adjudicator
- CS-445 - Bring the ADR 0008 tier-1 violations outside the fenced modules under a rule - TRIGGER: another item rewrites the cited docstrings anyway (fold the claim fix into that slice), or the ADR 0008 fence is widened repository-wide - Rev: the trigger firing, or an adjudicator
- CS-461 - Give the CS-420 census and its probe an ABSOLUTE floor instead of a relative one - TRIGGER: `_string_literals` or the comment walks are edited - Rev: the trigger firing, or an adjudicator
- CS-473 - Bring `tests/save/test_properties.py`'s prose under a fence - TRIGGER: CLAUDE.md section 7 (product before process) is the whole reopen trigger - the row is promoted when it starts to block a product item or turns a suite red; its emptiness-guard half gets no new id and stays in this one line (D76) - Rev: the trigger firing, or an adjudicator
- CS-488 - Bound the fixed-width table for a type word the module has never NAMED - TRIGGER: a change to `_FIXED_WIDTH_VALUES` landed from a tree without the save library, or CS-490 being taken (same table); this row reopens together with CS-490 - Rev: the trigger firing, or an adjudicator
- CS-490 - Bound the tag-carried exemption against a consistently CLAIMING module - TRIGGER: CS-426 lands a synthetic payload fixture - Rev: the trigger firing, or an adjudicator
- CS-501 - `MODULE_SCOPE_REACH` is one sentinel per file and absorbs further reach - TRIGGER: CS-807's route and CS-808 close; ORDER: this row is LAST in the reach-guard train, after CS-807's route and CS-808 (D89, D90); KEY: the reached callee's dotted spelling, as a set under `MODULE_SCOPE_REACH` (D90) - Rev: the trigger firing, or an adjudicator
- CS-800 - A hand-back resolves a SPELLING only - TRIGGER: the vocabulary split into callables and values is ruled (D89, D76) - Rev: the trigger firing, or an adjudicator
- CS-802 - A store whose attribute NAME is not a literal is not read - TRIGGER: a store-versus-read distinction not keyed on callee names (D89, D76) - Rev: the trigger firing, or an adjudicator
- CS-803 - A closure built by a nested `def` is not read as serving what it closes over - TRIGGER: CS-807 closed, plus a measured nested-def factory serving a locator (D89, D102) - Rev: the trigger firing, or an adjudicator
- CS-804 - The cross-module EXPORT SET carries only names a sibling's functions CALL - TRIGGER: a declaration-channel contract ruling (D89, D102); CS-801 (A `__getattr__` serving a locator is closed only at MODULE scope and only in the SAME file) is FOLDED into this one line (D88): one line, one trigger, and it reopens only with this row - Rev: the trigger firing, or an adjudicator
- CS-825 - `UInt32Property`'s byte order is recorded as inseparable by any oracle - TRIGGER: CLAUDE.md section 7 (product before process) - the row is promoted when it starts to block a product item or turns a suite red; it reopens when CS-826 reopens or a save pair separates `UInt32Property` byte order; ORDER: CS-826 is taken first and the two never run in parallel (IC-CS-825, D-P4-43) - Rev: the trigger firing, or an adjudicator
- CS-826 - `IntProperty` and `FloatProperty` carry `anchored_not_unique`, not a settlement - TRIGGER: the library gains a save pair whose changed `IntProperty` or `FloatProperty` value is large at both ends, or CS-825 closes and hands over its route-(b) pattern (D76, IC-CS-825) - Rev: the trigger firing, or an adjudicator
- CS-846 - a control whose body becomes an early return stays green - TRIGGER: a real gutted control found shipping, with the conftest collection-hook route recorded as the route to take on reopen (D103, D76, IC-CS-846); the 1-of-20 silent-gutting residual is recorded (silent guttings went from 8 of 20 to 1 of 20); the partial work already landed is `tests/liveness.py` and `tests/test_liveness.py`; the leaf section is in `docs/history_notes.md` under CS-846, whose heading 'REFUTED AGAIN, THEN SUBSTANTIALLY REPAIRED' records the repair; RESUME POINTER: no unlanded CS-846 work was found (D103, read back 2026-11-19, counts only, every ref kept and none deleted): across refs/heads, refs/backup, refs/preserve, refs/wip and refs/archive, 5 commits touching the two liveness files have no patch-equivalent on main, and classified by content none is CS-846 work still to land - Slice F has all but 8 of its 2429 added lines present at the base, CS-900 all 136 of its, Slice D (the first version Slice F superseded) 949 of 1066, and the other two belong to other items (the CS-1358 tree_population branch and the CS-1289 kit adoption); of the 11 commits with CS-846 in the subject on those refs and not on main, 2 are those Slices, 4 code commits are pre-rewrite twins of main commits (equal path-limited or whole patch-id), and 5 are merge or documentation commits carrying no code of the item - Rev: the trigger firing, or an adjudicator
- CS-942 - the watcher runs only at `SessionStart`, which fires ONCE, so a note arriving mid-session is invisible until the next start - TRIGGER: a mid-session note the loop tick did not surface; NOT A COMPLETION: superseded by the loop-tick inbox handling (FLEET item 14a), and the tracked `.claude/settings.json` route stays refused (CS-952, CS-1101) (D91, D102, D78, D92, IC-CS-942) - Rev: the trigger firing, or an adjudicator
- CS-947 - CAVEMAN ULTRA is ADOPTED and needs an adjudicated grant against the frozen `.claude/settings.json` plus a stated interaction with `CLAUDE.md` 2.3 - TRIGGER: the operator asks for hook enforcement of the dialect; this is a CUT, NOT a close - the acceptance (the hook proven firing) is not met, and D76 rules no amended-acceptance close, which is heavier than a cut that can be reversed (D76, IC-CS-947) - Rev: the trigger firing, or an adjudicator
- CS-948 - CS owes a reciprocal verbatim payload and has no manifest producer, and an unscrubbed outbound payload is unrecoverable once sent - TRIGGER: a sibling asks for a specific named file; no verbatim payload is owed (operator ruling 2026-09-07) (D76) - Rev: the trigger firing, or an adjudicator
- CS-951 - nobody watches their own OUTBOUND withdrawals, so a drop this repo pulls from a sibling's inbox is invisible to every watcher on the channel including this one - TRIGGER: a delivery record says reached and a later send or MAIN note shows the copy missing or altered; the reconciler scope is ruled as a presence and digest read of own-delivered paths only (D73, D92 class 3) - Rev: the trigger firing, or an adjudicator
- CS-972 - `.githooks/pre-push` grades the WORKING TREE while git ships the COMMIT - TRIGGER: CLAUDE.md section 7 (product before process) is the whole reopen trigger - the row is promoted when it starts to block a product item or turns a suite red; any reopen goes to a distinct adjudicator on a concrete diff, who rules whether the UNSPENT 2026-09-11 grant covers it (the grant is recorded as unspent, not expired); workaround meanwhile: never stage, edit or land in the main tree while a pre-push runs (D78, D92, D-P4-44) - Rev: the trigger firing, or an adjudicator
- CS-1012 - tier 1's unit step cost 133 seconds more after CS-1009 than before it and the duration gate is now marginal rather than comfortable: the step went 316.16s over 5719 tests to 449.16s over 5740, the job total ran 493s against a 480s CEILING and a 420s budget, and a re-run of the IDENTICAL commit came in at 470s - AND THAT 20s FIGURE IS MEASURED FALSE, session 95: two same-tree rerun pairs read 222s and 23s apart, so the runner pool is TWO-CLASS rather than continuously noisy, and the repo's own feasibility arithmetic run on those numbers returns an EMPTY window - wall-clock gating is INFEASIBLE at this lane length rather than mis-tuned, which is a different item and it is CS-1060 - but the growth is NOT attributed and that is the finding rather than a caveat: it is spread evenly across tree-walking sweeps that have nothing to do with the change, `test_locals_rendering` 17.9s to 26.1s, the mypy-gate oracle 16.7s to 25.6s, `test_liveness` 15.8s to 24.6s, `test_toolpath` 8.6s to 11.9s, roughly plus 45 pct each, while the delta added about 85 KB to a multi-megabyte tree and the same suites measured LOCALLY at base and at head differ by under 12s in the noise - the WHOLE suite on this box is FLAT across the same delta - 411.54s at the base commit, 404.19s at the merged tip, both through the pre-push hook - so the 133s exists only on the runner and the first hypothesis to test is the environment rather than the tree, and CS-1009's own arms are 4.2s locally for the whole file and none reaches the CI slowest-15 - TRIGGER: a tier1 red whose only failing step is 'Duration against the budget' on a tree whose parent was green (D76) - Rev: the trigger firing, or an adjudicator
- CS-1122 - our own Python renderer from a hand-authored architecture IR to a static SVG/HTML module diagram, the re-implementation the CS-1098 decline in `docs/LEDGER.md` filed in place of adopting archify - TRIGGER: CLAUDE.md section 7 (product before process) is the whole reopen trigger - the row is promoted only when it starts to block a product item or turns a suite red (D76, D-P4-45) - Rev: the trigger firing, or an adjudicator
- CS-1134 - the tier 1 jitter figure can UNDERSTATE by two routes the CS-917 verifier found after the candidate was frozen - TRIGGER: the next refresh of the tier 1 readings record, or the first duplicate job-and-run-id pair in it (D76, IC-CS-1139); tier 1, cut on a counts-only re-measure read back in wave 0 - Rev: the trigger firing, or an adjudicator
- CS-1138 - a survives-next-reading verdict reads `survived` on a pair whose basis is `unproven` - TRIGGER: a second reading of any bound metric is recorded in `tools/measurements.json` (D76, IC-CS-1138); tier 1, cut on a counts-only re-measure read back in wave 0 - Rev: the trigger firing, or an adjudicator
- CS-1139 - a measurement reading's `commit` is regex-checked and never resolved, so a fabricated reading grades clean - TRIGGER: the next reading appended to `tools/measurements.json`, together with CS-1138 (D76, IC-CS-1139); tier 1, cut on a counts-only re-measure read back in wave 0 - Rev: the trigger firing, or an adjudicator
- CS-1140 - every tier 1 reading carries an unresolved worker count, so CS-917's figure can never reach a `comparable` basis - TRIGGER: a second tier 1 reading, with the worker count emitted in that run (D76, IC-CS-1138) - Rev: the trigger firing, or an adjudicator
- CS-1143 - the citation site identity derives a markdown heading chain from files that have no headings - TRIGGER: the first disposition entry on a non-markdown carrier, or a live heading chain measured corrupted by a fenced hash (D76) - Rev: the trigger firing, or an adjudicator
- CS-1144 - `docs/LEDGER.md` cites `.github/workflows/tier1.yml` by a line the workflow has since grown past, and the carrier is append-only - TRIGGER: the pinned landing moves again (its digest reddens), then rule the route; D91's ROUTE on reopen: a process row of class 2 (last, lane-eligible after the product rows of its wave) or it stays in BACKLOG, with no `.claude/settings.json` edit in any branch (D91, D76); tier 1, cut on a counts-only re-measure read back in wave 0 - Rev: the trigger firing, or an adjudicator
- CS-1061 - the map underlay has no subject in the code: `mFogOfWarRawData` was proved structurally in a 2026-09-13 probe to be a 1024 by 1024 byte square - TRIGGER: the operator asks for a discovered-only siting list or an explored-area underlay, or a D1 card is shown to mislead because it lists undiscovered nodes (D48, IC-CS-1047); the seam is pre-ruled and the whole item moved - Rev: the trigger firing, or an adjudicator
- CS-1242 - an extraction census: counts per category, a zero-tolerance missing-field audit, docs-versus-save agreement - TRIGGER: a missing required field reddens a build (D76); clause one of its acceptance may already be met at HEAD, since the version pin's census is generated by `clockspeed/data/version.py::build_pin` and compared against the live install by `tools/drift_guard.py` guard (h) - check that before taking the row - Rev: the trigger firing, or an adjudicator
- CS-1407 - the CS-914 residuals: a mid-write failure in `clockspeed/save/workdir.py` is still reported as a source failure (documented in its Raises section), and `clockspeed/data/assets.py::write_index` stages through the same shared fixed temp name CS-914 removed from the work copy and the pin write - TRIGGER: a concurrent asset-index write, or a mid-write failure misreported as an unreadable save, is observed (filed on the CS-914 close) - Rev: the trigger firing, or an adjudicator

## Session 159 plan - conditional rows, filed 2026-11-25 under product before process

- Opt-in overlay hotkey - TRIGGER: G6 reads positive in the R-overlay-1 record of U-010 40 and the overlay build row has landed
- BACKLOG row: widen the pre-commit publisher list - TRIGGER: a forced add of a publisher file is seen, or the gate file is opened for another granted reason
- BACKLOG row: capability-name sweeps over shell and core - TRIGGER: a proposed native shell dependency or a ctypes module outside the pinned sets
- Overlay flag, preferences and degrade ladder (pure module) - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Overlay glance document and its accessibility contract - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Overlay game-free test bed - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Overlay window mode behind the flag and the bind - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Game-window probe and bind-failure degrade - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Overlay bounds and foreground tracker - TRIGGER: gate OV opens (D123: D104's five rows CS-962 30-32, CS-1251 10-11, CS-1252 7-11, CS-1260 7-8 and CS-1401 1 closed in docs/LEDGER.md, plus the R-overlay-1 readings of U-010 40 and the overlay ADR U-003 36, 1 part(s) not scheduled); the shown-window readings need the operator act of ask D110, without which gate OV stays shut
- Overlay click-through toggle (arrange mode), conditional - TRIGGER: the operator asks to drag AND G7 reads clean AND a fresh adjudication
- BACKLOG row: supply direction on the player path - TRIGGER: a save-derived or shipped-asset per-node extraction source exists
- BACKLOG row: measure the 12-candidate trim - TRIGGER: R-feat-theorycraft-1 lands (merged into CS-1257 by D105, 29-30, 6 part(s) not scheduled): a standing statement makes the reading repeatable
- Ranking v2: kind before effort, conditional on a measurement - TRIGGER: the one-off measurement after CS-1401 1 and the production, transport and siting families land finds a counter-case
- Notice baseline kept across a restart - TRIGGER: R-feat-notices-4 and -5 have landed and a need for a 'since you last played' baseline is recorded; then an adjudicator-written ADR and its own schema bump
- Map markers as a later node-label carrier - TRIGGER: CS-829 57-62 closed and the CS-1048 3-42 store shipped
- Bench inputs from the world: served defaults and name pickers - part 3 of 5 - TRIGGER: a Console route is placed on a player view (Play, Plan or Map)
- Bench inputs from the world: served defaults and name pickers - part 4 of 5 - TRIGGER: a Console route is placed on a player view (Play, Plan or Map)
- Bench inputs from the world: served defaults and name pickers - part 5 of 5 - TRIGGER: a Console route is placed on a player view (Play, Plan or Map)
- BACKLOG row: local real-Electron smoke run - TRIGGER: a product item's acceptance is rewritten so that a scripted run is its grader, or the batched operator observation pass proves too slow to keep the shell items moving
- BACKLOG row: spell the palette once with light-dark() - TRIGGER: the overlay document is created (U-013, itself in the overlay-build row)
- Per-start token - TRIGGER: a second Windows account uses this PC, or a release artifact is published for use on another machine
- BACKLOG filing slice: supply-chain and packaging rows - TRIGGER: each row carries its own ruled trigger: D23 (a second runtime-below-pin read is recorded, or the checkout launch is still the daily path after the packaging item closes); D21 (a release link is announced outside the repository, or a SmartScreen block is reported)
- Shared panel kit (kit.js) - TRIGGER: a scheduled product row must change one shared dom or bench helper in three or more panel files
- Optional providers package split - TRIGGER: the per-wave collision matrix shows the providers.py lane is that wave's critical path by more than one slice
- BACKLOG row: layer-edge matrix and a whole-package import gate - TRIGGER: the first D1 to D3 rule family, or CS-1046 23-25 bodies landing
- Correct docs/ARCHITECTURE.md drift - TRIGGER: a product row that edits a drifted section of docs/ARCHITECTURE.md enters a wave; Rev: the trigger firing, or an adjudicator
- Minimum timing counters - TRIGGER: a performance row that reads a timing counter (U-121.1 56 or U-122 57) enters a wave; Rev: the trigger firing, or an adjudicator
- BACKLOG row: own-process memory reading - TRIGGER: a measured RAM complaint, or a budget item that needs a standing RAM reading
- BACKLOG row: live /api/diagnostics route - TRIGGER: a diagnostics view is ruled in
- Below-normal priority for suites, pushes and lane drivers - TRIGGER: a measured suite-caused stall during play (outcome: one runbook sentence, no new item)
- BACKLOG row: second lane name - TRIGGER: a gap in which the single lane exhausted its scope before the next session, with free RAM above the kit's floor and the run count under the cap; reversed by the operator's own words or a MAIN order
- Kit runbook text (CS-1231 remaining clause) - TRIGGER: a MAIN kit after v32 lands and CS-1231 unblocks (the runbook text is that row's remaining clause); Rev: the trigger firing, or an adjudicator

## Session 163 residuals - filed 2026-11-25 under product before process

- CS-1441 - CITATION.cff line 36 names only the studio, not the publisher, unlike README.md since CS-1410 - TRIGGER: the next edit to CITATION.cff, or a README-adjacent row that touches the disclaimer wording (an adversary note on the CS-1410 close, outside its acceptance and write list) - Rev: the trigger firing, or an adjudicator

## Session 164 residuals - filed 2026-11-28 under product before process

- ruff_command() in tools/precommit_gate.py should prefer the pinned venv ruff over the first ruff on PATH (a system ruff outside the pin turned the precommit-gate tests red with no code broken, the CS-1447 gate ruling) - TRIGGER: a frozen-file grant for tools/precommit_gate.py, or a second env-only red from the same cause - Rev: the trigger firing, or an adjudicator
- The CS-1448 sibling fixed-budget rename retries - `clockspeed/advisor/ledger.py::_rename_with_retry`, the rename loop in `clockspeed/data/assets.py::write_index` and the deadline loop in `clockspeed/data/version.py::write_pin` - each gives up when a hold on its one fixed destination outlasts a short budget, the shape CS-1448 fixed in `clockspeed/save/workdir.py` - TRIGGER: re-check if ever multi-threaded (a second thread or request path writes the same destination), or a rename failure from one of them in a gated run - Rev: the trigger firing, or an adjudicator
- validate_scope in ops/loop accepts an empty scope (its loop is per member, so an empty `items` returns no fault and an empty queue); only the live arm `test_the_declared_scopes_all_validate_against_the_live_roadmap` and the CS-1417 helper's BAD_ITEM_COUNT catch it (the CS-1417 close residual; clause 8 barred an ops/loop edit) - TRIGGER: the next ops/loop edit touching validate_scope, or a lane started on an empty scope - Rev: the trigger firing, or an adjudicator
- Two gap scopes listing the same item pass the CS-1417 helper `gap_scope_faults` in `tests/ops/test_lane_scope.py` (it faults a second scope on one wave, not one item in two scopes) - TRIGGER: a gap declaration naming an item another gap scope already holds, or the next edit to that helper - Rev: the trigger firing, or an adjudicator
- CS-887 has no gap to run in and needs rerouting: its lane row W1-L01 fails CS-1417 clause 3 (its write-list shares clockspeed/surface/server.py and tests/surface/test_server.py with W2-G1-S4 and W1-G3-S1), so no gap-w1 can hold it - TRIGGER: the WAVE W1 END record or the next re-pack, whichever comes first - Rev: the trigger firing, or an adjudicator
- CS-603 and CS-613 are BUILD-MAIN rows sitting on annex lane rows (W13 and W36, Lane scope cell "lane gap"), so no gap scope may take them (the CS-1417 close residual) - TRIGGER: the W13 entry or the next re-pack, whichever comes first - Rev: the trigger firing, or an adjudicator
- 14 annex lane rows rely on the CS-1417 clause 4 exemptions (not dispatchable yet, or an interactive group slot), so every gap declaration must re-run the clause 4 order check and read `order faults 0` before the scope lands - TRIGGER: each gap-scope declaration - Rev: the trigger firing, or an adjudicator
- No owner is named yet for declaring a gap scope at each wave's landing (CS-1417 clause 1 says no later than that wave's landing, and names no writer) - TRIGGER: the first wave landing that holds a BUILD-LANE row passing clause 3 - Rev: the trigger firing, or an adjudicator

## Session 159 residuals - filed 2026-11-29 under product before process

- D2 vehicle model (train, truck and drone): a round-trip throughput for train, truck and drone, its model in `clockspeed/solve/` - TRIGGER: the shipped docs export (b) travel speed for train and truck; (b) travel speed and (c) load and unload time or rate for drone. The spike: `docs/item_notes/phase5.md`, the D2 section, stage 0.

## Session 160 residuals - filed 2026-11-29 under product before process

- F1: Quantity.__add__ takes a subclass as left operand and copy/pickle restore skips __post_init__ (CS-1248.1 residual) - TRIGGER: next CS-1248 part editing solve/quantity.py, or a Quantity subclass or pickled Quantity reaching the solve path - Rev: trigger or adjudicator
- F2: the dev-world pin reader in `clockspeed/save/world.py` accepts a duplicate JSON key (the last one wins), and no test covers its too-large pin reason (the CS-913.1 residuals) - TRIGGER: CS-913 leaves GATED, or the next edit to the pin reader - Rev: trigger or adjudicator

## Session 162 residuals - filed 2026-11-29 under product before process

- F3: ids the session 159 plan cut from the build set still carry ROADMAP.md lines (CS-401, CS-447 and others; the session 162 /done record in `docs/LEDGER.md`), and no relocation batch owns their move - TRIGGER: the next ROADMAP.md re-pack or relocation batch, or a lane scope that takes one - Rev: trigger or adjudicator

## Session 165 residuals - filed 2026-11-30 under product before process

- Suite launchers that omit .venv/Scripts on PATH and CLOCKSPEED_PYTHON pick up system ruff 0.17.3 (outside the pin) and fail 7 tests; tests/conftest.py could default both for the session - TRIGGER: a red suite traced to launch env - Rev: trigger or adjudicator
- The kit git lock (`ops/fleet_kit/fleet_gitlock.py`) refuses `git cherry-pick`, so the session 165 done.md landing ran ten bare cherry-picks with no other agent live; the kit fix is MAIN's (FLEET item 11), a candidate kit note, not urgent - TRIGGER: the next batched ANSWER to MAIN, or a cherry-pick that races a live agent - Rev: trigger or adjudicator
- The claims hook and the suite gate nearly deadlocked in session 165: a builder held the `docs/LEDGER.md` claim while its census queued, and another builder with uncommitted edits waited on that file (the gate refuses while a live agent holds uncommitted edits); briefs now order non-shared files committed before waiting on a held file - TRIGGER: a gate refusal or a wait naming another live agent's edits - Rev: trigger or adjudicator
