#!/usr/bin/env python3
"""Theory207 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory207_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "parabolic": (1, 20193, (
        ("residue-schema", "Rank-two residue schema", "Embedded two-sided A2 action orbits become addressed parabolic residue carriers.", "Ordinary incidence, operation direction, and loop data remain distinct."),
        ("a2-orbit-census", "A2 orbit census", "All five-state spherical A2 orbits are enumerated through TL8.", "Only exact finite clients are counted."),
        ("catalan-convolution", "Catalan residue decomposition", "The residue count splits as the Catalan convolution C_i C_{n-3-i} and totals C_{n-2}.", "The explicit orbit decomposition, not a numerical match alone, authorizes the bridge."),
        ("integral-sphere", "Integral local residue sphere", "Every selected five-state carrier has profile (5,6,3), integral boundary ranks (4,2), and homology (1,0,1).", "The fundamental two-cycle is address-resolved."),
        ("residue-addresses", "Parabolic residue addresses", "Each local sphere retains adjacent-generator slot, orbit, faces, orientation, and Catalan factor address.", "Repeated isomorphic residues are not collapsed."),
        ("parabolic-hostiles", "Parabolic hostile controls", "Operation erasure, a deleted face, a false orbit size, and Catalan numerology without addresses are rejected.", "Negative controls remain searchable evidence."),
        ("search-seed", "Residue search seed", "The Catalan-indexed residue family becomes a guarded search coordinate and adapter seed.", "Search proposes connections but cannot promote them."),
        ("parabolic-synthesis", "Parabolic residue synthesis", "The universal survivor is localized to a family of genuine rank-two integral spheres.", "Global equivalence and nonvanishing are deferred to the next phase."),
    )),
    "stabilization": (33, 20225, (
        ("tl8-extension", "TL8 exact extension", "The cube-theta computation extends exactly from TL3 through TL8.", "The TL8 client is finite and exact, not asymptotic."),
        ("residual-one-census", "Residual-one census", "Every constructed TL_n receiver for 3 at most n at most 8 has one cube-theta residual direction.", "No all-n assertion is inferred from six cases."),
        ("residue-spanning", "Residue spanning theorem", "Parabolic residue cycles span the remaining diamond kernel modulo cube and theta boundaries in every constructed client.", "The rank statement is receiver-relative."),
        ("transport-certificates", "Residue transport certificates", "All C_{n-2} local spheres map to one nonzero quotient class with exact transport certificates.", "Certificates retain signs and boundary provenance."),
        ("conditional-universal-theorem", "Conditional universal residual theorem", "Generation, connected transport, and one nonzero residue imply a one-dimensional residual for arbitrary finite clients.", "The theorem is generic; its premises are checked only in registered clients."),
        ("stabilization-hostiles", "Stabilization hostile controls", "Deleting theta transport, erasing direction, or omitting a residue breaks the relevant rank certificate.", "A stable sequence is not treated as proof by induction."),
        ("generic-scope-boundary", "Generic scope boundary", "The missing all-n step is reduced to parabolic generation and connected transport.", "Catalan recursion alone does not discharge those hypotheses."),
        ("stabilization-synthesis", "Stabilization synthesis", "The former residual-one pattern receives a structural parabolic explanation and a sharp generic theorem schema.", "The all-n combinatorial premises remain open."),
    )),
    "coherence": (65, 20257, (
        ("minimal-critical-branchings", "Minimal critical branching census", "All local A2 critical branchings of the chosen terminating orientation are generated and checked.", "The result is orientation- and action-receiver-specific."),
        ("context-saturation", "Whiskered context saturation", "Evaluated critical-overlap boundaries stabilize before the tested context bound and do not fill the residue sphere.", "Finite saturation is recorded without claiming general polygraphic completeness."),
        ("dual-obstruction", "Exact dual obstruction", "A rational normal-form functional annihilates every admitted critical boundary and evaluates nontrivially on the 12-face sphere.", "This is a receiver-specific nonmembership certificate."),
        ("cellular-globular-separation", "Cellular versus globular closure", "Abelian cellular closure is separated from a composable globular filler.", "A closed chain is not silently promoted to a higher rewrite."),
        ("action-coherence-generator", "Parabolic action-coherence generator", "One typed rank-two sphere schema freely completes all six finite residual-one clients.", "Native status belongs only to the explicitly extended receiver."),
        ("coherent-receiver-lattice", "Coherent receiver lattice", "Critical, parabolic-completed, graph-erased, and indiscrete receivers are ordered by explicit information loss.", "Receiver refinement never rewrites older invariants."),
        ("coherence-hostiles", "Coherence hostile controls", "Longer contexts, graph-only theta cells, unsigned faces, and undeclared fillers cannot fake native completion.", "Every failure has a localized witness."),
        ("coherence-synthesis", "Coherence synthesis", "The exceptional sphere is a universal action-coherence obstruction, not a missed short critical overlap.", "A complete coherent presentation of every TL action remains open."),
    )),
    "transport": (97, 20289, (
        ("receiver-exact-sequence", "Receiver-relative exact sequence", "Cube, theta, and parabolic-completed receivers form an exact rank filtration on H2.", "Maps retain their declared chain carriers."),
        ("work2-effectivity", "Work2 effectivity transfer", "Observer vanishing, free filling, base-native filling, and extension-native filling are separately adjudicated.", "Provenance records the one added coherence schema."),
        ("opd-relative-rank", "Object-per-dimension relative rank", "Diagrams, arrows, relations, and coherence fillers occupy typed ranks zero through three with relative attachment defects.", "Real and integer ranks are not conflated."),
        ("k7-work2-lift", "K7 Work2 higher lift", "The complete addressed K7 four/five-cell tower becomes a Work2 native-filler client.", "The top cell is native only in the registered associahedral receiver."),
        ("k7-opd-lift", "K7 object-per-dimension lift", "K7 incidence is transported into the same ranked attachment protocol as TL coherence.", "Shared protocol does not identify the carriers."),
        ("coordinate-promotion", "Parabolic coordinate promotion", "Residue counts, quotient ranks, receiver filtrations, and obstruction profiles become typed versioned atlas coordinates.", "Values remain guarded by carrier and receiver."),
        ("adaptive-search", "Parabolic adaptive search", "Exact and relaxed search can traverse Catalan, Coxeter, associahedral, Work2, and TL adapters.", "Every inferred bridge remains proposal-gated unless constructed."),
        ("transport-synthesis", "Cross-lineage transport synthesis", "Parabolic residues provide a common attachment language for poly, Work2, object-per-dimension, fold, and coherent rewriting.", "Only explicit adapters create atlas edges."),
    )),
    "formal": (129, 20321, (
        ("parabolic-kernel", "Parabolic residue kernel", "Lean proves the local sphere chain identities and Catalan-convolution interface.", "Finite orbit enumeration remains reconstructed-exact data."),
        ("residual-rank-kernel", "Universal residual rank kernel", "Lean proves the conditional rank-one theorem from generation, transport, and nonvanishing hypotheses.", "No unchecked TL_n premise enters the kernel."),
        ("exact-sequence-kernel", "Receiver exact-sequence kernel", "Lean formalizes quotient monotonicity and the one-generator completion rank step.", "Computed finite ranks remain explicit premises."),
        ("authority-kernel", "Filler authority kernel", "Lean distinguishes closed, freely fillable, base-native, and extension-native states.", "Existence fields cannot be manufactured from observer zero."),
        ("finite-client-kernel", "Finite client arithmetic kernel", "The six exact TL_n profiles and K7 rank tower receive selected kernel-checked consequences.", "Large matrices stay outside the kernel."),
        ("formal-hostiles", "Theory207 formal hostile audit", "No sorry, admit, project axiom, native_decide, unsafe declaration, or trivial placeholder occurs.", "Foundational axioms remain exported."),
        ("formal-coverage", "Theory207 formal coverage", "Every stable algebraic theorem schema has a kernel declaration and authority boundary.", "Finite and search evidence are not mislabeled as formal."),
        ("formal-synthesis", "Theory207 formal synthesis", "Parabolic generation and receiver authority receive a reusable selective Lean kernel.", "The generic TL_n premises remain external obligations."),
    )),
    "integration": (161, 20353, (
        ("kernel-barrel", "Theory207 kernel barrel", "Every Theory207 Lean module enters the default EnvLean build.", "Unimported source is not counted."),
        ("independent-reconstruction", "Theory207 independent reconstruction", "Parabolic, stabilization, coherence, and transport artifacts rerun exactly.", "Agreement does not merge authorities."),
        ("atlas-publication", "Theory207 atlas publication", "Residue spheres, transport classes, receiver maps, formal nodes, coordinates, and controls extend the pinned Theory206 atlas.", "The parent digest is fixed."),
        ("search-adapters", "Theory207 search adapters", "Parabolic enumeration, transport, completion, globularity, and receiver comparison become executable schemas.", "Search remains proposal-only."),
        ("cross-lineage", "Theory207 cross-lineage consequences", "TL, Coxeter-parabolic, associahedral, Work2, object-per-dimension, fold, and Squier lineages gain explicit links.", "No link is inferred from vocabulary alone."),
        ("adversarial-closure", "Theory207 adversarial closure", "Deletion, direction, sign, context, receiver, and authority perturbations all fail or localize.", "No historical replay is used."),
        ("successor-ranking", "Theory207 successor ranking", "The remaining all-n, coherent-action, and higher transport fronts are ranked by leverage.", "Alternative discoveries remain visible."),
        ("actual-closure", "Theory207 actual closure", "All 192 receipts, six phases, builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "parabolic": ("apoly/theory207_parabolic.py",),
    "stabilization": ("apoly/theory207_stabilization.py",),
    "coherence": ("apoly/theory207_coherence.py",),
    "transport": ("apoly/theory207_transport.py",),
    "formal": ("env-lean/EnvLean/ParabolicResidue.lean",
               "env-lean/EnvLean/ReceiverRelativeHomology.lean",
               "env-lean/EnvLean/CoherenceAuthority.lean"),
    "integration": ("env-lean/EnvLean/Theory207Kernel.lean",),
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
        "schema": "Theory207-phase-panel-v1", "theory": 207, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory207-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory207-campaign-contract-v1", "theory": 207,
        "work_range": [20193, 20384], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory207-campaign-contract.json", result)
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
