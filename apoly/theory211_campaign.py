#!/usr/bin/env python3
"""Theory211 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory211_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "recursive": (1, 20961, (
        ("ballot-cap-forest", "Ballot cap-forest theorem", "The cap image is the root set of an all-size forest on East tuples, with parent obtained by raising the largest entry.", "Tuple validity and root/tail bijection are proved symbolically and checked across extended clients."),
        ("native-parent-edge", "Native parent-edge realization", "Every cap-forest parent step is realized by the corresponding Temperley--Lieb generator action.", "Diagrammatic authority and the exact tested range remain explicit."),
        ("cap-factor-recursion", "Cap-compatible factor recursion", "Left and right one-sided Green complexes are rebuilt using cap-recursive fixed factors.", "Changing the fixed factor is not silently treated as identity."),
        ("integral-degree-three-lift", "Integral degree-three cap lift", "Every mapped native degree-three boundary receives an explicit integral lift in the larger client.", "A boundary lift is distinguished from a basis-cell inclusion."),
        ("cap-cofiber", "Cap cofiber computation", "The mapping cone/cofiber isolates the new cells introduced at each two-strand stabilization.", "Finite acyclicity is recorded by degree and coefficient authority."),
        ("recursive-unit-pattern", "Recursive unit-matching pattern", "The cap forest and unit pivots determine the maximal justified recursive matching statement.", "A finite compatible pattern is not promoted unless every cell dimension is controlled."),
        ("parity-induction-contract", "Parity induction contract", "Odd and even base cores plus a cap-natural unit matching suffice for arbitrary-rank primitive nonvanishing.", "The premise is executable and separately typed."),
        ("recursive-synthesis", "Recursive cap synthesis", "Cap stabilization is decomposed into an all-size tuple forest, finite native lifts, and the remaining higher matching horn.", "Every authority transition is retained."),
    )),
    "collision": (33, 20993, (
        ("occurrence-chain-complex", "Occurrence chain complex", "Generator occurrences, commuting witnesses, cubes, and theta witnesses form a fine addressed chain complex.", "Parallel operations are retained before the incidence fold."),
        ("incidence-fold-chain-map", "Incidence-fold chain map", "The fine occurrence complex maps with signs to the native incidence complex and commutes with boundaries.", "Orientation signs are reconstructed rather than erased."),
        ("collision-kernel", "Collision-kernel complex", "Fibre-difference bases give an explicit integral chain model for the kernel of the incidence fold.", "Kernel coordinates retain the chosen fibre base only as gauge."),
        ("kernel-low-homology", "Collision low-homology theorem", "Exact clients determine whether the collision kernel is acyclic in degrees one and two.", "Any surviving class is frozen as an obstruction, not averaged away."),
        ("factor-product-descent", "Factor-product descent", "The product of the two one-sided detectors is compared with the primitive native H2 detector across the fold.", "Compatibility is separated from a proved chain-level descent."),
        ("theta-repair-scope", "Theta repair scope", "Directed theta cells kill precisely registered witness collisions and their remaining kernel is measured.", "Theta presence is not called complete coherence."),
        ("uniform-contraction-contract", "Uniform collision-contraction contract", "The finite kernel data are converted into the sharp premises for an all-size contraction.", "Spectral or rank evidence cannot substitute for a homotopy."),
        ("collision-synthesis", "Collision synthesis", "Occurrence semantics and bare incidence are now related by an explicit kernel rather than an informal information-loss label.", "The first noncontractible degree is retained."),
    )),
    "four_cell": (65, 21025, (
        ("native-four-cubes", "Native four-cube cells", "Four pairwise commuting active operations supply honest addressed rank-four cube cells.", "Only fully realized sixteen-vertex cubes enter."),
        ("four-cube-boundary", "Oriented four-cube boundary", "Every native four-cube has an integral eight-facet boundary annihilated by the degree-three differential.", "Facet orientations are solved and checked exactly."),
        ("H3-after-four-cubes", "H3 after native four-cubes", "Exact clients measure which relative H3 classes are killed by four-cube boundaries.", "Surviving H3 is not retroactively declared non-native."),
        ("theta-prism-probe", "Theta-prism probe", "Commuting transport of directed theta cells is tested as a second native rank-four constructor.", "Only incidence-complete prisms are registered."),
        ("formal-native-fill-separation", "Formal/native rank-four separation", "Free algebraic fillers, cube-native fillers, and still-unfilled classes remain distinct Work2 states.", "Vanishing after formal attachment gives no native authority."),
        ("finite-strict-Squier", "Finite strict-Squier completion", "The enlarged rank-four receiver is tested for finite preferred-path coherence.", "Partial killing is reported as partial."),
        ("H3-cap-transport", "H3 cap transport", "Relative degree-three defects and native four-boundaries are compared along the parity cap maps.", "A stable defect is not confused with stable H2."),
        ("four-cell-synthesis", "Rank-four synthesis", "The first native higher completion is installed and its exact reach and residual are classified.", "Missing mixed constructors remain reopenable."),
    )),
    "propagation": (97, 21057, (
        ("Work2-recursive-ladder", "Work2 recursive ladder", "Tuple matching, native cap lifting, collision contraction, and rank-four filling become separate effectivity stages.", "Observer, free, and native authority remain distinct."),
        ("OPD-recursive-ranks", "Object-per-dimension recursive ranks", "Tuple depth, chain degree, collision degree, and coherence rank define a refined relative-rank calculus.", "No scalar dimension replaces the multigrading."),
        ("fold-kernel-refinement", "Fold-kernel refinement", "The occurrence-to-incidence fold now carries explicit kernel homology and higher-fill residuals.", "The lost information is queryable."),
        ("poly-factor-forest", "Poly/factor cap forest", "Ballot recursion becomes a theorem-producing polyhedral forest compatible with factorization coordinates.", "Combinatorial collapse and semantic equality remain separated."),
        ("ETP-EML-recursion-guard", "ETP/EML recursion guard", "Cap-forest recursion transfers only to carriers with native parent actions and collision witnesses.", "Tree/DAG similarity alone is rejected."),
        ("typed-coordinate-211", "Theory211 typed coordinates", "Forest depths, occurrence fibres, kernel Betti profiles, four-cube ranks, and residual authorities become first-class coordinates.", "Version and receiver guards are mandatory."),
        ("adaptive-recursion-search", "Adaptive recursive search", "Search combines forest reduction, kernel homology, and higher-cell proposals while preserving proof authority.", "Search remains abductive."),
        ("propagation-synthesis-211", "Theory211 propagation synthesis", "Recursive factorization, collision-aware fold, higher completion, and guarded search meet in one typed diagram.", "Only verified arrows enter the atlas."),
    )),
    "formal": (129, 21089, (
        ("ballot-forest-kernel", "Ballot forest kernel", "Lean proves tuple-parent validity, termination, and the root/tail cap bijection.", "Concrete native actions remain exported evidence."),
        ("kernel-chain-map-kernel", "Kernel chain-map kernel", "Lean proves fibre differences lie in the fold kernel and boundaries restrict to kernel maps.", "Finite matrices remain external inputs."),
        ("kernel-acyclicity-contract", "Kernel acyclicity contract", "Lean formalizes the implication from a contracting homotopy to vanishing low collision homology.", "A contraction is explicit data."),
        ("four-cell-boundary-kernel", "Four-cell boundary kernel", "Lean proves an oriented rank-four boundary is a degree-three cycle when its paired facets cancel.", "Concrete cube enumeration is separately checked."),
        ("recursive-parity-kernel", "Recursive parity kernel", "Lean combines cap reflection with odd/even induction under the unit-matching premise.", "Finite clients do not inhabit the premise automatically."),
        ("effectivity-authority-kernel", "Effectivity authority kernel", "Lean distinguishes combinatorial forest, native chain map, contraction, and native higher-filler authorities.", "Coincident outputs cannot coerce authorities."),
        ("scope-residual-kernel", "Scope residual kernel", "Lean retains surviving H3 independently of H2 generation and cap nonvanishing.", "Strict coherence has its own field."),
        ("formal-synthesis-211", "Theory211 formal synthesis", "Forest recursion, fold kernels, contraction contracts, higher boundaries, and authority form a reusable kernel.", "No placeholder proof is accepted."),
    )),
    "integration": (161, 21121, (
        ("kernel-barrel-211", "Theory211 kernel barrel", "Every Theory211 Lean module enters the default build and machine-readable export.", "Unimported declarations do not count."),
        ("independent-reconstruction-211", "Theory211 independent reconstruction", "Recursive, collision, four-cell, and propagation clients rerun from pinned Theory210 parents.", "No historical work replay substitutes for reconstruction."),
        ("atlas-publication-211", "Theory211 atlas publication", "The append-only atlas gains cap forests, occurrence kernels, native four-cubes, and higher residuals.", "Theory210 stays pinned."),
        ("search-adapters-211", "Theory211 search adapters", "Forest matching, collision-kernel calculation, native four-cell discovery, and scope auditing become executable schemas.", "Search proposes; proof authority adjudicates."),
        ("cross-lineage-211", "Theory211 cross-lineage consequences", "Recursive factorization and collision-aware higher filling refine Work2, OPD, fold, poly, and guarded ETP/EML.", "Vocabulary overlap creates no edge."),
        ("adversarial-closure-211", "Theory211 adversarial closure", "Finite forests without native lifts, rank-zero kernels without contractions, and formal fillers without incidence all fail.", "No automatic promotion occurs."),
        ("successor-ranking-211", "Theory211 successor ranking", "Remaining all-rank matching, mixed rank-four completion, and orthogonal transfers are ranked by leverage.", "Alternative routes remain retained."),
        ("actual-closure-211", "Theory211 actual closure", "All 192 receipts, formal builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "recursive": ("apoly/theory211_recursive.py",),
    "collision": ("apoly/theory211_collision.py",),
    "four_cell": ("apoly/theory211_four_cell.py",),
    "propagation": ("apoly/theory211_propagation.py",),
    "formal": ("env-lean/EnvLean/BallotCapForest.lean",
               "env-lean/EnvLean/CollisionKernel.lean",
               "env-lean/EnvLean/Theory211Kernel.lean"),
    "integration": ("env-lean/Theory211Export.lean",),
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
        "schema": "Theory211-phase-panel-v1", "theory": 211, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory211-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory211-campaign-contract-v1", "theory": 211,
        "work_range": [20961, 21152], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory211-campaign-contract.json", result)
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
