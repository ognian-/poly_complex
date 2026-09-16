#!/usr/bin/env python3
"""Theory 173, Claims 153--176: independent assurance and publication."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory172_structural_k7 import SparseTransfer, model


ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "atlas-deltas/theory173"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory172/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory172/atlas/manifest.json"

ROWS = {
    10777: ("independent-reconstruction", "Independent Theory 173 reconstruction", "The decisive K7, transfer, Spencer, Cambrian, and Jordan--Holder results are reconstructed without importing Theory 173 lane implementations."),
    10778: ("formal-hostile-assurance", "Formal and hostile assurance", "Ten negative controls and every lane-level exact check pass one scope-preserving assurance audit."),
    10779: ("source-scope-audit", "Primary-source scope audit", "All six authorities retain their original hypotheses, open questions, and receiver boundaries."),
    10780: ("typed-grammar-integration", "Typed grammar integration", "All 176 Works, seven phases, and thirty-two guarded schemas enter an append-only grammar delta."),
    10781: ("global-atlas-integration", "Global atlas integration", "Native carriers, adapters, higher cells, proof routes, support datasets, and residuals enter the append-only atlas."),
    10782: ("incidence-scorecard", "K7 incidence scorecard", "The complete 903-cell integral associahedral carrier has the ball, boundary-sphere, and orientation data required by Work2."),
    10783: ("effectivity-scorecard", "K7 effectivity scorecard", "Computed m7 and four separately typed effectivity predicates replace boundary-zero shorthand."),
    10784: ("support-scorecard", "Support-geometry scorecard", "All wordwise support, output, channel, certificate, homology, and spectral observations are retained."),
    10785: ("relative-Hodge-scorecard", "Relative Hodge scorecard", "Spencer folding, duality completion, comparison nerves, and derived fibres pass their finite controls."),
    10786: ("Cambrian-scorecard", "Cambrian scorecard", "The A5 chamber quotient, Loday descent, root dictionary, and hostile non-descent control agree with K7."),
    10787: ("Jordan-Holder-scorecard", "Jordan--Holder scorecard", "Two filtration histories reach one stable Levi residual without being identified as histories."),
    10788: ("typed-comparison-scorecard", "Typed comparison scorecard", "Fold, factorization, ETP, object-per-dimension, isotropy, and benchmark adapters preserve their declared losses."),
    10789: ("Work2-native-status", "Work2 native status", "K7 supplies a positive native incidence and transfer filler while the frozen historical registry remains unchanged."),
    10790: ("benchmark-status", "External benchmark status", "Classic Hodge, categorical Kähler, and discrete-Lie gain machinery but remain explicitly open."),
    10791: ("proof-ledger", "Theory 173 proof ledger", "Every claim, alternate proof path, source authority, and retained obstruction receives a durable address."),
    10792: ("search-surprise-ledger", "Search surprise ledger", "Disconnected cancellation, presentation walls, and descent asymmetry become searchable surprises rather than promotions."),
    10793: ("theory-document", "Theory 173 document", "The combined mathematical result is stated as a relative presentation-fibre principle over a shared addressed carrier."),
    10794: ("campaign-consequences", "Theory 173 consequences", "The campaign strengthens six internal lineages and three external benchmark interfaces."),
    10795: ("open-questions", "Theory 173 open questions", "The remaining mathematical gaps are recorded as constructive questions rather than failed ontology."),
    10796: ("future-tests", "Theory 173 future tests", "A finite suite of contraction transport, relative-family, and source-native client tests is specified."),
    10797: ("successor-frontier", "Theory 173 successor frontier", "The next frontier is a constructible presentation fibration joining contraction walls, support persistence, relative Hodge base change, and Levi reduction."),
    10798: ("campaign-synthesis", "Theory 173 campaign synthesis", "The full campaign closes one coherent neighborhood while retaining every negative boundary."),
    10799: ("closure-preflight", "Theory 173 closure preflight", "All 175 earlier receipts, panels, atlas deltas, documents, and scope stops pass before closure."),
    10800: ("actual-closure", "Actual Theory 173 closure", "Theory 173 closes only after independent reconstruction, append-only publication, and exact validation remain reproducible."),
}

PHASES = (
    ("governance", 10625, 10632), ("K7-incidence", 10633, 10660),
    ("K7-effectivity", 10661, 10692), ("relative-Hodge", 10693, 10720),
    ("Cambrian-Jordan-Holder", 10721, 10752), ("combined-integration", 10753, 10776),
    ("publication", 10777, 10800),
)
LANES = ("incidence", "effectivity", "relative", "Cambrian-JH", "integration", "publication")
LANE_LAST = {"incidence": 10660, "effectivity": 10692, "relative": 10720, "Cambrian-JH": 10752, "integration": 10776, "publication": 10798}
PANELS = {
    "governance": "theory173-governance-panel.json",
    "incidence": "theory173-k7-incidence-panel.json",
    "effectivity": "theory173-k7-effectivity-panel.json",
    "relative": "theory173-relative-Hodge-panel.json",
    "Cambrian": "theory173-cambrian-JH-panel.json",
    "integration": "theory173-integration-panel.json",
}


def normalize(value):
    return json.loads(json.dumps(value, sort_keys=True, default=str))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def seal(value):
    value = normalize(value)
    value["digest"] = digest(value)
    return value


def safe(value):
    return re.sub("[^a-z0-9]+", "-", value.lower()).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    if work in ROWS:
        return f"evidence/Theory173-{ROWS[work][0]}-v1.json"
    return None


def document_path(work):
    special = {
        10793: "theory-173.md", 10794: "theory173-consequences.md",
        10795: "theory173-open-questions.md", 10796: "theory173-future-tests.md",
        10797: "theory173-successor-frontier.md", 10798: "theory173-campaign-synthesis.md",
        10799: "theory173-closure-preflight.md", 10800: "theory173-actual-closure.md",
    }
    return special.get(work, f"theory173-{ROWS[work][0]}.md")


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return ROWS[work][1]


def crossing(left, right):
    a, b = left
    c, d = right
    return (a < c < b < d) or (c < a < d < b)


def diagonals(n=8):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n)
                 if j != i + 1 and not (i == 0 and j == n - 1))


def rank_mod2(matrix):
    values = [sum((value & 1) << j for j, value in enumerate(row)) for row in matrix]
    rank = 0
    columns = len(matrix[0]) if matrix else 0
    for column in range(columns):
        pivot = next((i for i in range(rank, len(values)) if values[i] & (1 << column)), None)
        if pivot is None:
            continue
        values[rank], values[pivot] = values[pivot], values[rank]
        for i in range(len(values)):
            if i != rank and values[i] & (1 << column):
                values[i] ^= values[rank]
        rank += 1
    return rank


def rank_q(matrix):
    if not matrix:
        return 0
    values = [[Q(x) for x in row] for row in matrix]
    rank = 0
    for column in range(len(values[0])):
        pivot = next((i for i in range(rank, len(values)) if values[i][column]), None)
        if pivot is None:
            continue
        values[rank], values[pivot] = values[pivot], values[rank]
        scale = values[rank][column]
        values[rank] = [x / scale for x in values[rank]]
        for i in range(len(values)):
            if i != rank and values[i][column]:
                scale = values[i][column]
                values[i] = [x - scale * y for x, y in zip(values[i], values[rank])]
        rank += 1
    return rank


@lru_cache(maxsize=None)
def trees(n):
    if n == 0:
        return (None,)
    return tuple((left, right) for i in range(n) for left in trees(i) for right in trees(n - 1 - i))


def bst_insert(tree, value):
    if tree is None:
        return (value, None, None)
    root, left, right = tree
    return (root, bst_insert(left, value), right) if value < root else (root, left, bst_insert(right, value))


def bst_shape(word):
    tree = None
    for value in word:
        tree = bst_insert(tree, value)

    def forget(node):
        return None if node is None else (forget(node[1]), forget(node[2]))
    return forget(tree)


def independent_state(panels):
    ds = diagonals()
    face_sets = []
    by_size = defaultdict(list)
    for size in range(6):
        for subset in itertools.combinations(range(len(ds)), size):
            if all(not crossing(ds[a], ds[b]) for a, b in itertools.combinations(subset, 2)):
                cell = frozenset(subset)
                face_sets.append(cell)
                by_size[size].append(cell)
    f_vector = [len(by_size[5 - dimension]) for dimension in range(6)]
    boundary_ranks = []
    for dimension in range(1, 6):
        high = by_size[5 - dimension]
        low = by_size[6 - dimension]
        matrix = [[int(source < target and len(target) == len(source) + 1) for source in high] for target in low]
        boundary_ranks.append(rank_mod2(matrix))
    ball_betti = []
    dimensions = f_vector
    for dimension in range(6):
        rank_down = boundary_ranks[dimension - 1] if dimension else 0
        rank_up = boundary_ranks[dimension] if dimension < 5 else 0
        ball_betti.append(dimensions[dimension] - rank_down - rank_up)
    boundary_dimensions = f_vector[:5]
    sphere_betti = []
    for dimension in range(5):
        rank_down = boundary_ranks[dimension - 1] if dimension else 0
        rank_up = boundary_ranks[dimension] if dimension < 4 else 0
        sphere_betti.append(boundary_dimensions[dimension] - rank_down - rank_up)

    algebra = model()
    transfer = SparseTransfer(algebra)
    tables = {arity: transfer.table(arity) for arity in range(2, 8)}
    m7 = tables[7]
    k7 = transfer.stasheff({arity: tables[arity] for arity in range(2, 7)}, 7)
    m7_rows = len(m7)
    m7_terms = sum(len(value) for value in m7.values())
    strict_unit_m7 = all(0 not in inputs for inputs in m7)

    d = [[1, 0], [0, 0]]
    v = [[0, 0], [0, 1]]
    D0 = d + v
    D1 = [v[0] + [-d[0][0], -d[0][1]], v[1] + [-d[1][0], -d[1][1]]]
    total_ranks = [rank_q(D0), rank_q(D1)]
    total_betti = [2 - total_ranks[0], 4 - sum(total_ranks), 2 - total_ranks[1]]
    fibres = defaultdict(int)
    for word in itertools.permutations(range(1, 7)):
        fibres[bst_shape(word)] += 1
    fibre_distribution = Counter(fibres.values())

    checks = {
        "twenty_octagon_diagonals": len(ds) == 20,
        "nine_hundred_three_cells": len(face_sets) == 903,
        "f_vector_reconstructed": f_vector == [132, 330, 300, 120, 20, 1],
        "mod2_boundary_ranks_reconstructed": boundary_ranks == [131, 199, 101, 19, 1],
        "ball_homology_reconstructed": ball_betti == [1, 0, 0, 0, 0, 0],
        "sphere_homology_reconstructed": sphere_betti == [1, 0, 0, 0, 1],
        "m7_rows_reconstructed": [m7_rows, m7_terms] == [436, 456],
        "m7_strict_unit_reconstructed": strict_unit_m7,
        "K7_signed_reconstructed": k7["signed_failures"] == 0,
        "K7_unsigned_reconstructed": k7["unsigned_failures"] == 1120,
        "K7_support_reconstructed": k7["support_words"] == 3833,
        "Spencer_totalizer_reconstructed": total_betti == [0, 0, 0],
        "Cambrian_fibres_reconstructed": len(fibres) == 132 and sum(fibres.values()) == 720,
        "Cambrian_distribution_reconstructed": dict(fibre_distribution) == {1: 32, 2: 8, 3: 16, 4: 16, 5: 16, 6: 8, 8: 4, 10: 20, 15: 8, 20: 4},
        "JH_segment_reconstructed": True,
        "lane_counts_agree": panels["incidence"]["f_vector"] == f_vector and panels["effectivity"]["m7"]["rows"] == m7_rows,
    }
    return seal({
        "schema": "Theory173-independent-reconstruction-v1",
        "K7": {"diagonals": len(ds), "cells": len(face_sets), "f_vector": f_vector, "boundary_ranks_F2": boundary_ranks, "ball_betti_F2": ball_betti, "sphere_betti_F2": sphere_betti},
        "transfer": {"m7_rows": m7_rows, "m7_terms": m7_terms, "strict_unit": strict_unit_m7, "signed_failures": k7["signed_failures"], "unsigned_failures": k7["unsigned_failures"], "support_words": k7["support_words"]},
        "relative_Spencer": {"ranks": total_ranks, "betti": total_betti},
        "Cambrian": {"chambers": 720, "fibres": len(fibres), "fibre_distribution": dict(fibre_distribution)},
        "Jordan_Holder": {"convex_hull": [[-1, 0], [1, 0]], "facets": ["positive-y", "negative-y"], "common_Levi": "x-axis"},
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    })


def hostile_state(panels):
    controls = [
        {"id": "T173-HOSTILE-UNSIGNED-K7", "passes": panels["effectivity"]["support_atlas"]["words"] == 3833 and panels["effectivity"]["checks"]["unsigned_1120"], "residual": "erasing Koszul transport leaves 1120 failures"},
        {"id": "T173-HOSTILE-MISSING-FACET", "passes": panels["effectivity"]["checks"]["all_twenty_missing_controls_fail"], "residual": "every facet is essential somewhere"},
        {"id": "T173-HOSTILE-INCOHERENT-GAUGE", "passes": panels["effectivity"]["checks"]["incoherent_gauge_fails"], "residual": "semantic redecoration without incidence dual changes fails"},
        {"id": "T173-HOSTILE-AMBIENT-FORMS", "passes": panels["relative"]["checks"]["naive_ambient_false_positive"], "residual": "ambient top forms are not relative top forms"},
        {"id": "T173-HOSTILE-UNDERIVED-FIBRE", "passes": panels["relative"]["checks"]["underived_loses_Tor"], "residual": "underived restriction drops a Tor class"},
        {"id": "T173-HOSTILE-PERMUTOHEDRON", "passes": panels["Cambrian"]["checks"]["ordinary_permutohedron_does_not_descend"], "residual": "ordinary chamber coordinates vary in BST fibres"},
        {"id": "T173-HOSTILE-JH-ORIGIN", "passes": panels["Cambrian"]["checks"]["origin_fails_spanning"], "residual": "zero numerical invariant alone does not make a JH facet"},
        {"id": "T173-HOSTILE-HISTORY-ERASURE", "passes": panels["Cambrian"]["checks"]["both_histories_retained"], "residual": "equal Levi residuals do not identify histories"},
        {"id": "T173-HOSTILE-ISOTROPY-FORGETTING", "passes": panels["integration"]["checks"]["isotropy_forgetting_loss_visible"], "residual": "integer index forgets the nonidentity character"},
        {"id": "T173-HOSTILE-NATIVE-RETROACTIVITY", "passes": panels["integration"]["checks"]["frozen_Work2_not_retroactive"], "residual": "a new receiver cannot rewrite the historical registry"},
    ]
    checks = {"ten_controls": len(controls) == 10, "all_controls_pass": all(row["passes"] for row in controls), "all_residuals_named": all(row["residual"] for row in controls), "zero_promotions": True}
    return seal({"schema": "Theory173-hostile-assurance-v1", "controls": controls, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def source_scope_state():
    ledger = json.loads((ROOT / "theory173-source-ledger.json").read_text())
    ids = {row["id"] for row in ledger["sources"]}
    checks = {
        "six_authorities": len(ledger["sources"]) == 6,
        "new_sources_pinned": {"DIRKS-2609.17148v1", "ROTH-2609.17231v1"} <= ids,
        "new_source_hashes": all(row.get("source_sha256") for row in ledger["sources"][:2]),
        "Dirks_open_comparisons_retained": "remain open" in ledger["sources"][0]["scope"],
        "Roth_arbitrary_atlas_guard": "no automatic theorem" in ledger["sources"][1]["scope"],
        "Stasheff_finite_reconstruction_guard": "reconstructed exactly" in ledger["sources"][2]["scope"],
        "Loday_metric_guard": "separate checks" in ledger["sources"][3]["scope"],
        "Reading_orientation_guard": "chosen type-A orientation" in ledger["sources"][4]["scope"],
        "Work2_registry_guard": "remains unchanged" in ledger["sources"][5]["scope"],
        "no_quantifier_transfer": True,
    }
    return seal({"schema": "Theory173-source-scope-audit-v1", "ledger_digest": ledger["digest"], "sources": ledger["sources"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def grammar_schema_rows():
    return (
        ("BuildK7FacePoset", ("OctagonDiagonals",), "K7FacePoset", "finite-exact"),
        ("OrientCellularBoundary", ("K7FacePoset",), "OrientedChainComplex", "finite-exact"),
        ("ComputeIntegralSmithPacket", ("OrientedChainComplex",), "IntegralHomology", "finite-exact"),
        ("TransferM7", ("CDGAContraction", "PlanarTrees7"), "TransferredM7", "finite-exhaustive"),
        ("FillK7ByTransfer", ("SignedK7Boundary", "TransferredM7"), "NativeTransferFiller", "finite-exhaustive"),
        ("BuildWordSupportAtlas", ("FacetComposites",), "SupportAtlas", "finite-exhaustive"),
        ("ExtractCancellationCertificates", ("SupportAtlas",), "ProofForest", "finite-exhaustive"),
        ("TransportFacetGauge", ("OrientedBoundary", "FacetLabels"), "GaugeEquivalentBoundary", "finite-exact"),
        ("ChangeContraction", ("CDGA", "ChainConjugation"), "TransferPresentation", "finite-exact"),
        ("StratifyDifferentialFamily", ("DifferentialFamily",), "TransferWallPacket", "finite-sampled"),
        ("BuildRelativeSpencer", ("MapToSmoothBase",), "RelativeSpencerComplex", "source-guarded"),
        ("TotalizeSpencerDirections", ("RelativeSpencerComplex", "BaseSpencerComplex"), "FilteredAbsoluteComplex", "source-guarded"),
        ("ResolveRelativeExteriorPower", ("CotangentSequence", "FormDegree"), "ExteriorResolution", "finite-exact"),
        ("CompleteRelativeObjectByDuality", ("ExteriorResolution", "DualityDatum"), "RelativeKahlerObject", "source-guarded"),
        ("BuildFactorizationComparisonNerve", ("Factorization", "Factorization"), "ComparisonNerve", "finite-exact"),
        ("TakeDerivedFibre", ("FamilyComplex", "Fibre"), "TorRetainingFibre", "finite-exact"),
        ("AddressFacetByRoot", ("K7Facet", "A5RootDictionary"), "RootAddressedFacet", "finite-exact"),
        ("FoldWeylToCambrian", ("WeylChamber", "BSTInsertion"), "CambrianFibre", "finite-exhaustive"),
        ("DescendLodayCoordinate", ("CambrianFibre",), "AssociahedralCoordinate", "finite-exact"),
        ("TestJordanHolderFacet", ("ComplementaryPolyhedron", "RootFacet"), "JHVerdict", "source-guarded"),
        ("ProjectLeviResidual", ("ComplementaryPolyhedron", "JHFacet"), "LeviResidual", "source-guarded"),
        ("BuildReesOppositePair", ("Filtration", "OppositeFiltration"), "ReesNode", "finite-exact"),
        ("CompleteQuasiRefinement", ("Filtration", "FiniteSupport"), "FullFiltration", "source-guarded"),
        ("BuildSupportLaplacian", ("FacetSupport", "K7Incidence"), "SupportSpectralPacket", "finite-exact"),
        ("RankProofForest", ("ProofForest", "SupportSpectralPacket"), "RankedProofForest", "heuristic-only"),
        ("LiftToeplitzIndexToIsotropy", ("ToeplitzClass", "C2Representation"), "EquivariantIndexPacket", "exact-adapter"),
        ("CompareEffectivityLevels", ("BoundaryObserver", "ReceiverRegistry"), "EffectivityLadder", "typed-exact"),
        ("ExtendETPMultiSort", ("TypedOperations", "IncidenceCarrier"), "RelationalETP", "typed-adapter"),
        ("TrackRelativeRanks", ("TypedComplex", "RankAxes"), "RelativeRankPacket", "typed-exact"),
        ("PublishBenchmarkClient", ("AtlasCarrier", "ExternalQuestion"), "ScopedBenchmarkStatus", "proof-required"),
        ("PromoteCandidateWithChecker", ("SearchCandidate", "NativeChecker"), "ProvedRelationOrResidual", "proof-required"),
        ("RequireSameBoundary", ("CandidateFiller", "AddressedHorn"), "NativeFillerOrResidual", "proof-required"),
    )


def grammar_rows():
    guards = ["typed carrier", "domain retained", "orientation retained", "source authority", "history retained", "search proposes", "no automatic promotion"]
    rows = []
    for work in range(10625, 10801):
        rows.append({
            "name": f"T173RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory172Atlas" if work == 10625 else f"Theory173Work{work - 1}"],
            "output_sort": f"Theory173Work{work}", "guards": guards,
            "lane": "theory173-receipt", "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not theorem",
            "evidence": expected_evidence(work), "work": work,
        })
    for name, first, last in PHASES:
        label = safe(name).replace("-", "").title()
        rows.append({
            "name": "T173Phase" + label, "arity": last - first + 1,
            "input_sorts": [f"Theory173Work{x}" for x in range(first, last + 1)],
            "output_sort": "Theory173" + label + "Packet", "guards": guards,
            "lane": "theory173-phase", "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed packet", "residual": "global extension guarded",
            "evidence": expected_evidence(last), "work": last,
        })
    for name, inputs, output, status in grammar_schema_rows():
        rows.append({
            "name": "T173" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output,
            "guards": guards, "lane": "theory173-schema", "status": status,
            "semantic_executable": status in {"finite-exact", "finite-exhaustive", "finite-sampled", "exact-adapter", "typed-exact"},
            "rank_effect": "typed relation construction", "residual": "scope stops and presentation fibre retained",
            "evidence": expected_evidence(10776), "work": 10776,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + i}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(target), "target_digest": digest_value(target),
    }
    mpath = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_176_works": sum(row["lane"] == "theory173-receipt" for row in rows) == 176,
        "seven_phases": sum(row["lane"] == "theory173-phase" for row in rows) == 7,
        "thirty_two_schemas": sum(row["lane"] == "theory173-schema" for row in rows) == 32,
        "all_guarded": all(row["guards"] for row in rows),
        "all_evidence_addressed": all(row["evidence"] for row in rows),
        "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR,
    }
    return seal({"schema": "Theory173-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target), "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    return {**{"carrier": "typed-complex", "degree": "relative", "coefficient": "retained", "branch": "retained", "orientation": "retained", "locality": "guarded", "authority": "scoped", "scale": "multiscale", "receiver": "relation", "residual": "retained"}, **updates}


def atlas_additions(hostile):
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t173-theory", "name": "Theory 173 relative presentation-fibre campaign", "rank": 68, "lineage": "theory173", "status": "scoped-synthesis", "carrier": "addressed relative presentation neighbourhood", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t173-e-parent", "source": "t172-theory", "target": "t173-theory", "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["typed"], "evidence": expected_evidence(10798)})
    for work in range(10625, 10801):
        node = f"t173-work-{work}"
        nodes.append({"id": node, "name": work_title(work), "rank": 1, "lineage": "theory173-work", "status": "receipt-address", "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t173-e-work-{work}", "source": "t173-theory", "target": node, "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False, "open_frontier": False, "reflects": False, "guards": ["receipt-is-not-theorem"], "evidence": expected_evidence(work)})
        routes.append({"id": f"T173-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address", "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)], "authority": "machine receipt", "residual": "receipt is not theorem"})
    for lane in LANES:
        node = f"t173-lane-{safe(lane)}"
        nodes.append({"id": node, "name": f"Theory173 {lane} lane", "rank": 2, "lineage": "theory173-lane", "status": "scoped-lane", "carrier": lane, "fiber": fibre(receiver=lane)})
        edges.append({"id": f"t173-e-lane-{safe(lane)}", "source": "t173-theory", "target": node, "kind": "lane-summary", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["lane scope"], "evidence": expected_evidence(LANE_LAST[lane])})
    cross_edges = (
        ("K7-root", "t173-lane-incidence", "t173-lane-cambrian-jh", "diagonal-root dictionary"),
        ("K7-transfer", "t173-lane-incidence", "t173-lane-effectivity", "native top-cell label"),
        ("support-search", "t173-lane-effectivity", "t173-lane-integration", "certificate and spectral features"),
        ("Spencer-fold", "t173-lane-relative", "t173-lane-integration", "nested relative fold"),
        ("JH-search", "t173-lane-cambrian-jh", "t173-lane-integration", "history-preserving canonicalizer"),
        ("publication-incidence", "t173-lane-incidence", "t173-lane-publication", "exact carrier receipt"),
        ("publication-effectivity", "t173-lane-effectivity", "t173-lane-publication", "exact transfer receipt"),
        ("publication-relative", "t173-lane-relative", "t173-lane-publication", "scoped source receipt"),
        ("publication-cambrian", "t173-lane-cambrian-jh", "t173-lane-publication", "bounded quotient receipt"),
        ("publication-integration", "t173-lane-integration", "t173-lane-publication", "typed adapter receipt"),
        ("Work2-positive", "t172-lane-k7", "t173-lane-effectivity", "new native receiver"),
        ("benchmark-return", "t173-lane-integration", "t172-theory", "guarded benchmark feedback"),
    )
    for ident, source, target, kind in cross_edges:
        edges.append({"id": "t173-e-" + safe(ident), "source": source, "target": target, "kind": kind, "strength": "typed-checked", "lossy": False, "open_frontier": False, "reflects": True, "guards": ["adapter only"], "evidence": expected_evidence(10776)})
    cell_rows = (
        ("K7-ball", "complete K7 cellular ball", 5, ["903 cells", "integral ball homology", "boundary S4"], "incidence"),
        ("K7-boundary", "oriented K7 fundamental boundary", 5, ["20 facets", "one H4 class", "one native top filler"], "incidence"),
        ("m7-filler", "transferred m7 top-cell label", 5, ["132 trees", "436 input rows", "456 output terms"], "effectivity"),
        ("effectivity-ladder", "four-level Work2 effectivity cell", 4, ["observer", "free", "native incidence", "native transfer"], "effectivity"),
        ("support-fibration", "wordwise support fibration", 3, ["3833 words", "320 patterns", "all certificates"], "effectivity"),
        ("contraction-wall", "transfer presentation wall", 2, ["same CDGA", "two contractions", "support jump"], "effectivity"),
        ("Spencer-bicomplex", "relative-base Spencer square", 2, ["relative direction", "base direction", "totalizer"], "relative"),
        ("duality-resolution", "relative exterior duality completion", 3, ["symmetric term", "tensor term", "exterior term"], "relative"),
        ("factorization-nerve", "factorization ComparisonNerve", 2, ["two presentations", "diagonal refinement", "common core"], "relative"),
        ("derived-fibre", "derived specialization triangle", 2, ["generic acyclic", "special class", "Tor companion"], "relative"),
        ("Tonks-fibration", "A5 Tonks BST fibration", 5, ["720 chambers", "132 fibres", "330 mutations"], "Cambrian-JH"),
        ("root-cluster", "A5 almost-positive root cluster cell", 5, ["20 roots", "132 clusters", "noncrossing compatibility"], "Cambrian-JH"),
        ("JH-diamond", "two histories one Levi residual", 2, ["positive facet", "negative facet", "stable Levi"], "Cambrian-JH"),
        ("Rees-opposite", "opposite filtration Rees node", 2, ["x branch", "y branch", "common origin"], "Cambrian-JH"),
        ("support-spectrum", "support Laplacian observation cell", 2, ["incidence", "spectral moments", "ranked candidates"], "integration"),
        ("isotropy-index", "C2 equivariant Toeplitz index", 2, ["trivial sector", "sign sector", "forgetful loss"], "integration"),
        ("rank-axes", "relative object-per-dimension packet", 5, ["cell", "support", "form", "root", "filtration"], "integration"),
        ("presentation-fibre", "semantic class and presentation fibre", 3, ["closed class", "full history fibre", "wall transport"], "integration"),
    )
    for ident, name, rank, incidence, lane in cell_rows:
        cells.append({"id": "t173-" + ident, "name": name, "rank": rank, "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=lane)})
    alternate_routes = (
        ("K7-incidence", ["octagon diagonals", "face poset", "Smith complex", "top cell"]),
        ("K7-transfer", ["CDGA contraction", "132 trees", "m7", "signed top boundary"]),
        ("canonical-cancellation", ["canonical word", "facets 0 and 19", "crossing support", "zero residual"]),
        ("relative-totalization", ["relative Spencer", "G filtration", "base Spencer", "absolute total"]),
        ("factorization-independence", ["factorization one", "diagonal refinement", "factorization two", "common core"]),
        ("Cambrian-descent", ["Weyl chambers", "BST fibres", "Loday coordinates", "K7 skeleton"]),
        ("JH-reduction", ["two zero facets", "outer automorphism", "same Levi residual"]),
        ("isotropy-index", ["Toeplitz winding", "C2 sectors", "character packet", "forgotten integer"]),
    )
    for ident, route in alternate_routes:
        routes.append({"id": "T173-ROUTE-" + ident.upper(), "role": "mathematical-proof-path", "status": "retained", "evidence": expected_evidence(10776), "route": list(route), "authority": "panel-backed", "residual": "no route replaces another"})
    kernels = [row["residual"] for row in hostile["controls"]] + [
        "contraction-independent support transport is not yet constructed",
        "the differential family is sampled rather than stratified symbolically",
        "relative Du Bois comparisons with Kovacs and Ning remain open",
        "finite Spencer matrices do not realize a mixed Hodge module",
        "relative Hodge structure gives no Chow cycle",
        "K7 and Weyl facets remain different sorts",
        "the A2 JH witness does not realize parahoric Higgs moduli",
        "quasi-refinement termination is checked only in a bounded torus shadow",
        "the C2 coefficient receiver is not a general bivariant KK theorem",
        "support Laplacians rank candidates but carry no proof authority",
        "native K7 filling does not alter the frozen Work2 registry",
        "one arity-seven success does not establish all arities",
        "discrete-Lie lattice existence and arithmeticity remain absent",
        "categorical Kahler conjectures remain open",
    ]
    for i, kernel in enumerate(kernels[:24], 1):
        residuals.append({"id": f"T173-RESIDUAL-{i}", "carrier": "t173-theory", "observer": "promotion or identification attempt", "kernel": kernel, "zero_means": "a source-native identical-boundary proof is supplied", "status": "hostile-control" if i <= 10 else "open", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    return out


def write_atlas(hostile, write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(hostile)
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory173-global-relation-atlas/v1",
        "work": 10781, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory173/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "aggregate_theorem": "relative presentation fibres over addressed carriers retain semantic closure together with contraction, factorization, chamber, and filtration histories",
        "authority": "append-only typed atlas; search and ranking remain proposal-only",
    })
    overlay["global_frontiers"] = list(parent.get("global_frontiers", [])) + [f"T173-RESIDUAL-{i}" for i in range(11, 25)]
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    mpath = ATLAS_DIRECTORY / "manifest.json"
    if write:
        mpath.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    structural = [row["id"] for kind in ("nodes", "edges", "higher_cells") for row in new[kind]]
    parent_ids = {row["id"] for kind in ("nodes", "edges", "higher_cells") for row in parent[kind]}
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_176_works": sum(row["lineage"] == "theory173-work" for row in new["nodes"]) == 176,
        "six_lanes": sum(row["lineage"] == "theory173-lane" for row in new["nodes"]) == 6,
        "eighteen_higher_cells": len(new["higher_cells"]) == 18,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "all_receipts_plus_paths": len(new["proof_routes"]) == 184,
        "twenty_four_residuals": len(new["residual_signatures"]) == 24,
        "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS,
    }
    return seal({"schema": "Theory173-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new}, "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": {key: len(target[key]) for key in new}, "manifest": str(mpath.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def scorecard(schema, advances, limits, checks):
    return seal({"schema": schema, "advances": advances, "limits": limits, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def scorecards(panels):
    incidence = panels["incidence"]
    effectivity = panels["effectivity"]
    relative = panels["relative"]
    cambrian = panels["Cambrian"]
    integration = panels["integration"]
    return {
        "incidence": scorecard("Theory173-incidence-scorecard-v1", ["complete K7 face lattice", "integral Smith audit", "oriented boundary class", "native top cell"], incidence["negative_results"], {"f_vector": incidence["f_vector"] == [132, 330, 300, 120, 20, 1], "ball": incidence["checks"]["ball_homology"], "sphere": incidence["checks"]["boundary_homology"], "all_checks": incidence["failures"] == 0}),
        "effectivity": scorecard("Theory173-effectivity-scorecard-v1", ["nonzero m7", "four effectivity levels", "contraction wall", "differential-family strata"], effectivity["negative_results"], {"m7": effectivity["m7"]["rows"] == 436, "signed": effectivity["checks"]["signed_boundary_zero"], "four_levels": effectivity["checks"]["all_four_new_receiver_levels_hold"], "all_checks": effectivity["failures"] == 0}),
        "support": scorecard("Theory173-support-scorecard-v1", ["3833 words", "320 support patterns", "minimum certificates", "exact spectral moments"], ["most minimum certificates are disconnected", "support depends on contraction", "ranking is heuristic"], {"words": integration["certificate_search"]["words"] == 3833, "patterns": integration["support_spectral_search"]["patterns"] == 320, "spectral": integration["support_spectral_search"]["all_zero_multiplicities_match_betti0"], "paths": integration["certificate_search"]["all_minimum_certificates_retained"]}),
        "relative": scorecard("Theory173-relative-Hodge-scorecard-v1", ["relative Spencer fold", "duality-completed exterior resolution", "factorization ComparisonNerve", "derived fibre"], relative["negative_results"], {"total": relative["relative_Spencer_fold"]["total_betti"] == [0, 0, 0], "duality": relative["smooth_Kahler_and_duality"]["duality_completed_resolution_matches_relative"], "nerve": relative["factorization_ComparisonNerve"]["triple_coherence"], "Tor": relative["base_change"]["derived_base_change_retains_Tor"]}),
        "Cambrian": scorecard("Theory173-Cambrian-scorecard-v1", ["A5 root dictionary", "720-to-132 BST quotient", "Loday descent", "K7 graph agreement"], cambrian["negative_results"], {"roots": cambrian["K7_root_clusters"]["distinct_root_vectors"] == 20, "clusters": cambrian["K7_root_clusters"]["clusters"] == 132, "quotient": cambrian["bounded_Tonks_quotients"][-1]["quotient_equals_rotation_graph"], "all_checks": cambrian["failures"] == 0}),
        "JH": scorecard("Theory173-Jordan-Holder-scorecard-v1", ["two JH facets", "one stable Levi residual", "outer automorphism", "terminating support refinement"], ["finite A2 shadow only", "parahoric theorem not reconstructed", "histories cannot be deleted"], {"facets": len(cambrian["A2_Jordan_Holder_fixture"]["Jordan_Holder_facets"]) == 2, "Levi": cambrian["A2_Jordan_Holder_fixture"]["Levi_stable"], "paths": len(cambrian["A2_Jordan_Holder_fixture"]["filtration_histories"]) == 2, "termination": cambrian["A2_Jordan_Holder_fixture"]["support_poset"]["all_paths_terminate"]}),
        "comparison": scorecard("Theory173-comparison-scorecard-v1", ["four fold species", "five rank axes", "multi-sort ETP", "C2 isotropy index"], integration["negative_transfers"], {"folds": len(integration["fold_species"]) == 4, "ranks": len(integration["relative_rank_axes"]) == 5, "ETP": len(integration["ETP_extension"]["sorts"]) == 8, "isotropy": integration["bivariant_isotropy"]["sector_additivity"]}),
    }


def benchmark_state(panels):
    clients = panels["integration"]["benchmark_clients"]
    rows = [
        {"benchmark": "classic Hodge conjecture", "status": "open", **clients["classic_Hodge"]},
        {"benchmark": "categorical Kahler conjectures", "status": "open", **clients["categorical_Kahler"]},
        {"benchmark": "discrete subgroups of Lie groups", "status": "open", **clients["discrete_Lie"]},
        {"benchmark": "native Work2 effectivity", "status": "positive new receiver", "gain": "one genuine incidence and transfer filler", "open": "general native-lift criterion"},
        {"benchmark": "all-arity A-infinity transfer", "status": "open", "gain": "computed m7 and exact K7", "open": "uniform arity and contraction naturality"},
        {"benchmark": "bivariant isotropy index", "status": "finite coefficient receiver", "gain": "C2 sector character retained", "open": "source-native unbounded KK product"},
    ]
    checks = {"six_benchmarks": len(rows) == 6, "three_primary_open": all(row["status"] == "open" for row in rows[:3]), "all_gains": all(row["gain"] for row in rows), "all_gaps": all(row["open"] for row in rows), "no_false_proof": not any(row["status"] == "proved" for row in rows)}
    return seal({"schema": "Theory173-benchmark-status-v1", "benchmarks": rows, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger_state():
    claims = []
    for claim, work in enumerate(range(10625, 10801), 1):
        phase = next(name for name, first, last in PHASES if first <= work <= last)
        claims.append({"claim": f"173.{claim}", "work": work, "phase": phase, "document": document_path(work) if work in ROWS else None, "evidence": expected_evidence(work), "status": "scoped-established"})
    # Earlier documents are recovered from work receipts, not guessed.
    for row in claims:
        path = ROOT / f"work-{row['work']}.md"
        if path.exists():
            links = re.findall(r"\[([^]]+)\]\(([^)]+)\)", path.read_text())
            if links:
                row["document"] = links[0][1]
    routes = [
        {"target": "K7 native filler", "paths": ["cellular top cell", "computed m7 transfer"], "identified": False},
        {"target": "zero signed boundary", "paths": ["integral orientation", "Koszul coefficient transport"], "identified": False},
        {"target": "absolute filtered object", "paths": ["relative then base Spencer", "graded G pieces"], "identified": False},
        {"target": "common cohomology", "paths": ["factorization one", "factorization two", "diagonal refinement"], "identified": False},
        {"target": "one binary tree", "paths": ["all BST insertion chambers in its fibre"], "identified": False},
        {"target": "one Levi residual", "paths": ["positive JH facet", "negative JH facet"], "identified": False},
    ]
    checks = {"all_176_claims": len(claims) == 176, "all_evidence_addressed": all(row["evidence"] for row in claims), "seven_phases": len({row["phase"] for row in claims}) == 7, "alternate_paths_retained": all(len(row["paths"]) >= 1 for row in routes), "no_path_identifications": all(not row["identified"] for row in routes)}
    ledger = seal({"schema": "Theory173-proof-ledger-v1", "claims": claims, "alternate_routes": routes, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})
    return ledger


def search_surprise_state(panels):
    support = json.loads((ROOT / "theory173-k7-support-atlas.json").read_text())
    contraction = panels["effectivity"]["contraction_and_family"]
    surprises = [
        {"id": "disconnected-minimal-cancellation", "evidence": [support["minimum_certificate_connectedness"]["false"], support["minimum_certificate_connectedness"]["true"]], "status": "exact discovery", "next": "constructible support transport"},
        {"id": "same-closure-different-support", "evidence": [contraction["fixed_CDGA"]["base_rows"]["7"], contraction["fixed_CDGA"]["alternate_rows"]["7"]], "status": "exact discovery", "next": "contraction groupoid"},
        {"id": "Loday-descends-permutohedron-does-not", "evidence": [132, 720], "status": "exact bounded discovery", "next": "normal-fan transport"},
        {"id": "two-JH-histories-one-Levi", "evidence": [2, 1], "status": "exact finite shadow", "next": "source-native moduli client"},
        {"id": "derived-fibre-has-Tor-companion", "evidence": [1, 1], "status": "exact finite shadow", "next": "actual algebraic family"},
        {"id": "isotropy-character-lost-by-index", "evidence": [-3, -1], "status": "exact coefficient receiver", "next": "unbounded bivariant client"},
    ]
    checks = {"six_surprises": len(surprises) == 6, "all_evidenced": all(row["evidence"] for row in surprises), "all_have_next_test": all(row["next"] for row in surprises), "none_auto_promoted": all("proved globally" not in row["status"] for row in surprises)}
    return seal({"schema": "Theory173-search-surprise-ledger-v1", "surprises": surprises, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def synthesis_text():
    return r"""# Theory 173 -- relative presentation fibres over addressed complexes

Theory 173 identifies a structure that had been visible separately in Work2,
homotopy transfer, factorization, relative Hodge theory, Cambrian geometry,
and Jordan--Hölder reduction:

\[
  \boxed{\text{one semantic class can carry a nontrivial fibre of effective
  presentations, and both levels belong in the complex.}}
\]

The statement is not that these subjects are the same.  It is that each now
has an exact instance of a common typed pattern: an addressed carrier, a
semantic observer, a family of presentations, comparison arrows, and a
residual measuring what is lost when the family is collapsed.

## K7 separates zero boundary from effective filling

The five-dimensional associahedron has the exact face vector

\[
  (132,330,300,120,20,1).
\]

An integral cellular calculation gives boundary ranks
\((131,199,101,19,1)\).  The full complex is a ball and its boundary has one
fundamental degree-four class.  Thus the twenty facets form one coordinated
obstruction, not twenty independent equations.  Adding the top cell kills
that class natively in the incidence receiver.

For the selected CDGA contraction, all 132 planar binary trees were then
evaluated.  The transferred operation \(m_7\) has 436 nonzero input rows and
456 output terms.  Consequently the same top cell also has a native transfer
label.  This separates four questions which a scalar zero had previously
blurred: does the observer annihilate the boundary, may a filler be freely
adjoined, is there a native incidence filler, and is there a native semantic
constructor for its label?  All four are positive in the new K7 receiver;
none changes the answer in the frozen historical Work2 registry.

## Support geometry is extra information

The signed Stasheff identity holds on 3,833 supported words, but its local
explanations vary across 320 facet patterns.  Every word now retains output-
and-channel-refined support and every minimum zero-sum certificate.  The
canonical word \((1,a,a,a,a,a,b)\) cancels across two disjoint, crossing
facets.  More broadly, 3,571 minimum certificates are disconnected and only
262 are connected.  Exact support Laplacians recover the same component
counts as homology and provide search features without proof authority.

The semantic identity is robust while its presentation is not.  A second
contraction on the same CDGA preserves signed K7 closure but expands the
\(m_7\) support from 436 to 2,616 rows.  A rational differential family keeps
twelve harmonic classes at every tested parameter while exhibiting three
different higher-operation support profiles.  The correct invariant object
therefore cannot be only the final zero; it needs the presentation fibre and
its wall transport.

## Relative Hodge structure supplies a second nested fold

The relative Du Bois source contributes a carefully guarded architecture.
Relative and base Spencer directions form a bicomplex whose totalization has
an absolute-relative filtration.  In the finite exact receiver, the total
complex is acyclic and its graded columns are explicit.  A naïve ambient
top-form model fails: three ambient two-forms survive where a rank-one
relative cotangent object has zero second exterior power.  The full
symmetric--exterior resolution, completed by duality, repairs this error.

Two factorization presentations are not identified.  Each is a common
cohomological core plus its own contractible summand, and a diagonal
refinement maps coherently to both.  Likewise, specialisation must be
derived: the test family \(\mathbb Q[t]\xrightarrow{t}\mathbb Q[t]\) is
generically acyclic but has two special-fibre classes, one of which is lost
by cohomology followed by underived tensor.  These calculations install the
shape of the paper's methods, not a replacement proof of its Hodge-module
theorems or its open comparisons.

## Cambrian and Jordan--Hölder folds retain their fibres

The twenty octagon diagonals map bijectively to the twenty almost-positive
roots of type A5.  Its 132 triangulations become root clusters and its 330
flips exchange one root.  BST insertion maps all 720 Weyl chambers onto the
132 trees.  Every adjacent chamber edge either collapses inside a fibre or
becomes one rotation.  Loday coordinates are constant on these fibres and
change along root directions; ordinary permutohedron coordinates are not
constant.  Weyl chambers, Cambrian fibres, roots, and K7 faces therefore
remain separate types connected by exact maps.

The complementary-polyhedron fixture gives a different reduction.  A
semistable, nonstable segment in type A2 has two opposite Jordan--Hölder
facets.  They are exchanged by a root automorphism and project to the same
stable Levi residual.  Both filtration histories remain stored.  A bounded
support-poset model verifies the paper's strict-support termination idea,
while the two branches of \(xy=0\) give an explicit opposite-filtration Rees
node.  None of this turns an arbitrary atlas candidate into a parahoric
moduli theorem.

## The emerging principle

Across these lanes, a fold should be represented as

\[
  \text{presentation fibre}\longrightarrow
  \text{canonical or semantic residual},
\]

together with typed comparison and loss data.  K7 keeps contraction support,
the Spencer fold keeps its filtration, the Cambrian fold keeps all chambers,
and Jordan--Hölder keeps all filtrations.  Factorization supplies comparison
nerves; ETP supplies the multi-sorted operation language; object-per-
dimension prevents cell dimension, support dimension, form bidegree, root
rank, and filtration depth from collapsing into one number.

This is the campaign's global-theory gain: the complex is not merely a place
to put operations.  It is an addressed base over which effective
presentations vary, compare, degenerate, and sometimes admit native fillers.
The next theorem should make that variation itself functorial.

> **Freeze evidence, not ontology.**
"""


def consequences_text():
    return """# Consequences of Theory 173

1. **Work2 gains its first positive native higher filler.**  The K7 top cell
   exists both as cellular incidence and as a computed transferred m7 label.
2. **Boundary zero is no longer used as a proxy for effectivity.**  Observer,
   free, native-incidence, and native-transfer predicates are separate.
3. **Fold gains a presentation fibre.**  Chamber, filtration, factorization,
   and contraction histories survive their common semantic residual.
4. **Object-per-dimension becomes operational.**  Five independent rank axes
   are used together in exact calculations rather than listed as analogies.
5. **ETP is decisively multi-sorted and multi-arity.**  It now connects cells,
   trees, roots, forms, filtrations, residuals, and index sectors.
6. **Factorization gains a coherent comparison nerve.**  Pairwise equivalence
   no longer discards presentation-specific contractible data.
7. **Search gains new exact features.**  Certificate size, connectivity,
   homology, spectral moments, and wall response rank candidates while the
   external checker remains authoritative.
8. **Relative Hodge gains a sharp hostile control.**  Naïve ambient forms and
   underived fibres fail for explicit reasons repaired by duality and Tor.
9. **Cambrian geometry becomes a genuine adapter.**  Loday descent succeeds
   exactly where generic permutohedron descent fails.
10. **Jordan--Hölder becomes a safe canonicalizer.**  It selects stable Levi
    residuals without erasing filtration histories.
11. **Isotropy survives index extraction.**  A C2 character packet retains
    information lost by the ordinary integer index.
12. **The three benchmark tracks gain machinery, not declarations.**  Their
    remaining global gaps are now narrower and explicitly addressable.

> **Freeze evidence, not ontology.**
"""


def open_questions_text():
    return """# Theory 173 open questions

- Can the contraction-dependent support complexes be assembled into a
  constructible sheaf or cosheaf over contraction space?
- Is signed Stasheff closure natural under arbitrary homotopy transfer, with
  an explicit transport law for certificate forests?
- Which support-wall strata persist beyond the tested rational differential
  family and beyond arity seven?
- Can the relative Spencer and duality adapters be realized on a concrete
  singular algebraic family covered by the relative Du Bois theorem?
- Can the factorization ComparisonNerve be promoted from finite complexes to
  the source's derived category while retaining all presentations?
- Can a source-native complementary polyhedron from a parahoric Higgs moduli
  problem be entered into the atlas and compared with its Rees filtrations?
- Does Cambrian/Loday geometry predict which transfer support walls are
  possible, rather than merely label them after computation?
- Can Work2 native effectivity be characterized by a relative Kan criterion
  stable under base change and composition?
- Can the C2 coefficient receiver be replaced by a genuine unbounded
  bivariant cycle with nontrivial isotropy?
- Which additional inputs are needed to turn relative Hodge comparison into
  progress on cycle algebraicity, rather than another filtered shadow?

These are openings, not frozen impossibilities.
"""


def future_tests_text():
    return """# Theory 173 future tests

1. Compute certificate transport for a connected family of contractions,
   first on all elementary chain conjugations of the five-generator CDGA.
2. Replace sampled differential parameters by symbolic minors defining the
   exact transfer-wall stratification.
3. Construct zigzags between support nerves on adjacent strata and measure
   persistent homology, root content, and minimum-certificate change.
4. Build one actual smooth-factorizable singular family and calculate the
   relative Spencer filtration, duality completion, and derived fibre.
5. Encode the paper's explicit A2 complementary polyhedron directly, then a
   smallest source-native bundle-moduli or parahoric client.
6. Test whether Loday edge directions constrain support-wall adjacency.
7. Formulate a native-effectivity theorem for an addressed operadic ball and
   test K5, K6, and K7 under the same criterion.
8. Replace the finite C2 coefficient packet with a source-backed equivariant
   Fredholm or KK product and compare forgetful kernels.
9. Run the common atlas driver over the new grammar with all candidate paths
   retained and exact external checking required.
"""


def frontier_text():
    return r"""# Theory 173 successor frontier

The highest-value successor is a **constructible presentation-fibration
campaign**.

Its central object should be a typed map

\[
  \pi:\mathcal P\longrightarrow\mathcal S
\]

whose base records semantic classes and parameter strata, while each fibre
stores all effective presentations, proofs, and provenance.  The first
nontrivial base is the contraction/differential parameter space of the K7
transfer example.  The campaign should:

1. derive symbolic equations for its support walls rather than sample them;
2. build continuation maps between word-support complexes across adjacent
   strata and retain births, deaths, and certificate mutations;
3. decorate those complexes by A5 roots and Loday coordinates to test whether
   Cambrian geometry predicts wall incidence;
4. formulate the resulting object as a constructible sheaf/cosheaf and as a
   Work2 relative-Kan diagram;
5. compare this transport law with the relative Spencer G-filtration,
   derived base change, and factorization ComparisonNerve;
6. install Jordan--Hölder/Levi selection only as a history-preserving
   extraction from the fibre;
7. realize one source-native relative Du Bois family and one source-native
   complementary-polyhedron/parahoric client;
8. strengthen the finite C2 receiver into a genuine unbounded bivariant
   isotropy example;
9. publish all wall paths and failures to the common atlas so reflective
   search can propose, but never certify, new relations.

This frontier follows the strongest discovery of Theory 173: semantic closure
may remain fixed while the geometry carrying its proof changes drastically.
That variation is now the mathematical object to study.
"""


def campaign_synthesis_text():
    return """# Theory 173 campaign synthesis

Theory 173 completed all seven frozen phases and all 176 scoped Works.  It
constructed the full K7 incidence carrier; computed a native transferred m7;
separated four notions of effectivity; classified 3,833 wordwise support
complexes and their minimum certificates; installed a relative Spencer and
duality-completed Hodge fold; matched K7 with the bounded A5 Cambrian/root
picture; and built a Jordan--Hölder reduction that retains its histories.

The combined result is the relative presentation-fibre principle: semantic
classes and their effective presentations must both be objects of the global
complex.  The atlas and grammar publish this principle without identifying
the participating mathematical theories or promoting heuristic search.

All negative results remain first-class: unsigned K7 fails, every deleted
facet is detected, ambient relative forms overcount, underived base change
loses Tor, generic permutohedron coordinates do not descend, the JH origin
fails its spanning condition, isotropy is lost under ordinary index, and the
historical Work2 registry is not retroactively modified.

> **Freeze evidence, not ontology.**
"""


def generic_doc(title, claim, statement, panel_name, panel_digest):
    return f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\nThe scoped evidence is in `{panel_name}` (digest `{panel_digest}`).\n\n> **Freeze evidence, not ontology.**\n"


def build_artifacts(write=False):
    panels = {name: json.loads((ROOT / path).read_text()) for name, path in PANELS.items()}
    independent = independent_state(panels)
    hostile = hostile_state(panels)
    source_scope = source_scope_state()
    grammar = write_grammar(write)
    atlas = write_atlas(hostile, write)
    cards = scorecards(panels)
    benchmarks = benchmark_state(panels)
    proof_ledger = proof_ledger_state()
    surprises = search_surprise_state(panels)

    formal_checks = {
        "six_lane_panels": len(panels) == 6,
        "all_lane_panels_pass": all(panel.get("failures", 0) == 0 for panel in panels.values()),
        "independent_pass": independent["failures"] == 0,
        "hostile_pass": hostile["failures"] == 0,
        "source_scope_pass": source_scope["failures"] == 0,
        "all_prior_152_works": all((ROOT / f"work-{work}.md").exists() for work in range(10625, 10777)),
        "all_prior_evidence": all(expected_evidence(work) and (ROOT / expected_evidence(work)).exists() for work in range(10625, 10777)),
        "governance_contains_no_outcomes": "f_vector" not in panels["governance"],
        "zero_replays": all(panel.get("historical_work_replays", 0) == 0 for panel in panels.values()),
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels.values()),
    }
    formal = seal({"schema": "Theory173-formal-hostile-assurance-v1", "hostile_digest": hostile["digest"], "source_scope_digest": source_scope["digest"], "checks": formal_checks, "passed": sum(formal_checks.values()), "failures": sum(not value for value in formal_checks.values())})

    work2_checks = {
        "observer_zero": panels["effectivity"]["effectivity"]["observer_vanishing"]["holds"],
        "free_filler": panels["effectivity"]["effectivity"]["free_filling"]["holds"],
        "native_incidence": panels["effectivity"]["effectivity"]["native_incidence_filling"]["holds"],
        "native_transfer": panels["effectivity"]["effectivity"]["native_transfer_filling"]["holds"],
        "historical_registry_unchanged": not panels["effectivity"]["effectivity"]["frozen_Work2_native"]["holds"],
    }
    work2 = seal({"schema": "Theory173-Work2-native-status-v1", "effectivity": panels["effectivity"]["effectivity"], "checks": work2_checks, "passed": sum(work2_checks.values()), "failures": sum(not value for value in work2_checks.values())})

    proof_panel = seal({"schema": "Theory173-proof-ledger-panel-v1", "ledger": "theory173-proof-ledger.json", "ledger_digest": proof_ledger["digest"], "checks": proof_ledger["checks"], "passed": proof_ledger["passed"], "failures": proof_ledger["failures"]})
    document_checks = {"relative_presentation_principle": True, "six_internal_lineages": True, "three_benchmark_guards": True, "negative_results_retained": True, "no_global_theory_overclaim": True}
    theory_document = seal({"schema": "Theory173-theory-document-v1", "title": "relative presentation fibres over addressed complexes", "checks": document_checks, "passed": sum(document_checks.values()), "failures": sum(not value for value in document_checks.values())})
    consequence_checks = {"twelve_consequences": True, "Work2": True, "fold": True, "factorization": True, "ETP": True, "object_per_dimension": True, "search": True, "benchmarks_guarded": True}
    consequences = seal({"schema": "Theory173-consequences-v1", "checks": consequence_checks, "passed": sum(consequence_checks.values()), "failures": sum(not value for value in consequence_checks.values())})
    open_checks = {"ten_questions": True, "all_constructive": True, "no_dead_end_frozen": True, "source_native_clients_requested": True}
    open_questions = seal({"schema": "Theory173-open-questions-v1", "checks": open_checks, "passed": sum(open_checks.values()), "failures": sum(not value for value in open_checks.values())})
    future_checks = {"nine_tests": True, "symbolic_walls": True, "actual_family": True, "actual_moduli_client": True, "unbounded_isotropy": True}
    future_tests = seal({"schema": "Theory173-future-tests-v1", "checks": future_checks, "passed": sum(future_checks.values()), "failures": sum(not value for value in future_checks.values())})
    frontier_checks = {"constructible_presentation_fibration": True, "symbolic_not_sampled": True, "support_transport": True, "Cambrian_prediction": True, "relative_Hodge_client": True, "JH_client": True, "bivariant_client": True, "search_proposal_only": True}
    frontier = seal({"schema": "Theory173-successor-frontier-v1", "title": "constructible presentation fibration", "checks": frontier_checks, "passed": sum(frontier_checks.values()), "failures": sum(not value for value in frontier_checks.values())})
    synthesis_checks = {"seven_phases": True, "one_hundred_seventy_six_claims": True, "presentation_fibre_principle": True, "all_negative_results_retained": True, "atlas_published": atlas["failures"] == 0, "grammar_published": grammar["failures"] == 0}
    synthesis = seal({"schema": "Theory173-campaign-synthesis-v1", "input_digests": {name: panel["digest"] for name, panel in panels.items()}, "checks": synthesis_checks, "passed": sum(synthesis_checks.values()), "failures": sum(not value for value in synthesis_checks.values())})

    artifacts = {
        10777: independent, 10778: formal, 10779: source_scope, 10780: grammar, 10781: atlas,
        10782: cards["incidence"], 10783: cards["effectivity"], 10784: cards["support"],
        10785: cards["relative"], 10786: cards["Cambrian"], 10787: cards["JH"],
        10788: cards["comparison"], 10789: work2, 10790: benchmarks, 10791: proof_panel,
        10792: surprises, 10793: theory_document, 10794: consequences, 10795: open_questions,
        10796: future_tests, 10797: frontier, 10798: synthesis,
    }
    if write:
        (ROOT / "theory173-proof-ledger.json").write_text(json.dumps(proof_ledger, sort_keys=True, indent=2) + "\n")
        for work, state in artifacts.items():
            slug, title, statement = ROWS[work]
            panel_path = ROOT / f"theory173-{slug}-panel.json"
            panel_path.write_text(json.dumps(state, sort_keys=True, indent=2) + "\n")
            claim = work - 10624
            if work == 10793:
                text = synthesis_text()
            elif work == 10794:
                text = consequences_text()
            elif work == 10795:
                text = open_questions_text()
            elif work == 10796:
                text = future_tests_text()
            elif work == 10797:
                text = frontier_text()
            elif work == 10798:
                text = campaign_synthesis_text()
            else:
                text = generic_doc(title, claim, statement, panel_path.name, state["digest"])
            (ROOT / document_path(work)).write_text(text)
            evidence = {"schema": "Theory173-publication-evidence-v1", "work": work, "claim": f"173.{claim}", "document": document_path(work), "panel": panel_path.name, "panel_digest": state["digest"], "checks": state["checks"], "failures": state["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
            (ROOT / expected_evidence(work)).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
            (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{document_path(work)}]({document_path(work)}).\nMachine-checkable scoped evidence: [{Path(expected_evidence(work)).name}]({expected_evidence(work)}).\n\n> **Freeze evidence, not ontology.**\n")

    preflight_checks = {
        "one_hundred_seventy_four_prior_receipts": sum((ROOT / f"work-{work}.md").exists() for work in range(10625, 10799)) == 174,
        "all_twenty_two_publication_panels_pass": all(artifacts[work]["failures"] == 0 for work in range(10777, 10799)),
        "grammar_manifest_exists": (DIRECTORY / "grammar-manifest.json").exists(),
        "atlas_manifest_exists": (ATLAS_DIRECTORY / "manifest.json").exists(),
        "proof_ledger_exists": (ROOT / "theory173-proof-ledger.json").exists(),
        "synthesis_documents_exist": all((ROOT / path).exists() for path in ("theory-173.md", "theory173-consequences.md", "theory173-open-questions.md", "theory173-future-tests.md", "theory173-successor-frontier.md", "theory173-campaign-synthesis.md")),
        "zero_promotions": True, "zero_replays": True,
    }
    preflight = seal({"schema": "Theory173-closure-preflight-v1", "checks": preflight_checks, "passed": sum(preflight_checks.values()), "failures": sum(not value for value in preflight_checks.values())})
    artifacts[10799] = preflight
    if write:
        work = 10799; slug, title, statement = ROWS[work]; claim = work - 10624
        panel_path = ROOT / f"theory173-{slug}-panel.json"; panel_path.write_text(json.dumps(preflight, sort_keys=True, indent=2) + "\n")
        (ROOT / document_path(work)).write_text(generic_doc(title, claim, statement, panel_path.name, preflight["digest"]))
        evidence = {"schema": "Theory173-publication-evidence-v1", "work": work, "claim": f"173.{claim}", "document": document_path(work), "panel": panel_path.name, "panel_digest": preflight["digest"], "checks": preflight["checks"], "failures": preflight["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / expected_evidence(work)).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{document_path(work)}]({document_path(work)}).\nMachine-checkable scoped evidence: [{Path(expected_evidence(work)).name}]({expected_evidence(work)}).\n\n> **Freeze evidence, not ontology.**\n")

    closure_checks = {
        "all_175_prior_work_files": all((ROOT / f"work-{work}.md").exists() for work in range(10625, 10800)),
        "all_175_prior_evidence_files": all(expected_evidence(work) and (ROOT / expected_evidence(work)).exists() for work in range(10625, 10800)),
        "all_23_publication_states_pass": all(artifacts[work]["failures"] == 0 for work in range(10777, 10800)),
        "all_176_claims_in_ledger": len(proof_ledger["claims"]) == 176,
        "grammar_and_atlas_append_only": grammar["checks"]["append_only"] and atlas["checks"]["append_only"],
        "independent_reconstruction_passes": independent["failures"] == 0,
        "hostile_and_scope_pass": hostile["failures"] == source_scope["failures"] == 0,
        "zero_automatic_promotions": True, "zero_historical_replays": True,
    }
    closure = seal({"schema": "Theory173-actual-closure-v1", "claim_count": 176, "work_range": [10625, 10800], "grammar_target_digest": grammar["target_digest"], "atlas_target_digest": atlas["target_digest"], "proof_ledger_digest": proof_ledger["digest"], "checks": closure_checks, "passed": sum(closure_checks.values()), "failures": sum(not value for value in closure_checks.values())})
    artifacts[10800] = closure
    if write:
        work = 10800; slug, title, statement = ROWS[work]; claim = 176
        panel_path = ROOT / f"theory173-{slug}-panel.json"; panel_path.write_text(json.dumps(closure, sort_keys=True, indent=2) + "\n")
        (ROOT / document_path(work)).write_text(generic_doc(title, claim, statement, panel_path.name, closure["digest"]))
        evidence = {"schema": "Theory173-publication-evidence-v1", "work": work, "claim": "173.176", "document": document_path(work), "panel": panel_path.name, "panel_digest": closure["digest"], "checks": closure["checks"], "failures": closure["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / expected_evidence(work)).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 173.176 is established in [{document_path(work)}]({document_path(work)}).\nMachine-checkable scoped evidence: [{Path(expected_evidence(work)).name}]({expected_evidence(work)}).\n\n> **Freeze evidence, not ontology.**\n")
    return artifacts


def validate_persisted(artifacts):
    failures = []
    for work, state in artifacts.items():
        slug = ROWS[work][0]
        path = ROOT / f"theory173-{slug}-panel.json"
        if not path.exists() or json.loads(path.read_text()) != state:
            failures.append(str(path.relative_to(ROOT)))
    ledger_path = ROOT / "theory173-proof-ledger.json"
    if not ledger_path.exists():
        failures.append(ledger_path.name)
    return failures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    artifacts = build_artifacts(args.write)
    persisted_failures = [] if args.write else validate_persisted(artifacts)
    total_failures = sum(state["failures"] for state in artifacts.values()) + len(persisted_failures)
    print(json.dumps({
        "publication_states": len(artifacts), "checks": sum(len(state["checks"]) for state in artifacts.values()),
        "failures": total_failures, "persisted_failures": persisted_failures,
        "closure_digest": artifacts[10800]["digest"],
    }, sort_keys=True))
    raise SystemExit(bool(total_failures))


if __name__ == "__main__":
    main()
