#!/usr/bin/env python3
"""Manual mathematical adjudication of Theory223 search portfolios."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory223_common import ROOT, finalize_panel, load, seal, write_json


PILOT_JUDGMENTS = {
    "boundary-memory": ("validated-theorem", "Exact Gram-adjoint subtraction factors rank one in degree three.", []),
    "indexed-memory": ("conditional-bridge", "Rank growth forces degree indexing, but transition maps are not constructed.", ["incidence-compatible state transitions"]),
    "all-n-Mobius": ("validated-theorem", "Kreweras intervals and pointed ternary forests prove the closed formula.", []),
    "positivity": ("validated-theorem", "Congruence by the zeta matrix gives the exact simultaneous sign criterion.", []),
    "annular-history": ("validated-construction", "The bounded shaded history 2-complex and its relations are exact.", []),
    "finite-dagger": ("validated-construction", "Positive finite Gram forms and exact adjoints give a finite dagger fragment.", []),
    "tube-open": ("conditional-bridge", "The construction reaches a tube precursor, not a tube algebra.", ["planar relations", "positive Markov trace", "inductive limit"]),
    "Fox-residue": ("validated-existing-route", "The route reconstructs the guarded Theory213 Mellin--Barnes mechanism.", []),
    "Hodge-wall": ("observer-analogy", "Both expose walls, but no cycle-class or period map relates the parameters.", ["cycle-class passage"]),
    "cross-multiplicity": ("staged-meta-rule", "Multiplicity preservation is shared; the mathematical carriers remain unrelated.", ["receiver-specific comparison"]),
    "operational-diagram": ("validated-engine", "Joint inference and commuting matrix residuals execute on two independent clients.", []),
    "meta-rule": ("validated-engine", "Trace anti-unification proposes a staged rule without promoting it.", []),
}


def blind_judgment(row):
    objects = set(row["objects"])
    if objects == {"building-packet", "trace-rank-packet", "solid-comparison"}:
        return ("conditional-bridge", "A solidified equivariant chain complex could compare building L2 data across completion.",
                ["equivariant solidification", "trace-preserving base change"])
    if objects == {"Fox-residues", "building-packet", "trace-rank-packet"}:
        return ("conditional-bridge", "Mellin transform of a building heat trace could turn spectral growth into pole data.",
                ["closed heat operator", "Plancherel-to-von-Neumann trace comparison"])
    if objects == {"Hodge-packet", "building-packet", "trace-rank-packet"}:
        return ("conditional-bridge", "A filtered L2-Hodge packet is meaningful only after a Hodge filtration on the equivariant complex.",
                ["filtered equivariant complex", "strictness"])
    if objects == {"annular-history", "building-packet", "trace-rank-packet"}:
        return ("conditional-bridge", "Link and annular Laplacians admit a comparison question, not yet an operator map.",
                ["incidence-intertwining operator"])
    if objects == {"boundary-memory", "Mobius-factors", "Fox-residues"}:
        return ("staged-meta-rule", "All three force occurrence multiplicity to survive folding; this validates a search schema, not an object equivalence.",
                ["typed receiver adapters"])
    if objects == {"Mobius-factors", "Fox-residues", "Hodge-packet"}:
        return ("conditional-bridge", "A common wall-divisor language is plausible, but its three parameter spaces lack a map.",
                ["parameter-space morphism", "wall-crossing compatibility"])
    if "solid-comparison" in objects and "Mobius-factors" in objects:
        return ("separator", "Finite combinatorial factor counts do not by themselves survive condensed completion.",
                ["finite-presentation theorem"])
    if "boundary-memory" in objects and "Hodge-packet" in objects:
        return ("observer-analogy", "Degree-indexed ranks are a numerical fingerprint only; no filtered morphism is present.",
                ["filtered comparison morphism"])
    if row["shared_all_ports"]:
        return ("observer-analogy", "The shared port gives a legitimate comparison chart, but no carrier-level adapter was found.",
                ["carrier-level adapter", "exact checker"])
    return ("separator", "Pairwise similarities do not jointly unify to one interface.",
            ["joint latent interface", "common receiver"])


def build(write=False):
    search = load("theory223-search.json"); calibration = load("theory223-calibration.json")
    markov = load("theory223-markov-memory.json"); meta = load("theory223-meta.json")
    rows = []
    for pilot in search["pilots"]:
        outcome, interpretation, missing = PILOT_JUDGMENTS[pilot["name"]]
        rows.append({"candidate": "pilot:" + pilot["name"], "source": "recursive-search",
                     "outcome": outcome, "interpretation": interpretation, "missing": missing,
                     "checker": "exact-client-or-typed-manual-review",
                     "consequence": "retain all routes; publish only the stated scope"})
    for candidate in search["blind_three_lineage_portfolio"]:
        outcome, interpretation, missing = blind_judgment(candidate)
        rows.append({"candidate": candidate["id"], "source": "blind-three-lineage",
                     "objects": candidate["objects"], "outcome": outcome,
                     "interpretation": interpretation, "missing": missing,
                     "checker": "manual carrier-and-receiver audit",
                     "consequence": "adapter request" if missing else "scoped result"})
    for rule in meta["meta_rules"]:
        rows.append({"candidate": "meta:" + rule["name"], "source": "meta-grammar",
                     "outcome": {"strict": "validated-engine-schema", "staged": "staged-meta-rule",
                                 "proposal": "proposal"}[rule["status"]],
                     "interpretation": "The rule retains its declared strict/staged/proposal authority.",
                     "missing": rule.get("promotion_debt", []), "checker": "multi-client promotion protocol",
                     "consequence": "grammar status unchanged"})
    discoveries = [
        {"candidate": "discovery:degree-indexed-memory", "source": "exact-client-cross-degree",
         "outcome": "validated-negative-theorem",
         "interpretation": "The minimal degree-three one-channel repair cannot stabilize: every degree-four slot has rank eight.",
         "missing": [], "checker": "exact Q(x) and Q linear algebra", "consequence": "request a boundary-state functor"},
        {"candidate": "discovery:support-2-to-17", "source": "coordinate-surprise",
         "outcome": "conditional-conjecture",
         "interpretation": "Correction support jumps from two target basis occurrences to seventeen; the number seventeen also counts unshaded history objects through degree three, but no canonical bijection is known.",
         "missing": ["canonical support-to-history map", "next-degree test"],
         "checker": "exact support census plus coincidence separator", "consequence": "retain as a searchable conjecture, not an identity"},
        {"candidate": "discovery:Kreweras-forest-multiplicity", "source": "masked-recovery",
         "outcome": "validated-theorem",
         "interpretation": "Pointed complement blocks are counted by ordered forests of 2m ternary trees, yielding the all-n exponent formula.",
         "missing": [], "checker": "Lagrange inversion and direct n<=6 census", "consequence": "promote exact theorem"},
        {"candidate": "discovery:annular-spectral-separation", "source": "operational-diagram",
         "outcome": "validated-separator",
         "interpretation": "The directed history has three strong components while its underlying incidence Laplacian has one zero mode; direction and finite spectral connectivity answer different questions.",
         "missing": [], "checker": "exact SCC and Laplacian ranks", "consequence": "type spectral observers by directionality"},
    ]
    rows.extend(discoveries)
    histogram = Counter(row["outcome"] for row in rows)
    strong = [row for row in rows if row["outcome"].startswith("validated")]
    conditional = [row for row in rows if "conditional" in row["outcome"] or row["outcome"] == "staged-meta-rule"]
    result = seal({
        "schema": "Theory223-manual-adjudication-v1",
        "parents": {"search": search["digest"], "calibration": calibration["digest"]},
        "manual_count": len(rows),
        "outcome_histogram": dict(sorted(histogram.items())),
        "adjudications": rows,
        "strong_results": [row["candidate"] for row in strong],
        "conditional_frontier": [{"candidate": row["candidate"], "missing": row["missing"]}
                                 for row in conditional],
        "discovery_ledger": discoveries,
        "policy": "scores expose candidates; this carrier-, receiver-, and proof-level review decides their status",
        "automatic_promotions": 0,
    })
    checks = {
        "all_pilots_adjudicated": len([row for row in rows if row["source"] == "recursive-search"]) == 12,
        "all_blind_candidates_adjudicated": len([row for row in rows if row["source"] == "blind-three-lineage"]) == 24,
        "all_meta_rules_adjudicated": len([row for row in rows if row["source"] == "meta-grammar"]) == 5,
        "forty_five_total": len(rows) == 45,
        "multiple_outcome_classes": len(histogram) >= 8,
        "validated_and_negative_results": any(row["outcome"] == "validated-theorem" for row in rows)
            and any("separator" in row["outcome"] or "negative" in row["outcome"] for row in rows),
        "conditional_debts_named": all(row["missing"] for row in conditional),
        "coordinate_coincidence_not_promoted": next(row for row in discoveries
            if row["candidate"].endswith("support-2-to-17"))["outcome"] == "conditional-conjecture",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-adjudication.json", result)
        write_json(ROOT / "theory223-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manual": result["manual_count"],
                      "outcomes": result["outcome_histogram"],
                      "discoveries": [(row["candidate"], row["outcome"])
                                      for row in result["discovery_ledger"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
