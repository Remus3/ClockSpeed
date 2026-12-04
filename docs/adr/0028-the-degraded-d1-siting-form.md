# 0028 - The degraded D1 siting form: every unreferenced node, one HUB, three distance bands, contents unknown

## Status

`accepted` - 2026-12-04

Written under CS-1243.4, the spec-amendment slice that opens CS-1243. It records a design
taken in planning session 159, and every reason it relies on is stated in this file. It was
accepted by a distinct adjudicator's ruling on this file, recorded in the message of the
commit that adds it. Nothing is cut (see the Floor paragraph), so no operator ADR is
sought. This ADR records the decision and its fence. It holds no
measurement, because none was taken for it: the band edges below are policy, not a result.

## Context

**Domain D1 has no code, and it is Settled in v1.** `CLAUDE.md` section 7 says all four
advice domains ship in v1 and fences cutting one. Nothing today answers "which node next".
`BOOTSTRAP.md` section 5.3 describes D1 as an ordered list by purity, distance to the
player's chosen hub, extractor tier, logistics unlocks and the target milestone.

**The inputs that sentence names are mostly absent, and that is measured, not assumed.**
Node positions are in the save (ADR 0003). Node resource type and purity are not: they are
level-asset defaults and a save stores only deltas (ADR 0003, and ADR 0019 closed purity by
declaration). The shipped-asset route that would supply them needs a third-party parsing
library through the licence gate, and is gated as CS-G01 in `docs/GATED.md` (ADR 0020 maps
where each requirement is recoverable). So "then yield" has no honest source today.

**`BOOTSTRAP.md` section 8.3 step 4 named a degraded form that cannot be built either.** It
said D1 ships restricted to nodes the player has already discovered. The save carries no
discovered-node record: the fog-of-war array was proved structurally to be a square byte
grid with no consumer, and the item that would register it is CS-1061, a `BACKLOG.md` row
with its own trigger. A "discovered" filter therefore has no source, and a list restricted by
a guess would be quiet partial coverage dressed as a measurement, which non-negotiable 7
forbids.

**Holding the card was the alternative, and it lost.** Waiting for a discovered filter, or
for CS-G01, leaves a Settled v1 domain with no card at all, while the map already serves
every node (`clockspeed/surface/api/map.py`). Counting without a card lost for the same
reason. A card that is honest about what it does not know costs less than no card.

**A hub anchor needs a rule, not a preference.** The advice needs one point to measure from.
"The player's chosen hub" has no field in the save. The HUB building (the placement class
`Build_TradingPost_C`, already on the allowlist in `clockspeed/audit/placement.py`) is the
one landmark chosen for it, and "exactly one" is enforced by the rule, never assumed. A fallback across landmarks if there is no hub
was rejected: it is a guess, and a distance from the origin is the worst guess.

**A bearing word is a second unverified claim.** The panel's north-is-minus-y reading is
unmeasured: no save-to-save position change has fixed its sign. A wrong compass direction is silently wrong advice.

## Decision

**1. D1 ships degraded, and says so on the card.** One advice card, domain key `siting`
(a new domain key beside power, plan and production, so the card takes its own interleave
turn and no domain is cut), rule `siting.next_node`, one `Recommendation` per rule. It names the nearest node no
extractor references: its distance from the hub, its height difference, and "contents
unknown". Tier 2 says how many such nodes sit in the nearest band, that node contents are
not in the save, and that the list may include nodes the player has not found. Tier 3 is
generated from the trace and lists every band (non-negotiable 8). The full version, which
orders by yield and purity, stays filed as the gated item CS-G01. This is D1 shipped in v1:
nothing is cut, and section 8.3 step 4 already ships D1 degraded with the full version gated.

**2. The population is every node no extractor references.** The siting model publishes the
token `every-unreferenced-node`. Deposits are excluded and counted. Nodes behind an unlock gate are excluded until the unlock flag is set, and counted.
Extractor-referenced nodes are excluded and counted. Each non-candidate is counted once, by
the first class that holds, in that order: deposit, gated, referenced. This departs from
step 4's "nodes the player has already discovered", and the departure is the point of this
ADR: the population is wider than that wording and the card says so.

**3. The anchor is exactly one HUB placement.** The HUB class is one named constant in the
siting audit module. Zero or two placements mean no card, and a trace step of kind
`input-missing` recording why, never a distance from the origin and never a fallback. The
class-to-display-name mapping is confirmed by the CS-1243.1 builder from the registry's own
display name and is never authored. That confirmation is owed there, is not made here, and
if the name does not read as the hub the build stops and goes to an adjudicator.

**4. A player-chosen hub is the later form.** The fixed HUB class departs from "the
player's chosen hub" in `BOOTSTRAP.md` section 5.3. That sentence is NOT rewritten, because it
still describes the full form; section 5.3 gains one sentence pointing here for the HUB anchor. The
chosen hub arrives with the second anchor (U-047), which keeps the HUB as the primary one.

**5. Three distance bands, three named edges.** Band edges are policy constants in the
siting audit module: 250 m, 750 m and 2000 m, giving the tokens `near`, `mid`, `far` and
`beyond`. A distance is compared as `distance_sq <= (edge * 100) ** 2` on exact Fractions
from the save's centimetre positions, so a distance exactly on an edge is inside the nearer
band. Whole metres come from an integer square root. There is no float, no `math.sqrt` and no
`round` in the module, asserted by an AST test. Candidates rank by band, then exact
`distance_sq`, then node order. The edges are listed in tier 3. There is no config file and
no edge derived from the world, because either would make two runs on one world able to
disagree.

**6. The marker-join rule is recorded now and binds only if markers are ever built.** If
in-game map markers ever become a node-label carrier, a marker joins a node only when
exactly one claimable node lies within a stated radius of it and none within twice that
radius. Otherwise the marker is flagged, skipped and counted. The radius is one policy
constant in the audit module and is shown in tier 3. Markers themselves are a `BACKLOG.md`
item with the trigger "CS-829 closed and the CS-1048 store shipped".

**7. No server-rendered raster.** A headless top-down map rendered on the server is no-go.
ADR 0019 already ships a schematic ground plane drawn from save-exact placements and no
underlay raster, the card needs no image, and a raster would add a rendering dependency and a
second map to keep truthful. No spike was run and no timing is recorded: the no-go rests on
there being no consumer, which is exactly what reverses it.

**8. The discovered-only filter is one function away, and it is not built.** The model
publishes `region_gating_available False` and `discovered_filter_available False`, so a
reader can see the two things it does not do. If a source for discovery is registered,
the population narrows through ONE filter function and nothing else in the card changes.

**9. No bearing word.** `bearing_available` stays False and no compass word appears on any
tier until the sign of a position change has been measured and recorded in
`docs/LEDGER.md`. The card shows distance and height only.

**10. The shipped gate table is empty.** No source pairs a node class with the unlock that
gates it, and none may be lifted from a wiki or community dataset (`CLAUDE.md` section 7).
The mechanism ships and is tested against an invented pair; the real table holds no rows
until a sanctioned source names one.

**11. Pointer to ADR 0019.** The label half of CS-1048 (a node an extractor references is
labelled from that extractor's single output item, as inferred and never measured) is an
adjudicated amendment to ADR 0019 decision 3 that CS-1048.6 writes, after this slice's audit
module exists. This ADR neither makes that amendment nor depends on it.

**Text this decision owes `BOOTSTRAP.md`.** Section 8.3 step 4 becomes: "If both paths stall,
D1 ships degraded - siting advice over every node no extractor references in the save,
contents stated unknown, the card saying the list may include nodes the player has not found
(ADR 0028) - and the full version stays filed as the gated item CS-G01. **Say so loudly
rather than shipping quiet partial coverage.**" The doc slice W2-G3-S3 lands it.

## Consequences

**Easier.** D1 has a card, so a Settled v1 domain is no longer empty. The card is exact,
deterministic and reproducible from one save, and it says what it does not know. One ranking
function serves the card and the map pick, so the two cannot name different nodes.

**Harder.** The list may include nodes the player has not found and nodes already mined by
an extractor the join could not see. The card says both, and one more clause when no
extractor reference joined any node. With no hub, or two hubs, there is no D1 card on that
world, by design.

**Foreclosed.** A distance from the origin, a fallback anchor, a bearing word, any node
resource or purity word without a label source, and any row in the gate table taken from a
wiki. Ranking by yield or purity stays out until a sanctioned source exists.

**Do not re-pitch**, each with what reverses it:
- Holding the card until a discovered filter exists. Reversed by: CS-1061's trigger firing and
  its registration proof passing, which narrows the population through the one filter
  function.
- Restoring "then yield". Reversed by: a sanctioned source for node contents, meaning CS-G01
  cleared through the `CONVENTIONS.md` section 14 licence gate, plus an operator ADR if it
  would cut a Settled line.
- A hub preference order, or any fallback anchor. Reversed by: a save field that names the
  player's chosen hub.
- A server-rendered raster. Reversed by: a consumer that needs one, with a spike that records
  its time on the synthetic map fixture.
- A bearing word. Reversed by: the position-change sign, once measured and recorded in `docs/LEDGER.md`.

**Floor, graded line by line.** `CLAUDE.md` section 1: deterministic, local, terse, read-only
against the game - held, since the card is a pure function of one parsed save. Section 3:
rules 1 to 4 and 6 to 9 and 12 hold (exact Fractions, unknown contents said, tier 3 from the
trace, no personal data in `repr`). Section 7: zero language model, never write, and the three
explain tiers hold. All four advice domains ship in v1 - held and NOT relaxed, because this
form counts as D1 shipped and cuts nothing: section 8.3 step 4 already ships D1 degraded. No lifted datasets - held and NOT relaxed,
because every datum is save geometry and the gate table is empty. Test fixtures stay
synthetic. Nothing here touches a frozen file.

**Revisit if a premise changes:** the save begins to record discovered nodes, a class-to-unlock
pairing is published by a sanctioned source, the HUB class stops naming one landmark, or a
second unverified claim (a bearing) is measured.
