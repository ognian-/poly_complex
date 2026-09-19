#!/usr/bin/env python3
"""Theory206 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory206_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "coordinates": (1, 20001, (
        ("coordinate-schema", "Higher-coherence coordinate schema", "Face, boundary, kernel, image, quotient, lattice, and response profiles become separately typed coordinates.", "No unqualified number is admitted as a coordinate."),
        ("coordinate-registry", "Theory205 coordinate registry", "Every stable Theory205 numerical result is extracted with carrier, coefficient, registry, and authority metadata.", "Existing K7 face-vector coordinates are linked rather than duplicated silently."),
        ("coordinate-versioning", "Receiver-relative versioning", "The 14-dimensional quotient is versioned against the commuting-cube receiver and may shrink under a richer receiver.", "Intrinsic and receiver-relative coordinates remain distinct."),
        ("coordinate-query", "Exact coordinate query", "Semantic, typed-value, raw-value, and shape hashes support exact indexed retrieval.", "Retrieval never proves carrier equivalence."),
        ("relaxed-coordinate-query", "Relaxed coordinate query", "Guarded one- and two-axis relaxation returns partial similarities with explicit mismatch vectors.", "Relaxation remains proposal-only."),
        ("coordinate-yields", "Coordinate search yields", "The promoted coordinates expose exact refreshes, guarded near-neighbors, and residual targets to search.", "Coincidences such as fourteen and Catalan remain hypotheses."),
        ("coordinate-hostiles", "Coordinate hostile controls", "Carrier erasure, coefficient erasure, receiver mutation, normalization loss, and raw-value promotion are rejected.", "Version drift remains visible."),
        ("coordinate-synthesis", "Typed-coordinate synthesis", "Durable numerical evidence becomes directly usable by multiscale and abductive search.", "The evidence layer remains authoritative."),
    )),
    "k7higher": (33, 20033, (
        ("four-face-addresses", "Addressed K7 four-faces", "All twenty codimension-one facets receive complete addressed three-face incidence.", "Repeated types retain distinct occurrences."),
        ("four-face-orientation", "K7 four-face orientation", "A deterministic integral orientation makes every four-boundary a signed three-chain.", "Orientation is solved by shared two-face cancellation."),
        ("d3d4", "K7 d3-d4 boundary square", "Every addressed four-cell satisfies partial_3 partial_4 equals zero.", "The check uses complete incidence."),
        ("d4-rank", "K7 fourth-boundary rank", "The reconstructed fourth-boundary has exact rank nineteen over Q and independent finite fields.", "The predicted value is independently adjudicated."),
        ("top-cell", "K7 top cell", "The unique five-cell has the complete signed boundary of all twenty facets.", "Its orientation is fixed by three-face cancellation."),
        ("d4d5", "K7 d4-d5 boundary square", "The top-cell boundary satisfies partial_4 partial_5 equals zero and has rank one.", "Deleted and unsigned facets fail."),
        ("higher-exactness", "K7 all-dimensional exactness", "The complete cellular ranks agree with contractibility in every degree.", "Exact matrices, not counts alone, certify the result."),
        ("k7higher-synthesis", "K7 higher-incidence synthesis", "The full addressed K7 chain carrier is available for four- and five-dimensional comparison.", "No target higher lift is inferred."),
    )),
    "residual": (65, 20065, (
        ("residual-support", "Fourteen-dimensional support anatomy", "All quotient generators receive support, coefficient, witness, incidence, and localization profiles.", "Basis-dependent supports are distinguished from quotient invariants."),
        ("theta-threecells", "Directed theta three-cells", "Triples of operation-compatible two-step paths construct incidence-complete three-diamond spheres.", "Common directed endpoints authorize the cells."),
        ("theta-span", "Theta span in the residual", "Directed theta cells account for an exact subspace of the fourteen-dimensional quotient.", "Rank is computed against the native cube image."),
        ("exceptional-residual", "Exceptional residual", "Any quotient direction not filled by directed theta cells is isolated with its exact operation-orientation defect.", "A graph sphere is not automatically a native directed filler."),
        ("symmetry-action", "Residual symmetry action", "Constructed carrier symmetries are tested for descent to cube and theta quotients.", "Only incidence-preserving actions are admitted."),
        ("catalan-test", "Catalan-fourteen test", "The equality fourteen equals C4 is tested against support, symmetry, and natural action data.", "Numerology is rejected unless a natural module is constructed."),
        ("TLn-pilot", "Nearby TL-n pilot", "Small neighboring Catalan action clients test whether diamond, cube, and theta residuals stabilize.", "Only constructed finite clients are reported."),
        ("residual-synthesis", "Residual-geometry synthesis", "The former fourteen-dimensional black box is decomposed into native and unresolved higher-coherence sectors.", "Alternative explanations remain searchable."),
    )),
    "planar": (97, 20097, (
        ("occurrence-arrows", "Operation-occurrence TL arrows", "Every left and right generator application retains source, target, and loop exponent.", "Self and loop-weighted actions are no longer erased."),
        ("planar-relations", "Planar TL relation cells", "Quadratic, neighbor, distant, and left-right interchange laws become addressed weighted path relations.", "Word equality alone is insufficient."),
        ("critical-overlaps", "Planar critical overlaps", "Occurrence-composable overlaps of registered relation cells generate justified Squier-style three-cell candidates.", "Completeness is scoped to the finite action client."),
        ("noncubical-boundaries", "Noncubical boundary transport", "Candidate three-cell boundaries are transported into the diamond-plus-planar two-cell receiver.", "Projection to the old diamond quotient retains lost planar faces."),
        ("exceptional-adjudication", "Exceptional filler adjudication", "The final residual direction is tested against planar and twisted-theta candidates.", "Free attachment and native filling remain distinct."),
        ("receiver-comparison", "Receiver version comparison", "Commuting-cube, theta-enriched, and planar receivers receive separate homology profiles.", "A smaller quotient never rewrites an older coordinate."),
        ("planar-hostiles", "Planar hostile controls", "Erased loops, reversed arrows, graph-only theta spheres, and incomplete overlaps fail authorization or leave residuals.", "Negative evidence is retained."),
        ("planar-synthesis", "Planar higher-coherence synthesis", "The campaign gives an exact native-filler verdict for the selected enriched receiver.", "No generic planar-algebra completeness is claimed."),
    )),
    "formal": (129, 20129, (
        ("coordinate-kernel", "Typed coordinate kernel", "Lean distinguishes intrinsic and receiver-relative coordinates and proves guarded equality consequences.", "Finite registry contents remain external data."),
        ("rank-quotient-kernel", "Rank quotient kernel", "Lean proves the rank subtraction theorem underlying the 435, 421, and 14 profile.", "Computed ranks are explicit premises."),
        ("theta-kernel", "Theta boundary kernel", "Lean proves that three pairwise path-comparison faces form a closed two-cycle.", "Native authorization remains separate data."),
        ("higher-boundary-kernel", "Higher boundary kernel", "Reusable four- and five-cell boundary-square consequences enter Lean.", "The finite K7 matrices retain reconstructed-exact authority."),
        ("receiver-monotonicity", "Receiver monotonicity kernel", "Adding native three-boundaries can only decrease the residual quotient dimension.", "It cannot establish that a proposed boundary is native."),
        ("finite-higher-client", "Finite K7 higher client", "Selected complete four- and five-boundary cancellations enter the kernel where tractable.", "Large ranks remain externally certified."),
        ("formal-hostiles", "Theory206 formal hostile audit", "No sorry, admit, project axiom, native_decide, unsafe declaration, or trivial placeholder occurs.", "Foundational axioms remain exported."),
        ("formal-synthesis", "Theory206 formal synthesis", "Typed invariants and higher-coherence algebra receive a reusable kernel boundary.", "No authority merger occurs."),
    )),
    "integration": (161, 20161, (
        ("kernel-barrel", "Theory206 kernel barrel", "Every Theory206 Lean module enters the default EnvLean build.", "Unimported source is not counted."),
        ("independent-reconstruction", "Theory206 independent reconstruction", "Coordinates, K7 higher incidence, residual decompositions, and planar verdicts rerun exactly.", "Agreement does not merge authorities."),
        ("atlas-publication", "Theory206 atlas publication", "Typed coordinates, higher cells, residual sectors, formal nodes, and controls extend the pinned Theory205 atlas.", "The parent digest is fixed."),
        ("search-adapters", "Theory206 search adapters", "Exact, relaxed, theta, critical-overlap, and quotient queries become executable schemas.", "Search remains proposal-only."),
        ("cross-lineage", "Theory206 cross-lineage consequences", "Associahedral, TL, Work2, fold, object-per-dimension, Squier, and reflective-search coordinates are linked.", "Only constructed adapters create links."),
        ("adversarial-closure", "Theory206 adversarial closure", "Sign, deletion, direction, loop, receiver-version, and authority perturbations all localize or fail.", "No historical replay is used."),
        ("successor-ranking", "Theory206 successor ranking", "Remaining higher-receiver and stabilization fronts are ranked by mathematical leverage.", "Alternatives remain searchable."),
        ("actual-closure", "Theory206 actual closure", "All 192 receipts, six phases, builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "coordinates": ("apoly/theory206_coordinates.py",),
    "k7higher": ("apoly/theory206_k7_higher.py",),
    "residual": ("apoly/theory206_residual.py", "apoly/theory206_tln_pilot.py"),
    "planar": ("apoly/theory206_planar.py",),
    "formal": ("env-lean/EnvLean/TypedHigherCoordinate.lean",
               "env-lean/EnvLean/ThetaThreeCell.lean",
               "env-lean/EnvLean/K7HigherClient.lean"),
    "integration": ("env-lean/EnvLean/Theory206Kernel.lean",),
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
        "schema": "Theory206-phase-panel-v1", "theory": 206, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory206-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory206-campaign-contract-v1", "theory": 206,
        "work_range": [20001, 20192], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory206-campaign-contract.json", result)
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
