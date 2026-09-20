#!/usr/bin/env python3
"""Theory212 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory212_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "cylinder": (1, 21153, (
        ("edge-fibre-prisms", "Signed edge-fibre prisms", "Every signed edge-fibre difference receives an addressed degree-two prism in the augmented receiver.", "The prism is native only in SignedCollisionCylinder and retains its fibre-base gauge."),
        ("witness-collision-coherence", "Witness-collision coherences", "Suspended face-fibre differences have boundaries corrected by the edge-kernel differential.", "The cone sign is reconstructed over the integers."),
        ("corrected-theta-lifts", "Corrected theta lifts", "Every missing coarse theta boundary receives a fine section plus an explicit collision correction.", "A coarse target is never declared lifted from surjectivity alone."),
        ("collision-barrels", "Collision barrels", "Every remaining degree-three fibre difference has the closed rank-four boundary r-h2d(r).", "Raw fibre differences need not be cycles; the correction is mandatory."),
        ("explicit-kernel-homotopy", "Explicit collision-kernel homotopy", "The augmented fold kernel satisfies dh+hd=id through degree three on an integral addressed basis.", "Homotopy data, not rank cancellation, supplies acyclicity authority."),
        ("cylinder-homology", "Collision-cylinder homology", "The augmented TL3--TL7 receivers recover coarse H0--H3 and have vanishing H4.", "Direct lower-rank elimination cross-checks the structural computation."),
        ("cylinder-authority", "Collision-cylinder receiver authority", "Augmented-native cells remain distinct from cells native in the unaugmented TL action.", "Receiver identity is part of every claim."),
        ("cylinder-synthesis", "Collision-cylinder synthesis", "The occurrence/incidence fold becomes an explicit integral homotopy equivalence through degree three.", "Missing theta targets and collision homology are repaired by one coherent construction."),
    )),
    "shells": (33, 21185, (
        ("mixed-shell-incidence", "Mixed-shell incidence classification", "Every TL5--TL7 residual representative receives a connected incidence-resolved support signature.", "Basis address, facet type, face multiplicity, and relative status remain explicit."),
        ("small-core-homology", "Small-core homology sphere", "The eight-facet TL5 mixed shell is absolutely closed with homology (1,0,0,1).", "This is a boundary-shape theorem, not a four-ball constructor."),
        ("small-core-symmetry", "Small-core incidence symmetry", "The colored rank-zero/rank-two facet-incidence automorphism group has order twenty-four.", "Raw coefficient stabilizers are not called oriented cellular automorphisms."),
        ("large-core-obstruction", "Large-core H2 obstruction", "The thirty-facet TL5 support is closed but has H2 of rank four.", "It fails the homology-sphere necessity for one regular four-cell."),
        ("even-relative-core", "Even relative core", "The TL6 residual has a twelve-face deep boundary and relative homology (0,0,1,1).", "Relative and absolute filling questions remain separate."),
        ("planar-corner-contexts", "Planar corner contexts", "Four extreme cap/cup insertions define complete signed chain maps and preserve native d4 cells.", "The result is finite-exact for TL5->TL7 and TL6->TL8."),
        ("context-orbit-ranks", "Context-orbit ranks", "Complete contexts span 8/20 odd and 4/10 even residual classes; local contexts span 12/20 and 4/10.", "The remaining ranks eight and six are retained as primitive complements."),
        ("shell-context-synthesis", "Shell/context synthesis", "The finite factor-ten pattern splits into transported cores and a nontrivial unexplained complement.", "No recurrence theorem or filler is inferred from matching profiles."),
    )),
    "totalizer": (65, 21217, (
        ("native-d4-relift", "Native d4 relift", "Every native four-cube and theta prism lifts across the collision cylinder by s3(z)-h2d s3(z).", "The lifted boundary is closed and retains its declared coarse image."),
        ("vertical-horizontal-split", "Vertical/horizontal split", "Collision barrels are vertical kernel cells while lifted native d4 boundaries carry horizontal coarse semantics.", "The two kinds of rank-four cell are never identified."),
        ("totalizer-homology", "Collision/native totalizer homology", "The totalizer reproduces the completed coarse H0--H4 profile through TL7.", "Its boundary rank is the sum of vertical barrel rank and horizontal coarse d4 rank."),
        ("rank-five-localization", "Rank-five localization", "All surviving totalizer H4 comes from coarse relations among native four-cells.", "The collision layer contributes no top homology."),
        ("mixed-admission-audit", "Mixed-filler admission audit", "Support closure, homology, and filler provenance are checked separately for all core candidates.", "No mixed residual shell passes native admission."),
        ("formal-shell-counterfactual", "Formal shell counterfactual", "Free attachment of the small shell and its contexts has a separately computed hypothetical profile.", "Counterfactual Betti numbers are not published as actual results."),
        ("Work2-totalizer-ladder", "Work2 totalizer ladder", "Observer-zero, free-fill, boundary-admissible, augmented-native, and original-native states remain distinct.", "Coincident scalar homology cannot coerce effectivity authority."),
        ("totalizer-synthesis", "Collision/native totalizer synthesis", "Fold repair and native higher completion commute after explicit homotopy correction.", "Mixed coarse residuals and rank-five obligations remain visible."),
    )),
    "propagation": (97, 21249, (
        ("typed-coordinates-212", "Theory212 typed coordinates", "Cylinder counts, shell homology, context ranks, complements, and totalizer profiles become guarded coordinates.", "Carrier, receiver, coefficients, and version are mandatory."),
        ("Work2-collision-ladder", "Work2 collision ladder", "The new receiver supplies a positive augmented-native filler example without rewriting original authority.", "Free and native attachments remain incomparable across receivers."),
        ("OPD-vertical-horizontal", "Object-per-dimension vertical/horizontal ranks", "Ordinary degree, collision suspension, relative stratum, context position, and authority form independent axes.", "No scalar real or integer dimension replaces the multigrading."),
        ("fold-resolution", "Fold resolution", "The first information loss of the occurrence fold now has an explicit integral resolution and contraction.", "Horizontal coarse homology is deliberately preserved."),
        ("poly-context-factorization", "Poly/factor context decomposition", "Planar contexts factor part of residual H3 into core orbits plus a measured primitive complement.", "The complement is not assumed irreducible."),
        ("ETP-EML-cylinder-guard", "ETP/EML cylinder guard", "The collision-cylinder recipe transfers only to signed basis folds with native witness boundaries.", "DAG similarity alone supplies no adapter."),
        ("search-schemas-212", "Theory212 executable search schemas", "Sixteen schemas expose cylinder construction, shell classification, context orbits, and admission audits.", "Search remains abductive and cannot promote cells."),
        ("propagation-synthesis-212", "Theory212 propagation synthesis", "Vertical repair, horizontal completion, context transport, and authority meet in one guarded atlas chart.", "Only verified arrows enter the relation complex."),
    )),
    "formal": (129, 21281, (
        ("cone-contraction-kernel", "Cone contraction kernel", "Lean proves the low-degree signed cone formulas and dh+hd identities over additive commutative groups.", "Concrete finite matrices remain separately reconstructed."),
        ("barrel-boundary-kernel", "Barrel boundary kernel", "Lean proves that r-h2d(r) is closed and supplies the degree-three contraction identity.", "Cycle premises and homotopy laws are explicit fields."),
        ("corrected-lift-kernel", "Corrected lift kernel", "Lean proves a section boundary corrected by h2d is a cycle with unchanged quotient image.", "Surjectivity does not select a section automatically."),
        ("totalizer-rank-kernel", "Totalizer rank kernel", "Lean proves the abstract vertical/horizontal homology and rank decomposition contracts the fold kernel.", "Finite cardinal ranks enter only through typed hypotheses."),
        ("support-authority-kernel", "Support authority kernel", "Lean distinguishes a cycle, a homology-sphere certificate, a free filler, and a native filler.", "Necessary boundary tests cannot construct provenance."),
        ("context-authority-kernel", "Context authority kernel", "Lean distinguishes global chain maps from support-local maps and tracks receiver-preserving transport.", "Partial maps cannot be coerced to functors."),
        ("primitive-complement-kernel", "Primitive complement kernel", "Lean records that a proper context span leaves a positive residual without naming its representation type.", "Finite subtraction is not an irreducibility theorem."),
        ("formal-synthesis-212", "Theory212 formal synthesis", "Collision contraction, corrected lifts, shell authority, and context scope form a reusable formal kernel.", "No placeholder proof or project axiom is accepted."),
    )),
    "integration": (161, 21313, (
        ("kernel-barrel-212", "Theory212 kernel barrel", "Every Theory212 Lean module enters the default build and machine-readable export.", "Unimported declarations do not count."),
        ("independent-reconstruction-212", "Theory212 independent reconstruction", "Cylinder, shell, totalizer, and propagation clients rerun from pinned Theory211 parents.", "Historical Work replay is not used."),
        ("atlas-publication-212", "Theory212 atlas publication", "The append-only atlas gains collision cylinders, shell types, context orbits, and primitive complements.", "Theory211 remains pinned and reconstructible."),
        ("search-adapters-212", "Theory212 search adapters", "Collision repair, context enumeration, support homology, and admission audit become executable grammar schemas.", "Search proposes; proof authority adjudicates."),
        ("cross-lineage-212", "Theory212 cross-lineage consequences", "Work2, OPD, fold, poly/factorization, and guarded ETP/EML receive explicit consequences.", "Vocabulary overlap creates no edge."),
        ("adversarial-closure-212", "Theory212 adversarial closure", "Rank matches without homotopy, sphere homology without filler, and local contexts without global maps all fail.", "No automatic promotion occurs."),
        ("successor-ranking-212", "Theory212 successor ranking", "Horizontal rank-five cells, mixed filler provenance, and primitive complements lead the next frontier.", "Alternative routes remain retained."),
        ("actual-closure-212", "Theory212 actual closure", "All receipts, formal builds, reconstructions, controls, and atlas artifacts close at semantic phase boundaries.", "The campaign publishes one coherent mathematical state."),
    )),
}


MODULES = {
    "cylinder": ("apoly/theory212_math.py", "apoly/theory212_collision.py"),
    "shells": ("apoly/theory212_math.py", "apoly/theory212_shells.py"),
    "totalizer": ("apoly/theory212_math.py", "apoly/theory212_completion.py"),
    "propagation": ("apoly/theory212_propagation.py",),
    "formal": ("env-lean/EnvLean/CollisionCylinder.lean",
               "env-lean/EnvLean/MixedShellAuthority.lean",
               "env-lean/EnvLean/Theory212Kernel.lean"),
    "integration": ("env-lean/Theory212Export.lean",),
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
        "schema": "Theory212-phase-panel-v1", "theory": 212, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory212-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory212-campaign-contract-v1", "theory": 212,
        "work_range": [21153, 21344], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory212-campaign-contract.json", result)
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
