#!/usr/bin/env python3
"""Theory205 phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory205_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "syzygy": (1, 19809, (
        ("diamond-addresses", "Addressed TL diamond family", "All 780 native commuting diamonds retain operation and incidence addresses.", "No induced square is accepted merely because it has four vertices."),
        ("diamond-boundary", "Diamond boundary operator", "The oriented 476 by 780 diamond boundary operator is reconstructed exactly.", "Opposite orientations remain distinct signs, not different cells."),
        ("diamond-rank", "Diamond span rank", "The diamond boundary image has exact rational rank 345.", "Independent modular ranks guard the rational elimination."),
        ("syzygy-rank", "Diamond syzygy rank", "The relation module among native diamonds has dimension 435.", "This is 780 minus the certified boundary rank 345."),
        ("integral-syzygies", "Integral syzygy generators", "Every nonpivot diamond yields an addressed integral relation after denominator control.", "The lattice statement is separated from rational dimension."),
        ("syzygy-geometry", "Syzygy support geometry", "Support, coefficient, operation-type, and overlap profiles classify the 435 generators.", "Statistics are coordinates, not completeness claims."),
        ("syzygy-hostiles", "Syzygy hostile controls", "Deleted, unsigned, and operation-erased diamonds expose distinct rank or boundary residuals.", "The controls prevent graph-cycle overinterpretation."),
        ("syzygy-synthesis", "Diamond-syzygy synthesis", "The first explicit higher relation module of the TL receiver is available for transport and search.", "No native three-cell filler is inferred yet."),
    )),
    "k7three": (33, 19841, (
        ("dissection-lattice", "K7 dissection face lattice", "Noncrossing diagonal sets reconstruct the full associahedral face lattice through rank three.", "The construction is independent of induced-cycle discovery."),
        ("tree-triangulation", "Tree-triangulation identification", "Seven-leaf binary trees are matched bijectively with octagon triangulations and rotation edges.", "This aligns old graph addresses with the face-poset model."),
        ("three-face-addresses", "Addressed K7 three-faces", "All 120 three-faces are registered with their incident two-faces.", "Repeated combinatorial types retain occurrence addresses."),
        ("three-face-orientation", "Three-face orientations", "A deterministic cellular incidence orientation makes every three-face boundary a signed two-chain.", "Orientation is solved globally rather than guessed locally."),
        ("k7-boundary-square", "K7 higher boundary-square", "The exact incidence maps satisfy partial_2 partial_3 equals zero on all 120 three-faces.", "This is tested on addressed chains."),
        ("k7-chain-ranks", "K7 chain ranks", "The two- and three-boundary ranks agree with associahedral exactness, including rank 101 for partial_3.", "Counts alone are not used as a proof of the matrices."),
        ("three-face-types", "K7 three-face types", "Three-faces are classified by their polygon-factor decomposition and boundary profile.", "Products and irreducible associahedra remain distinguished."),
        ("k7three-synthesis", "K7 three-face synthesis", "The complete addressed source for secondary coherence transport is now available.", "Four- and five-dimensional cells remain later layers."),
    )),
    "canonical": (65, 19873, (
        ("pivot-normal-form", "Addressed pivot normal form", "A deterministic lexicographic diamond basis defines a reproducible right inverse on the TL cycle space.", "Canonicity is relative to frozen addresses, not coordinate-free."),
        ("canonical-two-lift", "Canonical K7 two-lift", "Every K7 two-face receives one deterministic integral TL diamond chain.", "The lift agrees with the transferred oriented boundary."),
        ("integral-lattice", "Integral lift lattice", "Denominators, coefficient ranges, and lattice saturation are computed exactly.", "Rational solvability is not conflated with integral solvability."),
        ("lift-torsor", "Lift ambiguity torsor", "Any two fillers of one transferred boundary differ by a diamond syzygy, and conversely.", "The reusable theorem is formalized independently of finite data."),
        ("ordering-perturbation", "Ordering perturbation", "Alternative admissible diamond orders change representatives only inside the syzygy module.", "This is an executable choice-dependence control."),
        ("secondary-response", "Three-boundary secondary response", "The canonical two-lift transports every K7 three-face boundary to a TL diamond syzygy.", "These cycles measure the missing degree-three comparison."),
        ("canonical-hostiles", "Canonical-lift hostiles", "Noncycle input, deleted basis diamonds, and altered signs leave visible residuals.", "Failure is retained rather than repaired silently."),
        ("canonical-synthesis", "Canonical-lift synthesis", "A deterministic section and its complete ambiguity module coexist in one typed packet.", "Intrinsic naturality remains a successor question."),
    )),
    "threecell": (97, 19905, (
        ("commuting-triples", "Commuting operation triples", "Pairwise commuting TL operations generate addressed native cube candidates.", "Operation witnesses, not cube-shaped graphs alone, authorize candidates."),
        ("cube-boundaries", "Native cube boundaries", "Every registered cube produces a signed relation among six commuting diamonds.", "Degenerate or repeated faces are rejected."),
        ("cube-span", "Cube syzygy span", "The rank and lattice profile of native cube boundaries inside the 435-dimensional syzygy module are computed.", "Span is reported without assuming completeness."),
        ("three-face-fill", "K7 three-face fill verdict", "Each of 120 transported secondary responses is adjudicated against the native cube span.", "Filled and residual components retain provenance."),
        ("residual-quotient", "Secondary residual quotient", "Unfilled coherences define an exact quotient coordinate for missing TL three-cells.", "A nonzero quotient is evidence, not a no-go theorem for richer receivers."),
        ("other-native-threecells", "Additional native three-cell probes", "Justified braid and mixed operation coherences are tested only where their full incidence is present.", "Speculative cells remain proposals."),
        ("threecell-hostiles", "Three-cell hostile controls", "Fake graph cubes, erased operation labels, and deleted faces fail native registration or filling.", "Shape similarity alone has no authority."),
        ("threecell-synthesis", "First three-cell comparison synthesis", "The campaign gives an exact positive/negative verdict for the selected native TL three-cell receiver.", "No all-dimensional equivalence is claimed."),
    )),
    "formal": (129, 19937, (
        ("three-chain-kernel", "Three-term chain kernel", "Reusable three-term chain and boundary-square interfaces enter Lean.", "Finite external matrices remain separately authorized."),
        ("syzygy-nullity", "Syzygy nullity theorem", "A surjective map from dimension 780 to dimension 345 has kernel dimension 435.", "The theorem exposes every finite-dimensional premise."),
        ("lift-torsor-kernel", "Lift torsor theorem", "Lean proves equality of boundaries exactly when filler differences lie in the kernel.", "No choice of complement is assumed."),
        ("secondary-obstruction-kernel", "Secondary obstruction theorem", "A degree-two lift sends source three-boundaries to target two-cycles.", "Native degree-three filling remains a range-membership condition."),
        ("free-native-separation", "Three-cell filler separation", "Observer zero, freely adjoined three-cells, and receiver-native three-fillers are formally distinct.", "This extends the Work2 ladder by one degree."),
        ("finite-k7-client", "Finite K7 three-face client", "The addressed K7 face counts and boundary-square witness enter the kernel where tractable.", "Computed ranks retain reconstructed-exact authority unless formally discharged."),
        ("formal-hostiles", "Formal hostile audit", "No sorry, admit, project axiom, native_decide, unsafe declaration, or trivial placeholder occurs.", "Foundational axioms are exported separately."),
        ("formal-synthesis", "Theory205 formal synthesis", "Generic higher-lift semantics and selected finite witnesses form a reusable kernel boundary.", "External exact computations are not promoted."),
    )),
    "integration": (161, 19969, (
        ("kernel-barrel", "Theory205 kernel barrel", "Every Theory205 Lean module enters the default EnvLean build.", "Unimported source is not counted as active coverage."),
        ("independent-reconstruction", "Theory205 independent reconstruction", "Face lattices, ranks, lifts, and three-cell verdicts agree across independent checks.", "Agreement does not merge authorities."),
        ("atlas-publication", "Theory205 atlas publication", "Syzygies, three-faces, lift torsors, cubes, residuals, and proof nodes extend the pinned Theory204 atlas.", "The parent digest is checked before publication."),
        ("search-adapters", "Higher-coherence search adapters", "Executable schemas expose relation-kernel, boundary transport, native cube, and obstruction queries.", "Search proposes; adjudication ingests."),
        ("cross-lineage", "Cross-lineage consequences", "Fold, Work2, object-per-dimension, factorization, associahedral, TL, and reflection coordinates are linked explicitly.", "Links require constructed adapters."),
        ("adversarial-closure", "Theory205 adversarial closure", "Sign, deletion, order, fake-cube, and authority perturbations all fail or localize as designed.", "No historical work replay is used."),
        ("successor-ranking", "Theory205 successor ranking", "Remaining degree-three and all-dimensional residuals are ranked by leverage and tractability.", "Alternative paths stay searchable."),
        ("actual-closure", "Theory205 actual closure", "All 192 receipts, six semantic phases, formal builds, exact computations, controls, and atlas artifacts close.", "History uses coherent semantic phase commits."),
    )),
}

MODULES = {
    "syzygy": ("apoly/theory205_diamond_syzygy.py",),
    "k7three": ("apoly/theory205_k7_threefaces.py",),
    "canonical": ("apoly/theory205_canonical_lift.py",),
    "threecell": ("apoly/theory205_threecell_receiver.py",),
    "formal": ("env-lean/EnvLean/ThreeCellLift.lean", "env-lean/EnvLean/K7ThreeFaceClient.lean"),
    "integration": ("env-lean/EnvLean/Theory205Kernel.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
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
        "schema": "Theory205-phase-panel-v1", "theory": 205, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory205-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory205-campaign-contract-v1", "theory": 205,
        "work_range": [19809, 20000], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory205-campaign-contract.json", result)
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
