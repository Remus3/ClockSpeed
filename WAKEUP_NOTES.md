# Wakeup notes

**Section status: LIVE.** A dated heading in this file records provenance - when the
text was filed, moved or measured - and never that the section itself is historical.

**The last two to three sessions at full fidelity, newest first. Nothing older.** When a
fourth session lands, the oldest entry is moved to `docs/history_notes.md` - relocated,
never deleted.

This file is read at session start, alongside `CLAUDE.md`, the memory index, `ROADMAP.md`
and `docs/ARCHITECTURE.md`. It is refreshed by the `/done` ritual at the end of every
session, not written incrementally during one.

It holds what a fresh session cannot recover from the code and the git log: what was
actually in flight, what was tried and abandoned, and what the very next action is. It
does not hold per-item completion records - those are ledger entries and belong in
`docs/LEDGER.md`.

## Entry format

```
## Session <n> - <YYYY-MM-DD> - <one-line focus>

- Shipped: item IDs closed this session. Detail in docs/LEDGER.md, not here.
- In flight: what was left mid-work, where it stands, and what it is blocked behind.
- Decisions: ADRs recorded this session, by id. Detail in docs/adr/.
- Surprises: anything that contradicted a spec, and which file was updated as a result.
- Failed paths: what was tried and abandoned, and why - so it is not retried next session.
- Next action: the single first thing the next session does.
```

Keep every entry to that shape. If an item needs a paragraph, it needs its own file and
the line becomes a pointer.

---
## Session 165 - 2026-11-30 - WAVE W1 ended; CS-1418, CS-1419, CS-1449 and CS-1450 closed; done.md gained the held push, the verdict stop and the plan burn-down

- Shipped: CS-1418 (U-152, the one batched operator ask) and CS-1419 (U-151.2 with U-157: the hand-off names the current kit, the highest id, every order and sent note) closed on a distinct final grader's CLOSE; CS-1449 (MAIN W48 CS-1: 47 no-unique-patch branches archived under refs/archive/s165/, read back and compare-and-deleted; 50 of the 97 baseline still unmerged) and CS-1450 (W48 CS-2: done.md holds the push of a /done that starts under 12 hours after the last pushed one, on the same local date) closed. Landed and not closed: CS-1451 (W48 CS-3, the verdict pass before the ritual's first commit) and CS-1452 (W48 CS-4, the PLAN BURN-DOWN line, 17 of 501 in this hand-off). Also landed: the WAVE W1 END record and its correction, U-046's NO-GO for train, truck and drone in CS-1427's leaf, CS-1295's S1 fold table, CS-1437 clause 14 corrected, and rulings on CS-1409 clauses 6, 7, 9, 10 and 11 and CS-1412 clauses 3 and 8. The ANSWER to MAIN ORDER 1512 and W48 reached 1 of 1. Detail in docs/LEDGER.md.
- In flight: nothing dirty in the main tree. CS-1358's rebase sits on branch cs-1358-rebased in a locked worktree; its gated whole suite went red on 7 launch-environment failures (a system ruff outside the pin), not code, and is re-run with the venv first on PATH. CS-1295's next slice is S3, the review-only driver, one headless run through the kit spawn helper. W2 is session 166's wave (its plan: the sidecar Scratch folder s165/w2); its entry owes the ADR 0028 reservation for CS-1243.4, the W2-F01 filing with the D3 doc-slice row, and the CS-1204 thaw read-back. CS-1366's close read is on or after 2026-12-05 15:43:49 local; CS-1334 waits on host RAM (22.6 GB free at this /done).
- Decisions: no ADR. Distinct-adjudicator rulings, each in its LEDGER record: CS-1418 clause 8 amended; CS-1409 clauses 6, 7, 9, 10 and 11 and the W2 move of CS-1439 parts 1 and 2; CS-1412 clause 3's dir-stem exemption, clause 8 CLEAR, clauses 5 and 6 OPEN BY RULING; the NEVER git branch -D fence read as archive, read back, then compare-and-delete (CS-1449); CS-1437 clause 14; MAIN ORDER 1512 taken for an attended session.
- Surprises: the CS-1414 standing lines had dropped out of the hand-off's brief rules block, so W1's four briefs carried 0 of 4; this /done restores both. The kit git lock refuses git cherry-pick, so the ten done.md cherry-picks ran bare. A builder holding the ledger's claim while its census queued nearly deadlocked against a builder waiting on that file. No spike contradicted BOOTSTRAP.md.
- Failed paths: a suite launched without the venv first on PATH (7 reds from a system ruff); a builder waiting on a held file while holding uncommitted edits of its own.
- Next action: read the remote ref against this HEAD by full SHA, CI for that SHA and this ritual's timing record; then the distinct read-only dry-resume check (CS-1413 clause 6) and the W2 entry.

## Session 164 - 2026-11-28 - wave 1 group 1 merger track: kit v33 adopted, CS-1448, CS-1415 and CS-1417 closed, U-151.2, U-157 and U-152 applied by the /done

- Shipped: CS-1447 (fleet kit v33 adopted, with G3-FIX item 1 steps a to d on branch protection), CS-1448 (copy_for_read survives a held shared copy name), CS-1415 (the SR track column of the wave annex) and CS-1417 (the lane between sessions: gap scopes graded against the annex, and OPERATIONS 10.8's launch, entry and fast-forward rule) closed. Landed and not closed: CS-1419 part 2 (U-151.2) with its U-157 clauses, and CS-1418 (U-152, the one batched operator ask), applied by this /done. BACKLOG gained the precommit ruff-pin line, the CS-1448 sibling retries, six CS-1417 residuals and the decided NOT ADDED dependabot.yml sentence. Detail in docs/LEDGER.md.
- In flight: nothing dirty. CS-1413 and CS-1366 were ruled NOT CLOSED: CS-1413 waits on the WAVE W1 END record and a re-grade; CS-1366's window restarted at the CS-1448 push, so its earliest close read is 2026-12-05 15:43:49 local. CS-1231 read NOT MET at kit v33 and stays on HOLD. G3-FIX item 1 step e rides this /done's push, the first since protection changed, and is read at the next session's first act. CS-1334 waits on host RAM only (20.1 GB free at this /done). Next on the track: the distinct grades of CS-1419 and CS-1418, U-046 into CS-1427, then the WAVE W1 END record; then W2.
- Decisions: no ADR. Distinct-adjudicator rulings on CS-1413, CS-1366, CS-1231 (the v33 commit not split), CS-1415-FILL, CS-1415 CLOSE, the CS-1417 clause 1, 3 and 4 amendment and CS-1417 CLOSE, each in its LEDGER record and fenced in the hand-off's SESSION 164 line.
- Surprises: kit v33's first adoption was refused on reds a system ruff outside the pin produced; a venv-first PATH cured them. CS-1417's new arms passed their own tests but failed the bare mypy gate in this /done's step 1; two annotations fixed it before the push. Progress scripts in the shared scratchpad must have unique, task-named names: a generic prog.py clobbered two progress files this session. The 11-27 23:00 ANSWER is in the delivery record with no outbox copy, and the outbound cap log has no 04:47 row. No spike contradicted BOOTSTRAP.md.
- Failed paths: a kit adoption graded with the machine-global ruff first on PATH; a generic progress-script name in shared scratch; a test-only unit closed without a bare mypy run.
- Next action: read the remote ref against this HEAD by full SHA, CI for that SHA, G3-FIX step e and this ritual's timing record; then the distinct grades of CS-1419 and CS-1418.

## Session 163 - 2026-11-25 - wave 1 group 1: CS-1410 and CS-1261 closed, CS-454.1, CS-1411 and CS-1414 landed, CS-1413's stanza written by the /done, the serial track halted at CS-1415

- Shipped: CS-1410 (the README disclaimer names the studio and the publisher and ends with one trademark sentence) and CS-1261 (local API hardening: loopback by construction, no query-string or header token, a closed set of logged refusal causes, a per-mint random cert subject) closed. Landed and not closed: CS-454.1 (a part of CS-454: the four remaining account-directory redaction defects), CS-1411 (OPERATIONS 10.8, the wave runbook), CS-1414 (the landing stamps paragraph and one New files spelling in the annex) and CS-1413 (the WAVE STATE stanza and its rule line, written into the hand-off by this /done). CS-1441 filed in BACKLOG. Detail in docs/LEDGER.md.
- In flight: nothing dirty. CS-1415 stopped at its clause 7 CHECK with nothing written: three fill rows precede ready product rows in the filed annex, so session 164 first re-places those rows by a ruled unit-step and then resumes CS-1415. CS-1417, CS-1419 part 2 with U-157 and CS-1418 wait behind it on the serial track. CS-1413's binding dry-resume read (S4) and its close adjudication open session 164. CS-1366's read is on or after 2026-11-26 15:29 local; CS-1334 still waits on host RAM (22.0 GB free at this /done) and CS-1418. The queue stop file this session placed was removed at this /done.
- Decisions: ADR 0027 (CS-1261), accepted. Seven adjudicator rulings, S163-R1 to R7, and CS-1413's gap rulings G1 to G19, each fenced in the hand-off's decision block.
- Surprises: the first push was blocked by the SHA citation gate reading a joined RFC 2253 literal in a test file as a SHA; splitting the literal fixed it. CS-454.1's code change moved four pinned locate.py lines and reddened the line-pin citation arms until a pin repair landed. Session 162's CS-1412 adversary processes were still running, one a runaway, and were killed by ruling. The worktree reap deleted CS-1415's builder branch, merged by ancestry, and this /done restored it at the same tip. A targeted test of verify_env failed with the .venv interpreter not first on PATH and passed alone with it first. No spike contradicted BOOTSTRAP.md.
- Failed paths: CS-1415's clause 7 against the filed annex as packed; landing a code change without re-running the line-pin citation tests; a hex-shaped literal joined to letters in a tracked test file.
- Next action: read the remote ref against this HEAD by full SHA, CI for that SHA and this ritual's timing record; then CS-1413's S4 read beside the read-only planner of the CS-1415 fill-row re-placement.
