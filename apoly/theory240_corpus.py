#!/usr/bin/env python3
"""Immutable source ledger for the conditioned Theory 240 corpus packets."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from theory240_common import (
    ROOT,
    digest,
    file_digest,
    finalize_panel,
    load,
    seal,
    valid_digest,
    write_json,
)


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def source_pin(
    *,
    key,
    paper,
    title,
    packet,
    lane,
    locator,
    hypotheses,
    output,
    boundary,
    reported_prefix=None,
):
    """Pin one already-mirrored archive without widening the reading scope."""
    directory = MIRROR / key
    metadata = next(
        (candidate for candidate in (directory / "metadata.md", directory / "metadata.json") if candidate.exists()),
        None,
    )
    row = {
        "paper": paper,
        "mirror_key": key,
        "title": title,
        "packet": packet,
        "lane": lane,
        "read_only_path": f"../poly-assist/sources/arxiv/{key}",
        "source_archive_path": f"../poly-assist/sources/arxiv/{key}/source.tar",
        "source_tar_sha256": file_digest(directory / "source.tar"),
        "locator": locator,
        "hypotheses": hypotheses,
        "source_output": output,
        "adapter_boundary": boundary,
        "authority": "pinned primary-source statement, source-scoped; no automatic promotion",
    }
    if metadata is not None:
        row["metadata_path"] = f"../poly-assist/sources/arxiv/{key}/{metadata.name}"
        row["metadata_sha256"] = file_digest(metadata)
    if reported_prefix is not None:
        row["packet_reported_sha256_prefix"] = reported_prefix
    return row


def rejected_pin(*, key, paper, title, locator, decision, reason, falsifier, kind):
    directory = MIRROR / key
    return {
        "paper": paper,
        "mirror_key": key,
        "title": title,
        "kind": kind,
        "decision": decision,
        "read_only_path": f"../poly-assist/sources/arxiv/{key}",
        "source_archive_path": f"../poly-assist/sources/arxiv/{key}/source.tar",
        "source_tar_sha256": file_digest(directory / "source.tar"),
        "locator": locator,
        "reason": reason,
        "cheapest_falsifier": falsifier,
        "authority": "bounded source rejection; no claim beyond this pinned archive",
    }


def targeted_sources():
    semistable_packet = "same-collision-semistable-LMHS"
    wall_packet = "wall-replacement-surprise"
    categorical_packet = "relative-Orlov-Walker-PV-skeptic"
    return [
        source_pin(
            key="2510.12762v1",
            paper="2510.12762v1",
            title="The Motivic Picard--Lefschetz Formula",
            packet=semistable_packet,
            lane="quasi-homogeneous semistable model",
            locator="source/picard-lefschetz.tex:500-529,958-969,1033-1057,2285-2331",
            hypotheses="the pinned weighted/quasi-homogeneous hypotheses, base change, and proper modification must be checked on the named collision",
            output="a proper semistable receiver and motivic variation formula under those hypotheses",
            boundary="does not prove that an exceptional prelog class is nonzero or algebraic in the required vanishing direction",
        ),
        source_pin(
            key="2306.13038v2",
            paper="2306.13038v2",
            title="Limits of Hodge structures with quasi-unipotent monodromies",
            packet=semistable_packet,
            lane="finite-monodromy LMHS",
            locator="source/main.tex:115-190,234-255",
            hypotheses="quasi-unipotent local monodromy with the stated eigenspace and limit conventions",
            output="a coefficient- and eigenspace-sensitive limiting Hodge structure",
            boundary="a finite-monodromy limit is not an algebraic-cycle lift",
        ),
        source_pin(
            key="2605.05782v1",
            paper="2605.05782v1",
            title="Thom-Sebastiani Theorem for Hodge Modules",
            packet=semistable_packet,
            lane="mixed-Hodge-module Thom--Sebastiani",
            locator="source/TS0n.tex:1262-1300,1330-1339,1581-1588",
            hypotheses="the summands, eigenvalues, shifts, and Tate conventions must be retained",
            output="a source-backed Thom--Sebastiani decomposition on the selected vanishing packet",
            boundary="does not identify the full octic vanishing carrier with a cycle lattice",
        ),
        source_pin(
            key="0810.4896v3",
            paper="0810.4896v3",
            title="Vanishing cycle sheaves of one-parameter smoothings and quasi-semistable degenerations",
            packet=semistable_packet,
            lane="can/Var and quasi-semistable nearby cycles",
            locator="source/main.tex:522-559",
            hypotheses="the selected eigenvalue and quasi-semistable smoothing conventions are fixed",
            output="typed can/Var arrows for the non-unipotent nearby/vanishing packet",
            boundary="can and Var cannot be replaced by an unnamed inverse specialization",
        ),
        source_pin(
            key="1610.07295v4",
            paper="1610.07295v4",
            title="Thom-Sebastiani theorems for filtered D-modules and for multiplier ideals",
            packet=semistable_packet,
            lane="filtered Thom--Sebastiani",
            locator="source/main.tex:204-230",
            hypotheses="filtered D-module hypotheses and the paper's indexing conventions",
            output="a filtration-sensitive tensor comparison",
            boundary="does not supply a Chow specialization or relative regulator",
        ),
        source_pin(
            key="2509.00984v1",
            paper="2509.00984v1",
            title="Hodge-Grothendieck classes and monodromy invariants of nearby cycles sheaves",
            packet=semistable_packet,
            lane="local invariant cycles",
            locator="source/monnear.tex:307-385",
            hypotheses="proper degeneration and the stated nearby-cycle/monodromy setting",
            output="surjectivity from central cohomology to monodromy-invariant limiting cohomology",
            boundary="cohomological surjectivity does not make a chosen lift algebraic",
        ),
        source_pin(
            key="1810.03131v2",
            paper="1810.03131v2",
            title="Semistable reduction in characteristic 0",
            packet=wall_packet,
            lane="semistable infrastructure",
            locator="source/semistable_reduction_final.tex:828-900",
            hypotheses="dominant finite-type morphism in characteristic zero with the stated quasi-excellence and boundary data",
            output="alteration/modification to a semistable pair, preserving an already semistable open",
            boundary="infrastructure only; it manufactures no cycle",
        ),
        source_pin(
            key="1911.08930v3",
            paper="1911.08930v3",
            title="Prelog Chow rings and degenerations",
            packet=wall_packet,
            lane="prelog Chow obstruction",
            locator="source/PrelogChowRingsRevision.tex:545-870",
            hypotheses="regular total space and reduced SNC special fibre; ramified variants are modulo torsion",
            output="generic Chow classes specialize to component tuples compatible on every double stratum",
            boundary="the prelog condition is necessary, not a converse lifting theorem",
        ),
        source_pin(
            key="1704.04779v2",
            paper="1704.04779v2",
            title="Specialization of cycles and the K-theory elevator",
            packet=wall_packet,
            lane="K-theory elevator",
            locator="source/Kelevator082418.tex:873-1032,1191-1324,1515-1705",
            hypotheses="regular proper generically smooth family, controlled extension, SNC/hypercover data, and regulator hypotheses",
            output="higher-weight specializations and regulator detection of an already constructed generic cycle",
            boundary="the specialization direction is not a generic-cycle existence theorem",
        ),
        source_pin(
            key="1809.05633",
            paper="1809.05633 mirror-key",
            title="Limits and Singularities of Normal Functions",
            packet=wall_packet,
            lane="explicit K-theory elevator",
            locator="source/Limits_and_Singularities_of_Normal_Functions.tex:267-331,1080-1210",
            hypotheses="the explicit plane-arrangement family, successive blowups, divisor cancellation, and regulator nonvanishing",
            output="ordinary exceptional cycle families obtained as boundaries of explicit higher precycles",
            boundary="the demonstrated carrier is a threefold family, not an octic fourfold; the dimension/codimension return is missing",
        ),
        source_pin(
            key="1412.0385v3",
            paper="1412.0385v3",
            title="Relative cycles with moduli and regulator maps",
            packet=wall_packet,
            lane="cycles with modulus",
            locator="source/relchow-Sept2017-final-JIMJ.tex:541-605,692-711,1159-1177,1527-1575",
            hypotheses="effective Cartier modulus, proper face intersection, and the normalization divisor inequality",
            output="relative cycle complexes and de Rham/Deligne regulator maps with typed functoriality",
            boundary="controls a supplied cycle but does not produce or lift one",
        ),
        source_pin(
            key="2407.05177v3",
            paper="2407.05177v3",
            title="Algebraic cycles and Hitchin systems",
            packet=wall_packet,
            lane="proper correspondence specialization",
            locator="source/Motive_Hitchin.tex:242-314,898-958,1772-1867",
            hypotheses="proper smooth families and an actual generic relative correspondence; projector results add compactified-Jacobian hypotheses",
            output="specialization of an already existing correspondence and its iso/zero cohomological action",
            boundary="generic-to-special only and strongly carrier-specific",
        ),
        source_pin(
            key="2604.02628v1",
            paper="2604.02628v1",
            title="Higher Chow cycles, cyclic cubic fourfolds and Lagrangian subvarieties",
            packet=wall_packet,
            lane="persistent-support incidence",
            locator="source/K1Fcub4arXiv.tex:1018-1216,1395-1580",
            hypotheses="persistent supports, cancelling divisors, proper universal-line incidence, and controlled exceptional terms",
            output="carrier-specific higher cycles and incidence pull-push on a cyclic-cubic/Fano system",
            boundary="the source itself leaves one specialization at Bloch-complex heuristic level and supplies no ordinary octic CH2 class",
        ),
        source_pin(
            key="1602.04769v1",
            paper="1602.04769v1",
            title="Derived Knorrer periodicity and Orlov's theorem for gauged Landau-Ginzburg models",
            packet=categorical_packet,
            lane="relative gauged-LG Orlov",
            locator="source/extracted.tex:915-931,1129-1217",
            hypotheses="smooth quasi-projective base, reductive action, regular section, and the stated flatness/VGIT hypotheses",
            output="a genuine relative factorization equivalence or semi-orthogonal decomposition in that gauged-LG setting",
            boundary="the Theory240 singular wall has not been proved to satisfy the full family hypotheses or a compatible grade window",
            reported_prefix="a717e5",
        ),
        source_pin(
            key="math-0503632v3",
            paper="math-0503632v3",
            title="Derived Categories of Coherent Sheaves and Triangulated Categories of Singularities",
            packet=categorical_packet,
            lane="fixed-fibre Orlov",
            locator="source/main.tex:2202-2230",
            hypotheses="one homogeneous hypersurface with its degree/ambient-dimension regime",
            output="the fixed-fibre Orlov semi-orthogonal decomposition or equivalence",
            boundary="a fixed-fibre theorem is not a functor over the collision base",
            reported_prefix="691838",
        ),
        source_pin(
            key="1404.0352v1",
            paper="1404.0352v1",
            title="Chern Characters for Twisted Matrix Factorizations and the Vanishing of the Higher Herbrand Difference",
            packet=categorical_packet,
            lane="relative twisted Chern character",
            locator="source/main.tex:467-496,1333-1363,1569-1575,1660-1693",
            hypotheses="smooth affine morphism of relative dimension n, pulled-back line bundle, and n! invertible",
            output="an ad hoc twisted Chern character functorial under base change, landing in relative Jacobi/Hochschild data",
            boundary="its receiver is not ordinary CH2 and no RR/HKR/Todd-normalized octic comparison is supplied",
            reported_prefix="a31a16",
        ),
        source_pin(
            key="1002.2116v2",
            paper="1002.2116v2",
            title="Chern characters and Hirzebruch-Riemann-Roch formula for matrix factorizations",
            packet=categorical_packet,
            lane="PV boundary--bulk and HRR",
            locator="source/main.tex:1655-1673,2043-2053",
            hypotheses="isolated formal hypersurface singularity and the paper's parity/equivariant conventions",
            output="explicit local boundary--bulk/Chern formulas and the matrix-factorization HRR pairing",
            boundary="local isolated-singularity formulas do not provide a relative Orlov family or classical Chow cycle",
            reported_prefix="dadf64",
        ),
        source_pin(
            key="2609.03784v1",
            paper="2609.03784v1",
            title="A note on the noncommutative Hodge conjecture for graded matrix factorizations",
            packet=categorical_packet,
            lane="split-octic boundary--bulk realization",
            locator="source/recovered.tex:642-746,2138-2168",
            hypotheses="very-general smooth separated-variable homogeneous hypersurface and the stated graded-MF/Orlov conventions",
            output="the rank-one binary augmentation lattice and its restricted noncommutative/classical realization",
            boundary="restricted split locus and fixed fibres only; no wall family or arbitrary-class theorem",
            reported_prefix="b30cd2",
        ),
    ]


def ranked_adapters():
    return [
        {
            "rank": 1,
            "id": "KTheoryElevatorWithReturnCorrespondence",
            "allocation": "deep construction",
            "sources": ["1704.04779v2", "1809.05633 mirror-key", "2407.05177v3"],
            "typed_trigger": "an explicit CH3(-,1) precycle on the octic SNC model with complete divisor cancellation and a degree-correct proper return correspondence",
            "potential_output": "an ordinary nonlinear or exceptional codimension-two class on the original octic carrier",
            "cheapest_falsifier": "nonzero horizontal boundary, wrong codimension after elevation, or zero/vertical return class",
            "residual": "the demonstrated elevator raises dimension; no octic return map exists yet",
            "promotion": "none",
        },
        {
            "rank": 2,
            "id": "SemistablePrelogExceptionalReceiver",
            "allocation": "deep compulsory hostile receiver",
            "sources": ["2510.12762v1", "1810.03131v2", "1911.08930v3", "2509.00984v1"],
            "typed_trigger": "the native regular degree-eight SNC model and the 49 Q_plus-Q_minus component tuples",
            "potential_output": "an exact compatibility/nonvanishing/Gram test for the proposed exceptional packet",
            "cheapest_falsifier": "one double-stratum mismatch or one zero exceptional difference",
            "residual": "prelog compatibility and cohomological invariant-cycle lifting are not algebraic lifting",
            "promotion": "none",
        },
        {
            "rank": 3,
            "id": "RelativeOrlovWalkerPVComparison",
            "allocation": "conditional deep attack after family hypotheses",
            "sources": ["1602.04769v1", "math-0503632v3", "1404.0352v1", "1002.2116v2", "2609.03784v1"],
            "typed_trigger": "one relative dg factorization functor over the collision base plus a stable grade window and a single declared Chern-character receiver",
            "potential_output": "a base-change-compatible comparison from the 49 MF jets to a filtered realization",
            "cheapest_falsifier": "flatness/regular-section failure at the wall or disagreement between Walker, PV, and classical ch2 receivers",
            "residual": "the current sources give relative categorical structure and local/fibrewise characters separately, not their octic comparison square",
            "promotion": "none",
        },
        {
            "rank": 4,
            "id": "ModulusControlledHigherCycle",
            "allocation": "guard-only until a precycle exists",
            "sources": ["1412.0385v3"],
            "typed_trigger": "a global octic higher precycle whose closure obeys the modulus inequality on every normalized face",
            "potential_output": "an admissible relative cycle and typed regulator contract",
            "cheapest_falsifier": "the closure meets the wall away from an allowed face or violates the divisor inequality",
            "residual": "no cycle producer",
            "promotion": "none",
        },
        {
            "rank": 5,
            "id": "PersistentSupportProperCorrespondence",
            "allocation": "cheap orthogonal search",
            "sources": ["2407.05177v3", "2604.02628v1"],
            "typed_trigger": "a nonlinear support flat across the octic wall and a proper incidence push-pull of the correct dimension",
            "potential_output": "a carrier-changing replacement correspondence not trapped by the literal-plane incidence count",
            "cheapest_falsifier": "support nonflatness, wrong incidence dimension, or uncontrolled exceptional correction",
            "residual": "both source constructions are carrier-specific and specialize existing data",
            "promotion": "none",
        },
    ]


def rejection_rows():
    false_sources = [
        rejected_pin(
            key="2507.15012v1",
            paper="2507.15012v1",
            title="Constructive Degenerations and the Algebraicity of Limiting Hodge Classes",
            locator="source/Constructive_Degenerations_and_the_Algebraicity_of_Limiting_Hodge_Classes.tex:137-170,235-254",
            decision="reject-invalid-local-model",
            reason="the claimed central node is incompatible with a generic smooth f0 and the displayed nonzero partial derivative; a later Hodge-type passage is also unsupported",
            falsifier="direct Jacobian evaluation at the alleged node",
            kind="false-source",
        ),
        rejected_pin(
            key="2507.18999v1",
            paper="2507.18999v1",
            title="Constructive Proof of the Hodge Conjecture for K3 Surfaces via Nodal Degenerations",
            locator="source/Constructive_Proof_of_the_Hodge_Conjecture_for_K3_Surfaces_via_Nodal_Degenerations.tex:185-213,248-271,326-352",
            decision="reject-invalid-input-space",
            reason="the proposed rational transcendental (1,1) complement contradicts the Lefschetz (1,1) theorem",
            falsifier="H2(Q) intersect H11 equals NS tensor Q",
            kind="false-source",
        ),
    ]
    near_misses = [
        rejected_pin(
            key="2609.17244v1",
            paper="2609.17244v1",
            title="Gopakumar-Vafa invariants and Macdonald formula II",
            locator="source/macdonald_II.tex:130-167,229-260,495-756",
            decision="reject-as-octic-cycle-producer",
            reason="Hilbert--Chow wall crossing controls perverse direct-image supports on local surfaces, not cycles on an octic fourfold",
            falsifier="the output category is a perverse-sheaf identity rather than CH2 of the target",
            kind="bounded-near-miss",
        ),
        rejected_pin(
            key="2510.20325v2",
            paper="2510.20325v2",
            title="Tyurin Degenerations, Derived Lagrangians and Categorification of DT Invariants",
            locator="source/main.tex:518-545,610-625",
            decision="reject-as-general-expanded-cycle-adapter",
            reason="expanded degenerations apply cleanly to ideal sheaves/PT pairs; the source records the polarization obstruction for general Gieseker sheaves",
            falsifier="failure of stability across every expanded component",
            kind="bounded-near-miss",
        ),
        rejected_pin(
            key="2609.17720v1",
            paper="2609.17720v1",
            title="On Logarithmic Donaldson-Thomas invariants for local Calabi-Yau 4-folds",
            locator="source/LogDT4-v01.tex:2845-2890,3895-3920",
            decision="reject-as-effective-cycle-producer",
            reason="the degeneration identities concern virtual classes on logarithmic/derived Hilbert stacks",
            falsifier="no map from the virtual moduli class to the required effective octic CH2 class",
            kind="bounded-near-miss",
        ),
    ]
    return false_sources, near_misses


def inherited_deck():
    parent = load("theory239-corpus.json")
    pin_by_paper = {row["paper"]: row for row in parent["source_pins"]}
    rows = []
    for old in parent["cards"]:
        source = dict(old)
        pin = pin_by_paper[source["paper"]]
        source.update({
            "read_only_path": "../" + pin["directory"],
            "source_archive_path": "../" + pin["archive"],
            "disposition_provenance": "inherited verbatim from the sealed Theory239 32-paper corpus; not claimed as a fresh Theory240 reread",
        })
        rows.append(source)
    return parent, rows


def role_receipts(sources, deck_parent):
    by_packet = Counter(row["packet"] for row in sources)
    return [
        {
            "role": "exact-source reader",
            "packet": "same-collision-semistable-LMHS",
            "status": "complete before integration",
            "source_count": by_packet["same-collision-semistable-LMHS"],
            "scope": "quasi-homogeneous semistable reduction, nearby/vanishing arrows, finite LMHS, filtered Thom--Sebastiani, and invariant cycles",
            "isolation": "conditioned reading began only after the Theory240 blind packet was frozen",
            "promotions": 0,
        },
        {
            "role": "cross-paper and orthogonal-surprise reader",
            "packet": "wall-replacement-surprise",
            "status": "complete before integration",
            "source_count": by_packet["wall-replacement-surprise"],
            "scope": "prelog obstruction, K-theory elevator, modulus, proper correspondences, and persistent supports",
            "isolation": "read-only mirror; no downloads or corpus mutation",
            "promotions": 0,
        },
        {
            "role": "skeptical atlas-adapter reader",
            "packet": "relative-Orlov-Walker-PV-skeptic",
            "status": "complete before integration",
            "source_count": by_packet["relative-Orlov-Walker-PV-skeptic"],
            "scope": "relative versus fixed-fibre Orlov, Walker and PV character receivers, and split-octic boundary--bulk",
            "isolation": "separate categorical receivers retained; no fibrewise-to-relative promotion",
            "promotions": 0,
        },
        {
            "role": "recurrent 32-paper deck steward",
            "packet": "Theory239 inherited Hodge deck",
            "status": "sealed disposition inherited",
            "source_count": deck_parent["paper_count"],
            "scope": "all 32 prior dispositions, locators, guards, falsifiers, and residuals",
            "isolation": "this integration claims inheritance from the sealed ledger, not a fresh reread",
            "promotions": 0,
        },
    ]


def markdown(result):
    lines = [
        "# Theory 240 targeted source corpus",
        "",
        "This immutable ledger integrates three conditioned advisory packets only after the blind packet was frozen. "
        "Every source is a read-only local mirror archive pinned by digest; the inherited 32-paper deck is not represented as a fresh reread. "
        "Source proximity never promotes a claim.",
        "",
        "## Recurring-role receipts",
        "",
        "| role | packet | sources | status |",
        "|---|---|---:|---|",
    ]
    for row in result["recurring_role_receipts"]:
        lines.append(f"| {row['role']} | {row['packet']} | {row['source_count']} | {row['status']} |")
    lines += [
        "",
        "## Targeted pinned sources",
        "",
        "| paper | packet/lane | locator | bounded source role |",
        "|---|---|---|---|",
    ]
    for row in result["targeted_sources"]:
        lines.append(
            f"| `{row['paper']}` | {row['packet']} / {row['lane']} | `{row['locator']}` | {row['source_output']}; **guard:** {row['adapter_boundary']} |"
        )
    lines += [
        "",
        "## Ranked adapters",
        "",
        "| rank | adapter | allocation | cheapest falsifier | residual |",
        "|---:|---|---|---|---|",
    ]
    for row in result["ranked_adapters"]:
        lines.append(
            f"| {row['rank']} | `{row['id']}` | {row['allocation']} | {row['cheapest_falsifier']} | {row['residual']} |"
        )
    lines += [
        "",
        "## Rejected false sources and bounded near-misses",
        "",
        "| paper | kind | decision | reason |",
        "|---|---|---|---|",
    ]
    for row in result["rejected_false_sources"] + result["bounded_near_misses"]:
        lines.append(f"| `{row['paper']}` | {row['kind']} | {row['decision']} | {row['reason']} |")
    lines += [
        "",
        "## Inherited 32-paper Hodge deck",
        "",
        "| paper | status | interfaces | bounded role |",
        "|---|---|---|---|",
    ]
    for row in result["inherited_32_paper_deck"]["cards"]:
        interfaces = ", ".join(row["interfaces"]) or "-"
        lines.append(f"| `{row['paper']}` | {row['status']} | {interfaces} | {row['relevance']} |")
    lines += [
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "Automatic promotions: **0**. No hard benchmark discharge is claimed.",
        "",
    ]
    return "\n".join(lines)


def build(write=False):
    governance = load("theory240-governance.json")
    blind = load("theory240-blind.json")
    deck_parent, deck_cards = inherited_deck()
    deck_panel = load("theory239-corpus-computation-panel.json")
    sources = targeted_sources()
    false_sources, near_misses = rejection_rows()
    adapters = ranked_adapters()
    receipts = role_receipts(sources, deck_parent)
    packet_counts = Counter(row["packet"] for row in sources)
    result = seal({
        "schema": "Theory240-targeted-corpus-ledger-v1",
        "parents": {
            "governance": governance["digest"],
            "blind_frozen": blind["digest"],
            "theory239_corpus": deck_parent["digest"],
            "theory239_corpus_panel": deck_panel["digest"],
        },
        "isolation_and_immutability": {
            "blind_packet_frozen_before_conditioned_reading": True,
            "local_mirror_only": True,
            "source_archives_addressed_by_sha256": True,
            "source_files_read_only": True,
            "downloads_performed": 0,
            "unpinned_material_claimed": [],
            "deck_inheritance_is_not_fresh_reread": True,
            "automatic_promotions": 0,
        },
        "recurring_role_receipts": receipts,
        "targeted_sources": sources,
        "targeted_source_count": len(sources),
        "packet_counts": dict(packet_counts),
        "targeted_pin_set_digest": digest([
            (row["paper"], row["source_tar_sha256"], row["locator"]) for row in sources
        ]),
        "ranked_adapters": adapters,
        "rejected_false_sources": false_sources,
        "bounded_near_misses": near_misses,
        "inherited_32_paper_deck": {
            "parent_schema": deck_parent["schema"],
            "parent_digest": deck_parent["digest"],
            "panel_digest": deck_panel["digest"],
            "paper_count": len(deck_cards),
            "status_counts": deck_parent["status_counts"],
            "cards": deck_cards,
            "fresh_reread_claimed": False,
        },
        "categorical_receiver_separation": {
            "Hirano": "relative gauged-LG factorization theorem under regularity and flatness hypotheses",
            "Orlov": "fixed-fibre graded category/SOD",
            "Walker": "base-functorial ad hoc twisted character into Jacobi/Hochschild data",
            "PV": "local isolated-singularity boundary--bulk and HRR character",
            "Lin_Zhang": "restricted split-fibre augmentation realization",
            "nonidentification": "none is silently identified with a relative classical CH2 cycle-class map",
        },
        "hard_discharges": [],
        "verdict": (
            "The pinned corpus makes the same-collision semistable/LMHS receiver and several guarded construction routes precise. "
            "Only the K-theory elevator plus a degree-correct return correspondence merits a new construction attack, with prelog Chow as its compulsory hostile receiver. "
            "Relative Orlov, modulus, and persistent-support routes remain conditional; no source supplies a full-moduli replacement cycle or an arbitrary-class Hodge theorem."
        ),
        "automatic_promotions": 0,
    })

    expected_packets = {
        "same-collision-semistable-LMHS": 6,
        "wall-replacement-surprise": 7,
        "relative-Orlov-Walker-PV-skeptic": 5,
    }
    all_source_rows = sources + false_sources + near_misses
    checks = {
        "governance_sealed": valid_digest(governance),
        "blind_sealed_and_green": valid_digest(blind) and load("theory240-blind-computation-panel.json")["failures"] == 0,
        "conditioned_after_blind_explicit": result["isolation_and_immutability"]["blind_packet_frozen_before_conditioned_reading"],
        "eighteen_targeted_sources": len(sources) == 18,
        "three_packet_counts_exact": dict(packet_counts) == expected_packets,
        "targeted_sources_unique": len({row["paper"] for row in sources}) == len(sources),
        "all_targeted_archives_exist": all((MIRROR / row["mirror_key"] / "source.tar").exists() for row in sources),
        "all_targeted_digests_full": all(len(row["source_tar_sha256"]) == 64 for row in sources),
        "all_targeted_locators_present": all(row["locator"] for row in sources),
        "reported_prefixes_match_full_pins": all(
            row["source_tar_sha256"].startswith(row.get("packet_reported_sha256_prefix", "")) for row in sources
        ),
        "five_adapters_ranked": [row["rank"] for row in adapters] == [1, 2, 3, 4, 5],
        "all_adapters_have_falsifier_and_residual": all(row["cheapest_falsifier"] and row["residual"] for row in adapters),
        "two_false_sources_retained": len(false_sources) == 2 and all(row["kind"] == "false-source" for row in false_sources),
        "three_bounded_near_misses": len(near_misses) == 3 and all(row["kind"] == "bounded-near-miss" for row in near_misses),
        "all_rejection_archives_pinned": all(len(row["source_tar_sha256"]) == 64 for row in false_sources + near_misses),
        "four_recurring_role_receipts": len(receipts) == 4 and all(row["promotions"] == 0 for row in receipts),
        "deck_parent_sealed_green": valid_digest(deck_parent) and deck_panel["failures"] == 0,
        "deck_exactly_thirty_two": len(deck_cards) == 32 and len({row["paper"] for row in deck_cards}) == 32,
        "deck_dispositions_complete": all(row["status"] and row["locator"] and row["guard"] and row["cheapest_falsifier"] for row in deck_cards),
        "all_paths_read_only_scoped": all(row["read_only_path"].startswith("../poly-assist/sources/arxiv/") for row in all_source_rows + deck_cards),
        "no_unpinned_material_claimed": not result["isolation_and_immutability"]["unpinned_material_claimed"],
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == result["isolation_and_immutability"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-corpus-panel-v1",
        "result_digest": result["digest"],
        "targeted_pin_set_digest": result["targeted_pin_set_digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-corpus.json", result)
        write_json(ROOT / "theory240-corpus-computation-panel.json", panel)
        (ROOT / "theory240-corpus.md").write_text(markdown(result))
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "targeted_sources": result["targeted_source_count"],
        "packet_counts": result["packet_counts"],
        "deck_papers": result["inherited_32_paper_deck"]["paper_count"],
        "adapters": [row["id"] for row in result["ranked_adapters"]],
        "automatic_promotions": result["automatic_promotions"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
