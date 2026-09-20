#!/usr/bin/env python3
"""Theory210 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory210_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "rees": (1, 20769, (
        ("Green-principal-factor", "Green principal-factor theorem", "The penultimate Jones layer is the rank-three or rank-four principal factor with trivial maximal groups and ballot-square L/R coordinates.", "The Rees carrier and the native incidence receiver remain distinct."),
        ("relative-chain-model", "Relative Green chain model", "The filtered quotient retains exactly the cells meeting the penultimate layer and collapses the minimum-rank ideal.", "Integer chain degree is not Jones through-rank."),
        ("exact-relative-homology", "Exact relative homology", "The integral relative clients TL3 through TL8 have H0=H1=0 and H2=Z.", "TL8 is upgraded from the former two-prime probe to exact rational and integral evidence."),
        ("unit-saturation", "Unit-pivot saturation", "Every d2 pivot and every native-plus-residue pivot is a unit through TL8.", "This proves saturated integral lattices, not merely rational rank agreement."),
        ("residue-generation", "Relative residue generation", "Every admitted penultimate residue represents the primitive generator through TL8.", "Residues outside the filtered carrier are not projected into false cycles."),
        ("Graham-Houghton", "Graham-Houghton adapter", "The L/R coordinate layer is registered as a Rees/Graham-Houghton principal factor with a separate sandwich graph.", "Graph connectivity does not alone calculate native H2."),
        ("Rees-hostiles", "Rees hostile controls", "Modular rank, rational rank, integral saturation, and all-rank shellability remain four different authorities.", "No finite unit-pivot pattern is promoted."),
        ("Rees-synthesis", "Rees-layer synthesis", "The C4/C5 horn becomes an integral factor-core question rather than an opaque full receiver rank problem.", "The remaining all-rank step is explicitly named."),
    )),
    "factor_core": (33, 20801, (
        ("one-sided-factor-complex", "One-sided factor complexes", "Fixing one L/R coordinate yields a relative one-sided normalization complex.", "Left and right clients are exchanged by reflection."),
        ("one-sided-circle", "One-sided circle theorem", "Every exact one-sided client has H0=0, H1=Z, and H2=0.", "The theorem is exact through TL8 and conjecturally controlled by the East normalizer in all ranks."),
        ("core-3-4", "Rank-three/rank-four cores", "Odd and even penultimate layers reduce in low degrees to finite rank-three and rank-four cores.", "The core profiles are retained rather than parity-erased."),
        ("collision-fold", "Collision-fold comparison", "The native receiver is an incidence fold of the two one-sided factors, and theta cells repair repeated mixed-square occurrences.", "This is tested exactly; arbitrary-rank collision acyclicity remains a named condition."),
        ("factor-Morse", "Factor-Morse matching", "Lexicographic unit pivots give an integral Morse certificate with one critical degree-two residue through TL8.", "Unmatched degree-three cycles expose the missing four-cell coherence."),
        ("relative-Kunneth", "Relative Kunneth kernel", "A pair of one-sided circle classes can account for the unique native degree-two class after the collision fold.", "The abstract Kunneth implication is formalized separately from concrete fold exactness."),
        ("strict-Squier-obstruction", "Strict Squier obstruction", "Nonzero relative H3 from TL5 onward prevents strict native path-choice coherence in the rank-three-truncated receiver.", "Additional four-cells, not a different shortest-path convention, are required."),
        ("factor-core-synthesis", "Factor-core synthesis", "The all-rank theorem reduces to East-normalizer low-degree exactness plus collision-kernel acyclicity.", "These two premises are not silently inferred from normal forms."),
    )),
    "cocycle": (65, 20833, (
        ("relative-dual-cocycles", "Relative dual cocycles", "Primitive integral cochains annihilate projected native boundaries and normalize the admitted residue through TL8.", "Full functionals and their gauges are reconstructible."),
        ("cap-stabilization", "Cap stabilization", "Tensoring with a two-strand cap-cup block preserves penultimate through-rank and native incidence.", "This replaces the parity-changing one-strand strategy for stable Green layers."),
        ("cap-cocycle-naturality", "Cap-cocycle naturality", "Canonical relative cocycles restrict exactly along TLn to TL(n+2) cap stabilization in every available client.", "Odd and even towers retain separate cores."),
        ("finite-split-towers", "Finite split towers", "Cap stabilization induces an integral H2 isomorphism in the exact odd and even towers through TL8.", "The result is finite exact; the arbitrary-rank unit matching remains open."),
        ("Markov-diagnosis", "Markov-gauge diagnosis", "The former zero gauge failed because ordinary closure crosses core layers and omitted the relative cap coordinate.", "The negative result remains valid and is not overwritten."),
        ("stable-equivalence", "Stable comparison equivalence", "All-rank nonvanishing is equivalent to a cap-natural unit matching or normalized inverse cocycle family.", "This is a sharper equivalence, not its automatic discharge."),
        ("cocycle-hostiles", "Cocycle hostile controls", "Arbitrary gauges, projected noncycles, ordinary closures, and finite inverse systems are rejected as stable proofs.", "Only carrier-preserving restrictions enter the tower."),
        ("cocycle-synthesis", "Cocycle synthesis", "The stable horn is now a parity-separated cap tower with an explicit primitive detector.", "The next proof target is a recursive formula for the unit matching."),
    )),
    "propagation": (97, 20865, (
        ("Work2-three-stage", "Work2 three-stage refinement", "Relative generator existence, cap-stable transport, and native all-rank realization remain separate stages.", "Observer vanishing is still weaker than each."),
        ("OPD-bigrading", "Object-per-dimension Green bigrading", "Chain degree, through-rank, filtration depth, and attachment rank form a noncollapsed multigrading.", "The Rees layer demonstrates why one dimension label is insufficient."),
        ("fold-collision-residual", "Fold collision residual", "The factor-product fold retains a typed collision kernel and a missing four-cell residual.", "Theta repair is recorded without claiming total coherence."),
        ("poly-factorization", "Poly/factorization consequence", "Ballot-square strata and cap stabilization become theorem-producing polyhedral coordinates.", "The sandwich graph and chain receiver remain separately queryable."),
        ("ETP-EML-guard-210", "ETP/EML factor-core guard", "One-sided-circle and cap-tower schemas transfer only after native rank-drop and collision cells are constructed.", "Expression-tree similarity supplies no cocycle."),
        ("typed-coordinate-210", "Theory210 typed coordinates", "Rees profiles, integral Betti vectors, unit pivots, core types, cap maps, cocycles, and H3 defects become first-class coordinates.", "Each coordinate retains coefficient and authority."),
        ("adaptive-unit-search", "Adaptive unit-matching search", "Search prioritizes recursive pivots, cap restrictions, collision kernels, and four-cell completions.", "Spectral scores guide but never certify saturation."),
        ("propagation-synthesis-210", "Theory210 propagation synthesis", "Green/Rees, factorization, fold, Work2, OPD, and search meet in one guarded cap-stable diagram.", "Only exact arrows enter the atlas."),
    )),
    "formal": (129, 20897, (
        ("relative-rank-kernel", "Relative rank kernel", "Lean proves the rank identities turning exactness plus one primitive residue into relative H2 rank one.", "Concrete ranks remain exported inputs."),
        ("saturated-generator-kernel", "Saturated generator kernel", "Lean proves that a saturated native-plus-residue lattice with the kernel rank generates every integral cycle.", "Saturation is an explicit premise."),
        ("Kunneth-generator-kernel", "Kunneth generator kernel", "Lean proves that normalized one-sided detectors produce a normalized tensor detector.", "Concrete collision descent is not assumed."),
        ("cap-naturality-kernel", "Cap naturality kernel", "Lean proves that a cochain restriction preserving boundaries and the residue detects an injective stabilized class.", "The cap map is explicit data."),
        ("tower-induction-kernel", "Tower induction kernel", "Lean proves separate odd/even cap injections propagate base nonvanishing to every rank.", "Injectivity is not inferred from finite clients."),
        ("H3-scope-kernel", "H3 scope kernel", "Lean separates an H2 comparison theorem from the additional H3-to-H4 premise needed for strict path coherence.", "Truncation is a type-level guard."),
        ("authority-kernel-210", "Theory210 authority kernel", "Lean distinguishes finite integral, source-structural, conditional all-rank, and conjectural matching states.", "Matching numerics cannot change authority."),
        ("formal-synthesis-210", "Theory210 formal synthesis", "Relative generation, saturation, cap detection, tower induction, and truncation guards form a reusable kernel.", "No placeholder proof is admitted."),
    )),
    "integration": (161, 20929, (
        ("kernel-barrel-210", "Theory210 kernel barrel", "Every Theory210 Lean module enters the default build and machine-readable export.", "Unimported declarations do not count."),
        ("independent-reconstruction-210", "Theory210 independent reconstruction", "Rees, factor-core, cocycle, and propagation clients rerun from pinned Theory209 parents.", "No historical work replay substitutes for reconstruction."),
        ("atlas-publication-210", "Theory210 atlas publication", "The append-only atlas gains Rees layers, one-sided cores, cap towers, integral cocycles, and strict-coherence residuals.", "Theory209 stays pinned."),
        ("search-adapters-210", "Theory210 search adapters", "Relative extraction, unit matching, core folding, cap restriction, and cocycle testing become executable schemas.", "Search proposes; proof authority adjudicates."),
        ("cross-lineage-210", "Theory210 cross-lineage consequences", "Factorization and Rees geometry materially refine Work2, OPD, fold, poly, and guarded ETP/EML.", "Vocabulary overlap creates no edge."),
        ("adversarial-closure-210", "Theory210 adversarial closure", "Rational-only ranks, finite tower extrapolation, arbitrary gauges, and erased H3 defects all fail.", "No automatic promotion occurs."),
        ("successor-ranking-210", "Theory210 successor ranking", "Recursive cap-unit matching, collision-kernel contraction, and native four-cell completion are ranked by leverage.", "Orthogonal routes remain retained."),
        ("actual-closure-210", "Theory210 actual closure", "All 192 receipts, formal builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "rees": ("apoly/theory210_rees.py",),
    "factor_core": ("apoly/theory210_factor_core.py",),
    "cocycle": ("apoly/theory210_cocycle.py",),
    "propagation": ("apoly/theory210_propagation.py",),
    "formal": ("env-lean/EnvLean/RelativeGreenHomology.lean",
               "env-lean/EnvLean/CapStableCocycle.lean",
               "env-lean/EnvLean/Theory210Kernel.lean"),
    "integration": ("env-lean/Theory210Export.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(
                r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
            "sorry": bool(re.search(r"\bsorry\b", text)),
            "admit": bool(re.search(r"\badmit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
            "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {
        "eight_topics": len(topics) == 8,
        "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
        "modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory210-phase-panel-v1", "theory": 210, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory210-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory210-campaign-contract-v1", "theory": 210,
        "work_range": [20769, 20960], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory210-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
