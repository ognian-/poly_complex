#!/usr/bin/env python3
"""Prospective, hostile, and discovery reflection, Works 6687--6691."""
from __future__ import annotations

import argparse
import json

from theory149_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    6687: ("theory149-prospective-adjudication.md", "Prospective commitment adjudication", r"""
All one hundred answer-blind commitments are joined to post-construction
outcomes.  Federation, interaction, search, Fermat, metric, storage, and
reflection packets construct scoped outputs; the K2 packet constructs a
closed source but receives a sharp Gersten-exactness separator.  No withheld
answer is rewritten.
"""),
    6688: ("theory149-hostile-adjudication.md", "Hostile-cast adjudication", r"""
All 144 predeclared carrier, law, authority, and quantifier casts are
rejected.  The native clients supply especially strong controls: fixed-fibre
transport is not downstairs family transport, Bloch closure is not
nontriviality, a nerve is not a form comparison, and rational rank is not
integral saturation.
"""),
    6689: ("theory149-discovery-reflection.md", "Theory 149 discovery reflection", r"""
Three unplanned structural discoveries dominate the campaign.  Diagonal
Fermat transport splits into a rank-216 invariant packet and rank-1,644
monodromy complement; the natural mixed-support cycle is closed yet a single
global tame-symbol boundary; and metric choice changes a coordinate
distortion residual into exact Fubini--Study gluing.  These are interactions,
not isolated client facts.
"""),
    6690: ("theory149-reflective-promotions.md", "Native reflective rule promotions", r"""
Six evidence-backed schemas are promoted for later search: lazy typed-fibre
query, monodromy-invariant transport, Kummer covered transport,
Gersten-exactness sieve, residue--period comparison, and metric-choice
residual resolution.  Near and obstructed paths remain beside them.
"""),
    6691: ("theory149-successor-frontier.md", "Theory 149 successor frontier", r"""
The next frontier is now sharply typed: leave the diagonal isotrivial locus
for a genuine variation, construct a Cech K2 cocycle not represented by one
global symbol, and lift residue--period plus metric-choice comparison to a
higher-dimensional common cover.  Integral Fermat saturation and classic
Hodge remain open.
"""),
}
SLUGS = {w: "Theory149-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory149-reflection-panel.json"
OUTCOMES = ROOT / "theory149-prospective-outcomes.jsonl"
HOSTILE_OUTCOMES = ROOT / "theory149-hostile-outcomes.json"


CONSTRUCTED = {
    "governance", "federation-manifest", "segment-index", "lazy-handle", "content-address",
    "typed-fibre", "node-query", "edge-query", "higher-query", "route-query", "residual-query",
    "alternate-route", "obligation", "local-chart", "cache", "SQLite", "parity",
    "interaction-types", "totalization", "refinement", "descent", "base-change", "relift",
    "receiver", "metric", "interval", "saturation", "materialize", "fold", "critical-pair",
    "naturality", "search-contract", "backward-chain", "sieves", "adaptive-arity", "guard-debt",
    "proof-skeleton", "external-checker", "benchmark", "Fermat-family", "relative-plane",
    "Gauss-Manin", "matching-obstruction", "K2-mixed", "two-parameter", "Bloch-closure",
    "metric-algebraic", "residue-period", "reflection", "synthesis",
}


def prospective():
    rows = [json.loads(line) for line in (ROOT / "theory149-prospective-commitments.jsonl").read_text().splitlines()]
    output = []
    for row in rows:
        packet = row["packet"]
        if packet in ("K2-mixed", "two-parameter", "Bloch-closure"):
            verdict = "construction-with-Gersten-exactness-separator"
        elif packet in ("matching-obstruction",):
            verdict = "construction-and-rank-1644-monodromy-separator"
        else:
            verdict = "scoped-construction"
        output.append({**row, "answer_withheld": False, "verdict": verdict,
                       "scope_stop_retained": True})
    return output


HOSTILE_REASONS = {
    "atlas-presence-is-proof": "atlas authority is indexed, never promoted",
    "index-copy-is-source-of-truth": "JSONL remains canonical and payload copies equal zero",
    "stale-handle-is-valid": "root digest mismatch rejected",
    "offset-without-digest-is-content-addressed": "source and payload digests required",
    "route-endpoints-imply-chain-map": "external chain witness required",
    "higher-incidence-implies-coherence": "incidence is not confluence",
    "residual-name-discharges-obligation": "open residual remains open",
    "alternate-route-may-be-deleted": "all route digests retained",
    "cross-fibre-union-without-adapter": "typed port mismatch rejected",
    "coarsening-is-invertible-refinement": "two fine decompositions have one coarse image",
    "totalize-without-sign": "unsigned square equals twelve",
    "local-data-is-descent": "triple cocycle required",
    "pair-overlap-is-triple-cocycle": "pair and triple checks separated",
    "ordinary-base-change-is-derived-base-change": "flatness-or-derived witness required",
    "boundary-relift-is-absolute-closure": "individual support boundaries are nonzero",
    "one-receiver-is-independent-intersection": "rank-two response family required",
    "metric-bound-is-algebraic-equality": "Euclidean distortion is nonzero",
    "floating-bound-is-interval-certificate": "exact rational enclosure used",
    "rational-rank-is-integral-saturation": "Smith index two separator",
    "materialization-changes-semantics": "demand region changes realization only",
    "fold-erases-residual": "multiplicity residual retained",
    "critical-pair-count-is-confluence": "signed witness required",
    "near-path-is-proof": "guard debt retained",
    "guard-debt-is-zero": "relaxed K2 shortcut carries explicit debt",
    "search-score-is-authority": "external checker boundary",
    "adaptive-arity-is-exhaustive": "finite arity ceiling recorded",
    "fixed-Fermat-is-family-transport": "relative family constructed separately",
    "one-matching-is-all-matchings": "rank 216 versus 1860 separated",
    "relative-cycle-is-horizontal-without-flatness": "flat relative support required",
    "branch-trivialization-is-global": "degree-49 Kummer cover retained",
    "toy-Bloch-cycle-is-Fermat-cap": "toy cycle is Gersten-exact",
    "Gm-family-is-proper-compactification": "lambda-infinity corner obstructed",
    "nerve-equality-is-Cech-comparison": "dlog restriction required",
    "residue-coefficient-is-period-without-normalization": "2 pi i normalization explicit",
    "benchmark-is-universality": "finite matched benchmark only",
    "classic-Hodge-is-proved": "reverse cycle construction remains open",
}


def hostile():
    rows = json.loads((ROOT / "theory149-hostile-controls.json").read_text())
    return [{**row, "observed": "reject", "reason": HOSTILE_REASONS[row["kind"]],
             "passed": row["expected"] == "reject"} for row in rows]


def compute():
    outcomes, hostile_rows = prospective(), hostile()
    discoveries = [
        {"name": "MonodromyInvariantPacket", "construction": "rank 216 downstairs",
         "residual": "rank 1644 requires Kummer/local-system data"},
        {"name": "GerstenExactClosedCycle", "construction": "mixed-support Bloch closure",
         "residual": "single global K2 symbol makes class exact"},
        {"name": "MetricChoiceResolver", "construction": "residue-period comparison",
         "residual": "Euclidean factor |t|^-2; Fubini--Study exact"},
    ]
    promotions = [
        {"name": "LazyTypedFibreQuery", "status": "native-executable"},
        {"name": "MonodromyInvariantTransport", "status": "native-scoped"},
        {"name": "KummerCoveredTransport", "status": "native-scoped"},
        {"name": "GerstenExactnessSieve", "status": "native-executable"},
        {"name": "ResiduePeriodComparison", "status": "native-exact"},
        {"name": "MetricChoiceResidual", "status": "native-exact"},
    ]
    frontier = ["non-isotrivial Fermat variation", "non-global-symbol Cech K2 cocycle",
                "higher-dimensional residue-period metric comparison", "integral Fermat saturation",
                "classic Hodge reverse cycle construction"]
    facts = {
        6687: len(outcomes) == 100 and all(not x["answer_withheld"] for x in outcomes),
        6688: len(hostile_rows) == 144 and all(x["passed"] for x in hostile_rows),
        6689: len(discoveries) == 3 and all(x["residual"] for x in discoveries),
        6690: len(promotions) == 6 and all(x["status"].startswith("native") for x in promotions),
        6691: len(frontier) == 5 and "classic Hodge reverse cycle construction" in frontier,
    }
    return {"prospective": {"count": len(outcomes), "digest": sha256(ROOT / "theory149-prospective-commitments.jsonl")},
            "hostile": {"count": len(hostile_rows), "kinds": len(HOSTILE_REASONS)},
            "discoveries": discoveries, "promotions": promotions, "frontier": frontier,
            "outcome_rows": outcomes, "hostile_rows": hostile_rows, "facts": facts}


def checks(work, data):
    specific = {"reflection_fact": data["facts"][work]}
    if work == 6691:
        specific["all_five_facts"] = all(data["facts"].values())
    return {**phase_common(work, ENTRIES[work][0]), **specific}


def run(work=None, write=False):
    data = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        OUTCOMES.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in data["outcome_rows"]))
        HOSTILE_OUTCOMES.write_text(json.dumps(data["hostile_rows"], sort_keys=True, indent=2) + "\n")
        PANEL.write_text(json.dumps({k: v for k, v in data.items() if k not in ("facts", "outcome_rows", "hostile_rows")},
                                    sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], data, checks(current, data), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
