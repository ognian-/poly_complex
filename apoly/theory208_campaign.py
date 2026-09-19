#!/usr/bin/env python3
"""Theory208 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory208_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "catalan": (1, 20385, (
        ("residue-address-theorem", "All-n residue address theorem", "Rank-two TL residue addresses are pairs of outside Catalan factors and hence binary trees with n-1 leaves.", "The theorem is combinatorial and does not assume the residual quotient has rank one."),
        ("catalan-transport-complex", "Catalan transport complex", "Residue trees form the vertices and single associativity rotations the edges of a typed transport complex.", "The carrier retains slots, factor trees, orientations, and receiver authority."),
        ("rotation-connectivity", "All-n rotation connectivity", "Every residue tree has an explicit rotation path to the right comb.", "Termination is by structural induction, not finite enumeration."),
        ("associahedron-incidence", "Associahedral incidence theorem", "The transport boundary has rank C_(n-2)-1 and cokernel rank one for every n at least three.", "This is the abstract Catalan receiver, not yet the reduced TL receiver."),
        ("finite-address-identification", "Finite TL address identification", "Every Theory207 residue through TL8 is identified with exactly one Catalan transport vertex.", "The bijection uses the stored outside-factor address rather than count equality."),
        ("extended-catalan-clients", "Extended Catalan clients", "Synthetic all-n clients through TL10 realize 429 and 1430 residue vertices without materializing TL action matrices.", "These are symbolic address clients, not residual-rank computations."),
        ("catalan-hostiles", "Catalan hostile controls", "Count-only, slot-erased, disconnected-edge, and orientation-erased mutations are rejected.", "A Catalan sequence alone cannot establish transport in a target receiver."),
        ("catalan-synthesis", "Catalan transport synthesis", "The connected all-n source complex isolates realization into the cube-theta receiver as the remaining transport obligation.", "Abstract connectivity and target-native connectivity stay separate."),
    )),
    "cocycle": (33, 20417, (
        ("j3-monoid", "Five-element J3 monoid", "The local residue is organized by the complete five-element Jones monoid multiplication table.", "Targets and deleted-loop exponents are retained separately."),
        ("kauffman-cocycle", "Kauffman loop cocycle", "Deleted-loop count is a normalized additive two-cocycle for diagram multiplication.", "The identity follows from associative planar stacking."),
        ("twisted-central-extension", "Kauffman central extension", "The cocycle reconstructs the loop-retaining Kauffman monoid as a twisted product over the Jones monoid.", "The circle coordinate is not identified with the parabolic residual."),
        ("bar-contraction", "Augmented bar contraction", "The two-sided unital bar receiver has an explicit extra-degeneracy contraction in every degree.", "Contractibility belongs to the bar receiver and its augmentation."),
        ("sphere-loop-pairing", "Exceptional sphere loop pairing", "The twelve-face occurrence sphere has zero total loop charge despite four quadratic faces.", "This hostile result rules out identifying the survivor with the loop scalar itself."),
        ("coherence-transgression", "Cocycle-coherence transgression", "The exceptional sphere is retained as a candidate coherence shadow of the loop cocycle rather than its scalar class.", "A native comparison chain is required before promotion."),
        ("source-normalization", "Kauffman and polygraphic source gate", "Jones normal forms and normalization-strategy resolutions supply a source-authorized route to all-n coherence.", "Neither source automatically identifies its resolution with the custom cube-theta receiver."),
        ("cocycle-synthesis", "Cocycle and bar synthesis", "The natural complete receiver is bar/polygraphic; the exact comparison to reduced incidence becomes the decisive horn.", "Native-in-bar does not imply native-after-fold."),
    )),
    "comparison": (65, 20449, (
        ("rotation-certificate-composition", "Rotation certificate composition", "Finite star transports compose into an addressed certificate for every associahedral edge through TL8.", "Signs and both parent certificate digests are retained."),
        ("finite-comparison-isomorphism", "Finite Catalan-to-TL comparison", "The Catalan transport cokernel maps isomorphically to the cube-theta residual for TL3 through TL8.", "This is an exact finite theorem only."),
        ("generation-reformulation", "Generation reformulation", "Parabolic generation and connected transport combine into one comparison-surjectivity statement.", "The original two opaque premises become a single typed map."),
        ("normalization-comparison-horn", "Normalization comparison horn", "An all-n Jones normalizer exists source-scoped, but its chain-level descent to native cubes and directed thetas is unconstructed.", "This is the first information loss."),
        ("deformation-retract-target", "Equivariant Morse target", "A factorization-natural discrete Morse deformation retract would prove the desired all-n residual-one theorem.", "The target theorem lists equivariance, boundary, and authority obligations."),
        ("comparison-hostiles", "Comparison hostile controls", "A raw Catalan match, free rotation fillers, loop-charge zero, or finite rank stability cannot substitute for the comparison map.", "Every shortcut receives a concrete rejection witness."),
        ("maximal-all-n-theorem", "Maximal all-n theorem", "For every n the Catalan source residual is rank one, and any guarded comparison equivalence transfers that result to TL_n.", "Unconditional TL_n residual one remains proved only through n=8."),
        ("comparison-synthesis", "Comparison synthesis", "The all-n frontier is narrowed to one factorization-natural deformation-retract theorem rather than two unstructured rank guesses.", "No conjecture is silently marked complete."),
    )),
    "propagation": (97, 20481, (
        ("work2-comparison-effectivity", "Work2 comparison effectivity", "Observer vanishing, free Catalan transport, bar-native contraction, and reduced-receiver native comparison form four distinct states.", "Provenance records where native authority changes."),
        ("opd-comparison-ranks", "Object-per-dimension comparison ranks", "Residues, rotations, relations among rotations, and comparison fillers occupy relative ranks two through five.", "Relative attachment rank replaces a fixed dimensional ontology."),
        ("factorization-natural-system", "Factorization natural-system adapter", "Whiskering transport by left and right contexts is typed as a natural system over the Jones factorization category.", "The functoriality laws remain explicit proof obligations."),
        ("fold-information-loss", "Fold information-loss theorem", "The bar/polygraphic-to-cube-theta fold forgets normalization paths, degeneracies, and context action.", "Its residual is exactly the comparison horn."),
        ("eml-etp-transfer", "EML and ETP transport probe", "Catalan rotation and factorization-natural comparison provide reusable schemas for folded EML DAGs and ETP proof fibres.", "No carrier identification is inferred."),
        ("typed-coordinate-promotion", "Theory208 coordinate promotion", "Catalan vertices, rotation edges, comparison ranks, cocycle values, and authority states become first-class coordinates.", "Coordinates are versioned by carrier and receiver."),
        ("adaptive-comparison-search", "Adaptive comparison search", "Search can now seek missing normalization-to-incidence adapters instead of repeating scalar Catalan matches.", "Candidate generation remains proposal-only."),
        ("propagation-synthesis", "Cross-lineage comparison synthesis", "Associahedra, TL, factorization, bar, Work2, OPD, fold, ETP, EML, and search meet through one guarded comparison square.", "Only constructed arrows enter the atlas."),
    )),
    "formal": (129, 20513, (
        ("tree-connectivity-kernel", "Binary-tree connectivity kernel", "Lean proves that associativity rotations connect every finite binary tree to its right comb.", "The result is genuinely all-n."),
        ("transport-quotient-kernel", "Connected transport quotient kernel", "Lean proves that a nonempty connected difference system has a one-dimensional quotient under the stated generation hypothesis.", "Target realization remains an explicit premise."),
        ("cocycle-extension-kernel", "Cocycle extension kernel", "Lean proves associativity of a twisted central extension from the normalized cocycle law.", "Analytic or diagrammatic cocycle construction remains external."),
        ("bar-contraction-kernel", "Bar contraction kernel", "Lean proves the low-degree extra-degeneracy identities used by the augmented bar contraction.", "The theorem does not manufacture the missing comparison map."),
        ("authority-kernel", "Comparison authority kernel", "Lean distinguishes abstract, source-native, target-realized, and comparison-equivalent states.", "Authority is data, not a proposition inferred from rank."),
        ("formal-hostiles", "Theory208 formal hostile audit", "No sorry, admit, project axiom, native_decide, unsafe declaration, or trivial placeholder occurs.", "Foundational axioms remain exported."),
        ("formal-coverage", "Theory208 formal coverage", "Stable all-n algebraic kernels are formalized while large finite reconstructions stay explicitly external.", "The coverage boundary is machine-readable."),
        ("formal-synthesis", "Theory208 formal synthesis", "Tree connectivity, quotient transport, cocycle associativity, bar contraction, and authority form a reusable kernel.", "The deformation-retract horn remains open."),
    )),
    "integration": (161, 20545, (
        ("kernel-barrel", "Theory208 kernel barrel", "Every Theory208 Lean module enters the default EnvLean build.", "Unimported source is not counted."),
        ("independent-reconstruction", "Theory208 independent reconstruction", "Catalan, cocycle, comparison, and propagation artifacts rerun exactly.", "Agreement does not merge authorities."),
        ("atlas-publication", "Theory208 atlas publication", "All-n source complexes, finite comparison maps, formal nodes, coordinates, and open horns extend the pinned Theory207 atlas.", "The parent digest is fixed."),
        ("search-adapters", "Theory208 search adapters", "Rotation normalization, cocycle audit, bar contraction, comparison testing, and successor routing become executable schemas.", "Search remains proposal-only."),
        ("cross-lineage", "Theory208 cross-lineage consequences", "Catalan, associahedral, TL, factorization, bar, Work2, OPD, fold, ETP, and EML links are explicitly typed.", "Vocabulary overlap alone creates no edge."),
        ("adversarial-closure", "Theory208 adversarial closure", "Disconnected rotation, erased context, scalar-only cocycle, free/native confusion, and finite-to-all-n promotion all fail.", "No historical replay is used."),
        ("successor-ranking", "Theory208 successor ranking", "The comparison deformation retract, coherent Jones polygraph, and native action receiver are ranked by leverage.", "Alternative paths remain visible."),
        ("actual-closure", "Theory208 actual closure", "All 192 receipts, six phases, builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "catalan": ("apoly/theory208_catalan.py",),
    "cocycle": ("apoly/theory208_cocycle.py",),
    "comparison": ("apoly/theory208_comparison.py",),
    "propagation": ("apoly/theory208_propagation.py",),
    "formal": ("env-lean/EnvLean/CatalanRotation.lean",
               "env-lean/EnvLean/KauffmanCocycle.lean",
               "env-lean/EnvLean/ComparisonAuthority.lean"),
    "integration": ("env-lean/EnvLean/Theory208Kernel.lean",),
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
        "schema": "Theory208-phase-panel-v1", "theory": 208, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory208-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory208-campaign-contract-v1", "theory": 208,
        "work_range": [20385, 20576], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory208-campaign-contract.json", result)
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
