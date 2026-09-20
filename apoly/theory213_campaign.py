#!/usr/bin/env python3
"""Theory213 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory213_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "rankfive": (1, 21345, (
        ("global-relative-d4", "Global-to-relative d4 registry", "Native rank-four facets are first registered globally and only then projected to the relative carrier.", "Deep facets remain part of each higher attachment certificate even when their relative chains vanish."),
        ("native-five-cubes", "Native five-cube completion", "Five mutually commuting operations construct addressed ten-facet five-cubes whenever the complete global boundary exists.", "Orientation is solved against the global d4 matrix before relative projection."),
        ("theta-square-cells", "Theta-by-square five-cells", "A theta relation transported across two commuting operations constructs a seven-facet mixed five-cell.", "Four theta-prism and three four-cube facets form the complete global boundary."),
        ("relative-rank-five", "Relative rank-five reduction", "The native family has ranks 14 and 340 for TL6 and TL7 and reduces H4 to ranks eight and twelve.", "The result is exact over the integers for the finite addressed clients."),
        ("strict-receiver-loss", "Strict receiver information loss", "Deleting deep facets before incidence loses all TL6 five-cells and most of the TL7 family.", "This is an explicit object-per-dimension counterexample to premature rank projection."),
        ("rank-six-obligation", "Rank-six obligation", "The TL7 native d5 matrix has a rank-thirty-six integral kernel.", "A closed dependence is retained as an H5 obligation and is not called a native six-cell."),
        ("primitive-H4-representatives", "Primitive H4 representatives", "Integral echelon reduction produces eight and twelve explicit residual H4 representatives.", "Quotient bases remain addressed combinations of native d4 cells."),
        ("rank-five-synthesis", "Rank-five synthesis", "Horizontal completion separates constructed five-cells, residual H4, and emergent H5 in one relative incidence theorem.", "No remaining class is promoted without a native constructor."),
    )),
    "shell": (33, 21377, (
        ("theta-tetrahedron-incidence", "Theta-tetrahedron incidence", "The TL5 eight-facet shell consists of a K4 of cubes and four independent theta facets with complementary three-cube neighborhoods.", "The split incidence graph determines a canonical tetrahedral indexing."),
        ("shell-s4-action", "Shell S4 action", "Every permutation of the four cubes uniquely permutes theta facets and gives all twenty-four colored incidence automorphisms.", "The action is reconstructed combinatorially rather than inferred from a group-order coincidence."),
        ("shell-boundary-necessity", "Shell boundary necessity", "The shell is an oriented integral homology three-sphere and passes necessary boundary tests for a four-cell.", "Homology and symmetry still do not manufacture a filler."),
        ("native-filler-provenance", "Native filler provenance audit", "No registered four-cube or theta-prism has the eight-facet shell as its addressed boundary.", "The shell is a new-constructor obligation, not a hidden old cell."),
        ("primitive-context-support", "Primitive context support", "Residual H4 representatives are measured against inherited planar-context spans without assuming irreducibility.", "Support, orbit span, and complement rank are separate coordinates."),
        ("rank-five-support-signatures", "Rank-five support signatures", "Constructed d5 boundaries and primitive H4 classes receive facet-type and deep-facet support profiles.", "Coincident ranks do not identify support geometries."),
        ("Work2-shell-ladder", "Work2 shell ladder", "Observer vanishing, boundary admissibility, free filling, and native filling remain four distinct shell states.", "The theta-tetrahedron currently reaches boundary admissibility only."),
        ("shell-context-synthesis-213", "Shell and context synthesis", "The rank-five theorem sharpens the old shell and context frontier into explicit constructor and representation obligations.", "Both promising paths remain open and independently addressable."),
    )),
    "mellin": (65, 21409, (
        ("MellinBarnesPacket", "Mellin--Barnes packet", "A convention-tagged packet retains ordered gamma occurrences, cancellations, pole lattices, contour, Log branch, and convergence guards.", "Semantic equality is never inferred from an untyped parameter tuple."),
        ("FoxHPacket", "Fox H packet", "Fox H is represented as a Mellin--Barnes semantic macrocell with positive rational slopes and four ordered factor blocks.", "It is not added to finite EML syntax."),
        ("MeijerGPacket", "Meijer G specialization", "Unit gamma slopes define a guarded Meijer G subtype of Fox H.", "The specialization is structural and convention-preserving."),
        ("exponential-specialization", "Exponential specialization", "The packet H_0,1^1,0 with bottom parameter (0,1) numerically and structurally recovers exp(-z).", "Independent contour and elementary evaluations agree within declared quadrature tolerance."),
        ("MittagLeffler-specialization", "Mittag--Leffler specialization", "A guarded H_1,2^1,1 packet recovers E_beta(-z) for the tested fractional client.", "The comparison uses an independent convergent power series."),
        ("pole-lattice-incidence", "Pole-lattice incidence", "Exact rational pole lattices and collisions become addressed factor-to-pole incidences.", "Occurrence multiplicity survives coincident pole values."),
        ("EML-boundary-role", "EML boundary role", "EML supplies the branch-aware local term exp(-s Log z) while Fox H supplies global contour semantics.", "The two representations are complementary, not reductively identified."),
        ("Mellin-packet-synthesis", "Mellin packet synthesis", "Elementary syntax, gamma factorization, pole geometry, and contour authority meet in one guarded receiver.", "Analytic continuation beyond verified chambers remains open."),
    )),
    "contour": (97, 21441, (
        ("contour-transfer-law", "Contour transfer law", "An admissible oriented contour move changes a Mellin--Barnes value by the signed sum of crossed residues.", "Branch, endpoints, decay, and boundary-pole guards are explicit hypotheses."),
        ("contour-deformation-complex", "Contour deformation complex", "Contours, admissible strips, crossed poles, and commuting deformations form an addressed typed complex.", "Incidence records orientation and pole occurrence rather than only scalar totals."),
        ("Work2-contour-ladder", "Work2 contour ladder", "Formal homotopy, admissible deformation, and native analytic transfer are separated by explicit witnesses.", "A drawn deformation is not automatically an analytic one."),
        ("higher-pole-residue-jets", "Higher-pole residue jets", "A pole of order r requires the (r-1)-jet of the regular factor to determine its residue.", "Multiplicity is thereby coupled to the established higher-jet lineage."),
        ("multiplicity-aware-fold", "Multiplicity-aware gamma fold", "Repeated gamma occurrences may fold only when multiplicity and residue-jet data remain in the residual.", "Erasing multiplicity changes the double-pole residue."),
        ("Mellin-convolution-gluing", "Mellin convolution gluing", "Compatible Mellin packets glue by concatenating factor occurrences and multiplying transforms.", "Contour intersection and convergence chambers are mandatory."),
        ("tropical-pole-walls", "Tropical pole walls", "Pole collisions and contour-separation failures define typed chamber walls in parameter space.", "Wall crossing records residue activation rather than asserting a global formula."),
        ("contour-jet-synthesis", "Contour and jet synthesis", "Work2 authority, factor folds, higher jets, and polyhedral chambers jointly control Mellin--Barnes deformation.", "Hostile projections expose every essential field."),
    )),
    "spectral": (129, 21473, (
        ("heat-atom-Mellin", "Heat atom Mellin client", "The Mellin transform of exp(-lambda t) is Gamma(s) lambda^-s in its guarded half-plane.", "Independent real quadrature cross-checks the analytic formula."),
        ("fractional-kernel-client", "Fractional kernel client", "The Mittag--Leffler packet supplies a typed fractional-evolution kernel adjacent to RDIC spectral receivers.", "No unproved semigroup or positivity property is imported."),
        ("trace-spectral-interface", "Trace-spectral interface", "Indexed heat traces map to sums or measures of Mellin packets without being collapsed to one finite Fox H packet.", "Trace class and exchange-of-integral guards remain external obligations."),
        ("spectral-zeta-interface", "Spectral zeta interface", "Mellin poles, heat asymptotics, and zeta residues receive a common factor/pole address language.", "Meromorphic continuation is source- or client-scoped."),
        ("RDIC-Mellin-observer", "RDIC Mellin observer", "Real trace-rank spectral distributions can expose Mellin moments through a guarded observer adapter.", "The adapter preserves integer incidence degree separately from real trace rank."),
        ("cross-lineage-Mellin", "Cross-lineage Mellin consequences", "Factorization, fold, Work2, OPD, EML, poly/tropical, spectral, and reflective search receive explicit typed arrows.", "Path-integral reach remains a proposal rather than a theorem."),
        ("typed-Mellin-coordinates", "Typed Mellin coordinates", "Factor counts, slopes, pole multiplicities, chambers, branches, and specialization errors become first-class coordinates.", "Search must match convention and guard fibres."),
        ("spectral-integration-synthesis", "Spectral integration synthesis", "Fox H becomes the first substantial global analytic macrocell connected to the unified atlas.", "Its authority is partitioned into exact combinatorial and numerical analytic components."),
    )),
    "formal": (161, 21505, (
        ("relative-projection-kernel", "Relative projection kernel", "Lean separates a global boundary certificate from its relative projection and proves closure descends.", "Vanishing target facets are not deleted from provenance."),
        ("rank-five-rank-kernel", "Rank-five rank kernel", "Lean proves reusable rank-nullity consequences for adding a higher boundary map.", "Finite matrix values remain independently reconstructed."),
        ("residue-jet-kernel", "Residue jet kernel", "Lean formalizes finite jet order and the multiplicity-minus-one requirement at higher poles.", "Complex analysis itself remains source-scoped."),
        ("packet-authority-kernel", "Packet authority kernel", "Lean distinguishes structural packets, admissible contours, verified evaluations, and native transfer laws.", "No Boolean validation field is treated as a proof of analysis."),
        ("multiplicity-fold-kernel", "Multiplicity fold kernel", "Lean records that multiplicity-forgetting projections cannot preserve all residue observers.", "A concrete double-pole witness supplies non-equivalence."),
        ("Mellin-gluing-kernel", "Mellin gluing kernel", "Lean proves factor-list concatenation laws and guard intersection bookkeeping.", "Integral exchange remains an explicit analytic premise."),
        ("typed-coordinate-kernel-213", "Theory213 typed authority kernel", "Lean distinguishes exact, numerical, source-scoped, proposal, and open authority tags.", "Kernel-checked declarations never upgrade external analytic claims."),
        ("formal-synthesis-213", "Theory213 formal synthesis", "Relative incidence and Mellin packet bookkeeping form a reusable axiom-clean formal shadow.", "No placeholder proof or project axiom is accepted."),
    )),
    "publication": (193, 21537, (
        ("kernel-barrel-213", "Theory213 kernel barrel", "Every Theory213 Lean module enters the default build and a machine-readable export.", "Unimported declarations do not count."),
        ("independent-reconstruction-213", "Theory213 independent reconstruction", "Rank-five, shell, Mellin, contour, and spectral clients rerun from pinned Theory212 parents.", "Historical Work replay is not used."),
        ("atlas-publication-213", "Theory213 atlas publication", "The append-only atlas gains relative rank-five and Mellin--Barnes charts with typed cross-lineage incidences.", "Theory212 remains pinned and reconstructible."),
        ("search-adapters-213", "Theory213 search adapters", "Higher attachment, pole incidence, contour transfer, multiplicity folds, and spectral interfaces become executable schemas.", "Search proposes; proof authority adjudicates."),
        ("cross-lineage-closure-213", "Theory213 cross-lineage closure", "Rank-five incidence and analytic Mellin packets strengthen both geometric and semantic sides of the unified theory.", "Shared vocabulary alone creates no edge."),
        ("adversarial-closure-213", "Theory213 adversarial closure", "Premature relative deletion, unsigned residues, erased multiplicity, branch loss, and unjustified contour motion all fail.", "No automatic promotion occurs."),
        ("successor-ranking-213", "Theory213 successor ranking", "Residual H4/H5, theta-tetrahedron provenance, analytic Fox H chambers, and spectral measures lead the next frontier.", "Alternative routes remain retained."),
        ("actual-closure-213", "Theory213 actual closure", "All receipts, formal builds, reconstructions, controls, and atlas artifacts close at semantic phase boundaries.", "The campaign publishes one coherent mathematical state."),
    )),
}


MODULES = {
    "rankfive": ("apoly/theory213_math.py", "apoly/theory213_rankfive.py"),
    "shell": ("apoly/theory213_shell.py",),
    "mellin": ("apoly/theory213_mellin.py",),
    "contour": ("apoly/theory213_contour.py",),
    "spectral": ("apoly/theory213_spectral.py",),
    "formal": ("env-lean/EnvLean/RelativeRankFive.lean", "env-lean/EnvLean/MellinPacket.lean",
               "env-lean/EnvLean/Theory213Kernel.lean"),
    "publication": ("env-lean/Theory213Export.lean", "apoly/theory213_publication.py"),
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
        "schema": "Theory213-phase-panel-v1", "theory": 213, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory213-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory213-campaign-contract-v1", "theory": 213,
        "work_range": [21345, 21568], "claim_count": 224,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory213-campaign-contract.json", result)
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
