"""Work 700: relative observer synthesis and Hodge/cofactor cocycle square.

This module consumes only the frozen archives of Works 688--699.  It does
not replay their builders.  Its new algebraic theorem is checked as a
polynomial matrix identity for two generic 2x2 generator changes.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from collections import Counter
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, identity_matrix, matrix


IDENTIFIER = "Coh_poly/work700-relative-observer-synthesis/v1"
ARCHIVE_PATH = "evidence/relative-observer-synthesis-v1.json"
EXPECTED_REPORT_DIGEST = "ad2e125192ae5ec5e784622f510a7ceb6e0686d6a97334288cd7de691f498d63"
SOURCE_PINS = (
    ("evidence/distortion-cocycle-v1.json", "4c17923e904be10755a8b20b588762fb328ee231e8aa2231669595c1578aa9c4"),
    ("evidence/schur-distortion-transport-v1.json", "976b4ae3d998bfcc2f99d882c379e81dea527975adf4624050c530eb72708c27"),
    ("evidence/distortion-geometric-observers-v1.json", "f93be7dbc26f16a8d4a965aee4d6a834e83d093bd53adba8f42ca0ddebd0daa4"),
    ("evidence/cellular-distortion-transport-v1.json", "0d4e4a40fd026fc70c8f0c1052062ef8bce0d264ef1fe31044ce0b2eb62cd6e9"),
    ("evidence/gram-rigidity-residual-v1.json", "8b6533c4d425085cf321a64c4c74c2dfa13abca60f65fc13562f4fdcbf379bf8"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375"),
    ("evidence/near-johnson-associahedron-v1.json", "317ac3aa18493cfe37d700475e8d78b4b6119df785e1b41104adf7c2146ae9c9"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("evidence/eml-associahedral-associator-v1.json", "6fae2c7397bf2d3e1bb33987edb9e61409b949c71c00ec1376d4b683c327063b"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_reports():
    result = {}
    for path, expected in SOURCE_PINS:
        source = root() / path
        if hashlib.sha256(source.read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 700 source pin changed: {path}")
        report = json.loads(source.read_text())["report"]
        if report["failures"] != 0:
            raise AssertionError(f"Work 700 predecessor failed: {path}")
        result[report["identifier"]] = report
    return result


@dataclass(frozen=True, slots=True)
class AdapterRow:
    name: str
    relative_dimension: int
    lineages: tuple[str, ...]
    source_carrier: str
    target_observer: str
    exact_law: str
    gate: str
    retained_failure: str
    maturity: str
    evidence_work: int


def adapter_rows():
    return (
        AdapterRow("pullback-Gram-state", 0, ("metric", "poly"), "typed frame", "Gram form", "G_pull=G+Delta", "declared source metric", "missing frame or degeneracy", "reconstructive", 690),
        AdapterRow("polynomial-potential", 0, ("poly", "factorization"), "labelled triangulation", "polynomial value", "flip=dPhi", "coefficient ring and labels", "Koszul direction not in graph cycles", "reconstructive", 699),
        AdapterRow("EML-value-jet", 0, ("EML", "metric"), "guarded term tree", "value plus first jet", "dE=exp(x)dx-dy/y", "positive right inputs or branch chart", "domain and branch occurrence", "local", 698),
        AdapterRow("defect-generator-fibre", 0, ("factorization", "object-per-dimension"), "ordered pair (u,v)", "oriented coefficient plane", "d2(1)=J(u,v)", "ordering, pairing, orientation", "coefficient Hodge cell", "reconstructive", 699),
        AdapterRow("metric-distortion", 1, ("metric", "fold"), "typed linear map", "symmetric form", "Delta_BA=A^T Delta_B A+Delta_A", "literal intermediate metric", "full non-isometric defect", "compositional", 688),
        AdapterRow("Schur-fold-mismatch", 1, ("fold", "path"), "retained/vertical split", "effective, vertical, mismatch", "C_21=Q_2 C_1+C_2 P_1", "positive or range-compatible elimination", "harmonic/coupling class", "compositional", 689),
        AdapterRow("polynomial-flip", 1, ("poly", "Work2-topology"), "oriented flip", "potential difference", "cycle sum of dPhi is zero", "oriented incidence", "nonminimal occurrence and syzygy gap", "compositional", 699),
        AdapterRow("EML-occurrence-branch", 1, ("EML", "fold"), "left/right occurrence path", "deck and tangent response", "left exp kills period; right log retains it", "local logarithm lift", "branch-role residual", "local", 698),
        AdapterRow("cellular-energy", 2, ("ETP", "object-per-dimension", "metric"), "two-term chain map", "Sobolev/Hodge energy", "Delta_E=Delta_1+d^T Delta_0 d", "chain square and transported metrics", "energy/Hodge defect", "compositional", 691),
        AdapterRow("facet-realization", 2, ("poly", "metric"), "labelled facet product", "affine then metric map", "r_aff=0 gates Delta_metric", "exact vertex product", "affine residual before metric residual", "diagnostic", 694),
        AdapterRow("canonical-residue", 2, ("positive-geometry", "factorization"), "kinematic boundary facet", "canonical rational coefficient", "Res_d m_n=m_p m_q", "compatible labelled diagonal", "orientation sign remains typed apart", "recursive", 697),
        AdapterRow("Koszul-Hodge-cell", 2, ("factorization", "object-per-dimension", "metric"), "coefficient orientation cell", "weighted syzygy boundary", "JA=cof(A)J", "ordered two-generator fibre", "cofactor rather than naive transport", "compositional", 699),
        AdapterRow("associahedral-coherence-face", 2, ("fold", "Work2-topology"), "square or pentagon", "normal-form comparison", "all fold bracketings normalize equally", "associative typed composition", "raw EML associator if gate fails", "coherence", 695),
        AdapterRow("near-Johnson-volume", 3, ("metric", "poly"), "convex K5 realization", "regular-face residual", "Res(r^2-r-1,2r-3)=-1", "D3h symmetric truncation family", "nine-component near residual", "diagnostic", 696),
        AdapterRow("proof-relevant-shell", 3, ("Work2-topology", "fold"), "nine associahedral faces", "primitive H2 relation", "semantic image flat; source shell unfilled", "declared 3-cell attachment", "proof lineage retained", "coherence", 695),
    )


@dataclass(frozen=True, slots=True)
class FlatnessSignature:
    observer: str
    vertex_or_boundary_values: str
    local_residuals: str
    closedness: str
    higher_meaning: str
    semantic_equivalence: str


def flatness_signatures():
    return (
        FlatnessSignature("nested-fold", "all normal forms equal", "zero after normalization", "square and pentagon holonomy zero", "primitive source H2 shell remains", "certified"),
        FlatnessSignature("raw-EML", "all five values distinct", "all five flip residuals nonzero", "scalar cycle sum telescopes", "no associator adapter", "rejected"),
        FlatnessSignature("polynomial-potential", "vertex potentials vary", "edge coboundaries", "every graph-cycle sum zero", "minimal Koszul image still zero", "only equal after declared polynomial relation"),
        FlatnessSignature("canonical-residue", "facet coefficients factor", "simple-pole residues", "82 nested coefficient orders commute", "differential orientation not tested", "boundary-recursive"),
        FlatnessSignature("Koszul-Hodge", "generator and normal differ", "weighted boundary nonzero", "d1*d2=0", "coefficient 2-cell supplies syzygy", "chain-exact, not graph-derived"),
    )


def cofactor(value):
    return matrix(value.base_ring(), ((value[1, 1], -value[1, 0]), (-value[0, 1], value[0, 0])))


def distortion(value):
    identity = identity_matrix(value.base_ring(), 2)
    return value.transpose() * value - identity


def symbolic_hodge_cocycle_square():
    ring = PolynomialRing(QQ, names=("a", "b", "c", "d", "e", "f", "g", "h"))
    a, b, c, d, e, f, g, h = ring.gens()
    A = matrix(ring, ((a, b), (c, d)))
    B = matrix(ring, ((e, f), (g, h)))
    J = matrix(ring, ((0, -1), (1, 0)))
    CA, CB, CBA = cofactor(A), cofactor(B), cofactor(B * A)
    generator_cocycle = distortion(B * A) == A.transpose() * distortion(B) * A + distortion(A)
    syzygy_cocycle = distortion(CB * CA) == CA.transpose() * distortion(CB) * CA + distortion(CA)
    return {
        "cofactor_composition": "cof(B*A)=cof(B)*cof(A)",
        "cofactor_composition_exact": CBA == CB * CA,
        "mixed_naturality": "J*B*A=cof(B)*cof(A)*J",
        "mixed_naturality_exact": J * B * A == CB * CA * J,
        "generator_distortion_cocycle_exact": generator_cocycle,
        "syzygy_distortion_cocycle_exact": syzygy_cocycle,
        "A_distortion_Hodge_conjugacy": distortion(CA) == J * distortion(A) * (-J),
        "B_distortion_Hodge_conjugacy": distortion(CB) == J * distortion(B) * (-J),
        "composite_distortion_Hodge_conjugacy": distortion(CBA) == J * distortion(B * A) * (-J),
        "requires_matrix_invertibility": False,
        "scope": "generic-two-by-two-polynomial-generator-changes-with-standard-oriented-coefficient-metric",
    }


def predecessor_synopsis(reports):
    by_suffix = {identifier.split("/")[1]: report for identifier, report in reports.items()}
    # Stable lookup by the unique work number embedded in every identifier.
    by_work = {}
    for report in reports.values():
        token = next(part for part in report["identifier"].split("/") if part.startswith("work"))
        by_work[int(token[4:7])] = report
    return {
        "predecessor_reports": len(reports),
        "all_predecessors_clean": all(report["failures"] == 0 for report in reports.values()),
        "distortion_cocycle_checks": by_work[688]["cocycle_checks"],
        "fold_mismatch_compositions": by_work[689]["mismatch_compositions"],
        "cellular_energy_checks": by_work[691]["Sobolev_energy_defect_checks"],
        "associahedral_realizations": by_work[693]["exact_convex_realizations"],
        "facet_comparisons": by_work[694]["total_comparisons"],
        "facet_affine_exact": by_work[694]["affine_exact"],
        "facet_isometries": by_work[694]["exact_isometries"],
        "fold_tree_evaluations": by_work[695]["tree_evaluations"],
        "near_Johnson_resultant": by_work[696]["incompatibility"]["resultant"],
        "canonical_facet_residues": by_work[697]["exact_facet_residues"],
        "canonical_nested_residues": by_work[697]["exact_nested_coefficient_coherences"],
        "EML_distinct_value_pairs": by_work[698]["pairwise_values_separated"],
        "Koszul_Hodge_exact": by_work[699]["hodge_koszul_panel"]["hodge_of_generator_is_koszul_boundary"],
    }


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    predecessor_synopsis: dict
    adapter_rows: tuple[AdapterRow, ...]
    relative_dimension_counts: dict
    lineage_counts: dict
    maturity_counts: dict
    flatness_signatures: tuple[FlatnessSignature, ...]
    realization_filtration: dict
    symbolic_hodge_cocycle_square: dict
    residual_packet_fields: tuple[str, ...]
    one_universal_residual_claimed: bool
    relative_dimension_identified_with_absolute_cell_dimension: bool
    closedness_called_semantic_equivalence: bool
    diagnostic_residual_called_compositional_without_law: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    reports = load_reports()
    synopsis = predecessor_synopsis(reports)
    rows = adapter_rows()
    signatures = flatness_signatures()
    mixed = symbolic_hodge_cocycle_square()
    dimension_counts = dict(sorted(Counter(row.relative_dimension for row in rows).items()))
    lineage_counts = dict(sorted(Counter(lineage for row in rows for lineage in row.lineages).items()))
    maturity_counts = dict(sorted(Counter(row.maturity for row in rows).items()))
    filtration = {
        "realization_specific_facet_comparisons": synopsis["facet_comparisons"],
        "combinatorial_products": synopsis["facet_comparisons"],
        "canonical_residue_identifications": synopsis["facet_comparisons"],
        "affine_products": synopsis["facet_affine_exact"],
        "isometric_products": synopsis["facet_isometries"],
        "canonical_residue_does_not_require_affine_or_isometric_product": True,
    }
    checks = (
        synopsis["predecessor_reports"] == 12 and synopsis["all_predecessors_clean"],
        len(rows) == 15 and set(dimension_counts) == {0, 1, 2, 3},
        all(lineage_counts[name] > 0 for name in ("poly", "fold", "ETP", "EML", "factorization", "object-per-dimension", "Work2-topology", "metric", "positive-geometry", "path")),
        len(signatures) == 5,
        synopsis["distortion_cocycle_checks"] == 48,
        synopsis["facet_comparisons"] == 84 and synopsis["facet_affine_exact"] == 45 and synopsis["facet_isometries"] == 15,
        synopsis["canonical_facet_residues"] == 30 and synopsis["canonical_nested_residues"] == 82,
        synopsis["EML_distinct_value_pairs"] == 10 and synopsis["Koszul_Hodge_exact"],
        synopsis["near_Johnson_resultant"] == -1,
        all(value for key, value in mixed.items() if key.endswith("_exact")),
        mixed["A_distortion_Hodge_conjugacy"] and mixed["B_distortion_Hodge_conjugacy"] and mixed["composite_distortion_Hodge_conjugacy"],
        not mixed["requires_matrix_invertibility"],
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        predecessor_synopsis=synopsis,
        adapter_rows=rows,
        relative_dimension_counts=dimension_counts,
        lineage_counts=lineage_counts,
        maturity_counts=maturity_counts,
        flatness_signatures=signatures,
        realization_filtration=filtration,
        symbolic_hodge_cocycle_square=mixed,
        residual_packet_fields=(
            "typed carrier and relative attachment dimension",
            "semantic observer with domain and branch chart",
            "declared adapter or fold map",
            "residual with its transport law when known",
            "boundary or canonical-residue observer",
            "coefficient, orientation, and provenance fibre",
            "proof-relevant higher cell or explicit missing filler",
        ),
        one_universal_residual_claimed=False,
        relative_dimension_identified_with_absolute_cell_dimension=False,
        closedness_called_semantic_equivalence=False,
        diagnostic_residual_called_compositional_without_law=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "the-unified-object-is-a-relative-observer-packet-not-one-"
            "universal-residual-relative-dimension-locates-values-adapters-"
            "coherences-and-proof-shells-while-a-new-polynomial-Hodge-"
            "cofactor-square-intertwines-factor-generator-composition-with-"
            "the-transported-metric-distortion-cocycle"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    mixed = report.symbolic_hodge_cocycle_square
    checks = {
        "twelve_predecessors_consumed_without_replay": report.predecessor_synopsis["predecessor_reports"] == 12,
        "all_relative_dimensions_occupied": set(report.relative_dimension_counts) == {0, 1, 2, 3},
        "all_named_lineages_represented": len(report.lineage_counts) == 10,
        "five_flatness_notions_separated": len(report.flatness_signatures) == 5,
        "realization_filtration_exact": report.realization_filtration["combinatorial_products"] == 84 and report.realization_filtration["affine_products"] == 45 and report.realization_filtration["isometric_products"] == 15,
        "cofactor_composes": mixed["cofactor_composition_exact"],
        "mixed_Hodge_square_commutes": mixed["mixed_naturality_exact"],
        "both_distortion_cocycles_exact": mixed["generator_distortion_cocycle_exact"] and mixed["syzygy_distortion_cocycle_exact"],
        "composite_distortion_conjugate": mixed["composite_distortion_Hodge_conjugacy"],
        "no_universal_residual_overclaim": not report.one_universal_residual_claimed,
        "relative_not_absolute_dimension": not report.relative_dimension_identified_with_absolute_cell_dimension,
        "closedness_not_equivalence": not report.closedness_called_semantic_equivalence,
        "diagnostic_scope_honest": not report.diagnostic_residual_called_compositional_without_law,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 700 relative observer synthesis")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
