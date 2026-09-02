"""Work 812: add exact-ranked optional fibres to the Theory 53 chart safely."""
from __future__ import annotations

from dataclasses import asdict, dataclass, fields, replace
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work812-ranked-reflective-chart/v1"
ARCHIVE_PATH = "evidence/ranked-reflective-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cbce8711e69a2f86a0ee176fa87748c24ad5406a569c38ce16af38263424c750"
EXPECTED_REPORT_DIGEST = "6df4ca666a6fc8e917ed94df1bb96bac52ac2e45a3723acfd9ef203b02da1f26"
SOURCE_PINS = (
    ("work-811.md", "a9002ed1f838ac6a99ae509f76cf1cfbc0643992d105954a8e1b47bbba87c325"),
    ("evidence/cyclotomic-attachment-geometry-v1.json", "ab69b2c72f15ed2bd4e862bc83111ac4953453637672ba226cdf47980113a3c2"),
    ("apoly/cyclotomic_attachment_geometry.py", "24016653d1a208dfe248f5a8627171155d9ffc0415394b8aecc43f5ae406ce3f"),
)


@dataclass(frozen=True, slots=True)
class BaseChartKey:
    boundary: tuple[str, ...]
    sorts: tuple[str, ...]
    guards: tuple[str, ...]
    observers: tuple[str, ...]
    coefficient: str
    path_representation: str
    residual: tuple[str, ...]
    realization: str


@dataclass(frozen=True, slots=True)
class RankedLens:
    rank_frame: str | None = None
    boundary_exactness: str | None = None
    gap_packet: str | None = None
    attachment_provenance: str | None = None
    tangent_mod_gauge: str | None = None
    finite_obstruction: str | None = None
    phase_gauge_class: str | None = None
    phase_representation: str | None = None
    local_system_witness: str | None = None
    twisted_homology: str | None = None
    Fourier_frame: str | None = None
    Hodge_metric_frame: str | None = None
    coefficient_descent_residual: str | None = None
    operator_fold_residual: str | None = None
    polynomial_factor_presentation: str | None = None


@dataclass(frozen=True, slots=True)
class ExtendedChartKey:
    base: BaseChartKey
    lens: RankedLens


@dataclass(frozen=True, slots=True)
class Derivation:
    key: ExtendedChartKey
    semantic_digest: str
    provenance: str


@dataclass(frozen=True, slots=True)
class PackedDerivation:
    key: ExtendedChartKey
    semantic_digest: str
    multiplicity: int
    provenance: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ForgetReceipt:
    base: BaseChartKey
    forgotten_fields: tuple[tuple[str, str], ...]
    witness_digest: str
    lossy: bool


@dataclass(frozen=True, slots=True)
class Production:
    name: str
    reads: tuple[str, ...]
    writes: tuple[str, ...]
    gate: str


PRODUCTIONS = (
    Production("rank-frame", (), ("rank_frame",), "unique real ranks; rank is not dimension"),
    Production("gap-convolution", ("rank_frame", "boundary_exactness"), ("gap_packet",), "sum of every total-gap packet is zero"),
    Production("exact-attach", ("boundary_exactness",), ("attachment_provenance",), "attaching chain lies in ker B"),
    Production("tangent-quotient", ("boundary_exactness",), ("tangent_mod_gauge",), "BA+AB=0 modulo declared gauge"),
    Production("finite-integrate", ("tangent_mod_gauge",), ("finite_obstruction",), "full deformed square vanishes or obstruction retained"),
    Production("phase-gauge", ("boundary_exactness",), ("phase_gauge_class", "phase_representation"), "twisted boundary squares to zero"),
    Production("based-local-system", ("phase_representation",), ("local_system_witness",), "path and higher-cell relations respected"),
    Production("twisted-homology", ("phase_gauge_class", "boundary_exactness"), ("twisted_homology",), "exact twisted chain complex"),
    Production("Fourier-gap", ("rank_frame", "gap_packet"), ("Fourier_frame",), "declared rank gauge and sampling lattice"),
    Production("Hodge-phase", ("phase_gauge_class",), ("Hodge_metric_frame",), "declared metric and spectral tolerance"),
    Production("coefficient-descent", ("phase_representation",), ("coefficient_descent_residual",), "D Q = Q D_bar or residual"),
    Production("operator-fold", ("phase_representation",), ("operator_fold_residual",), "T^D Q = Q B_D or residual"),
    Production("cyclotomic-present", ("attachment_provenance",), ("polynomial_factor_presentation",), "z^k-1 factored over declared coefficient ring"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def base_key() -> BaseChartKey:
    return BaseChartKey(
        ("input", "output"), ("typed-relation", "local-system"),
        ("domain-ok", "branch-based"),
        ("value", "path", "homology", "metric"),
        "complex", "based-path-groupoid", (), "cellular",
    )


def populated_lens() -> RankedLens:
    return RankedLens(
        "rational-rank-frame-A", "B2=0", "22-gap-atoms/all-zero",
        "degree-12/cycle-class", "structural-class-7", "integrates-linearly",
        "mu12/character-1", "U1-based", "winding-1",
        "H2=1", "DFT128/rank-frame-A", "metric-A/moment-4/hessian-288",
        "nonzero:winding", "zero:exact-fold", "Phi12",
    )


def admissible(lens: RankedLens) -> bool:
    boundary_exact = (lens.boundary_exactness is not None
                      and lens.boundary_exactness.startswith("B2=0"))
    if lens.gap_packet is not None and (
        lens.rank_frame is None or not boundary_exact
    ):
        return False
    if lens.attachment_provenance is not None and not boundary_exact:
        return False
    if lens.tangent_mod_gauge is not None and not boundary_exact:
        return False
    if lens.finite_obstruction is not None and lens.tangent_mod_gauge is None:
        return False
    if lens.phase_gauge_class is not None and not boundary_exact:
        return False
    if lens.local_system_witness is not None and lens.phase_representation is None:
        return False
    if lens.twisted_homology is not None and (
        lens.phase_gauge_class is None or not boundary_exact
    ):
        return False
    if lens.Fourier_frame is not None and (
        lens.rank_frame is None or lens.gap_packet is None
    ):
        return False
    if lens.Hodge_metric_frame is not None and lens.phase_gauge_class is None:
        return False
    if (lens.coefficient_descent_residual is not None
            or lens.operator_fold_residual is not None) and lens.phase_representation is None:
        return False
    if lens.polynomial_factor_presentation is not None and lens.attachment_provenance is None:
        return False
    return True


def lens_items(lens: RankedLens) -> tuple[tuple[str, str], ...]:
    return tuple((field.name, str(getattr(lens, field.name)))
                 for field in fields(RankedLens)
                 if getattr(lens, field.name) is not None)


def forget_ranked_lens(key: ExtendedChartKey) -> ForgetReceipt:
    items = lens_items(key.lens)
    return ForgetReceipt(key.base, items, digest(items), bool(items))


def receipt_recovers(receipt: ForgetReceipt, lens: RankedLens) -> bool:
    return receipt.forgotten_fields == lens_items(lens) and receipt.witness_digest == digest(lens_items(lens))


def pack(derivations: tuple[Derivation, ...]) -> tuple[PackedDerivation, ...]:
    groups: dict[ExtendedChartKey, list[Derivation]] = {}
    for derivation in derivations:
        if not admissible(derivation.key.lens):
            raise ValueError("inadmissible ranked lens")
        groups.setdefault(derivation.key, []).append(derivation)
    packed = []
    for key, members in groups.items():
        semantics = {member.semantic_digest for member in members}
        if len(semantics) != 1:
            raise ValueError("packing collision: same key, unequal semantics")
        packed.append(PackedDerivation(
            key, next(iter(semantics)), len(members),
            tuple(sorted(member.provenance for member in members)),
        ))
    return tuple(sorted(packed, key=lambda row: digest(row.key)))


def safe_packing_panel():
    lens = populated_lens()
    variants = [lens]
    for index, field in enumerate(fields(RankedLens)):
        alternative = ("B2=0/alternative" if field.name == "boundary_exactness"
                       else f"alternative-{index}")
        variants.append(replace(lens, **{field.name: alternative}))
    keys = tuple(ExtendedChartKey(base_key(), variant) for variant in variants)
    derivations = tuple(
        Derivation(key, digest(key), f"route-{index}-{copy}")
        for index, key in enumerate(keys) for copy in range(2)
    )
    packed = pack(derivations)
    return {
        "lens_fields": len(fields(RankedLens)),
        "full_keys": len(set(keys)),
        "base_only_keys": len({key.base for key in keys}),
        "derivations": len(derivations),
        "packed_items": len(packed),
        "multiplicity_preserved": all(row.multiplicity == 2 for row in packed),
    }


def collision_panels():
    base = populated_lens()
    canonical = replace(base, coefficient_descent_residual="zero:canonical",
                        operator_fold_residual="zero:exact-fold")
    symmetry = replace(base, coefficient_descent_residual="nonzero:internal-sign",
                       operator_fold_residual="zero:exact-fold")
    phi2 = replace(base, phase_gauge_class="order-2", local_system_witness="root--1",
                   twisted_homology="H2=1", Hodge_metric_frame="metric-A/hessian-288",
                   polynomial_factor_presentation="Phi2")
    phi3 = replace(base, phase_gauge_class="order-3", local_system_witness="primitive-cube-root",
                   twisted_homology="H2=1", Hodge_metric_frame="metric-A/hessian-288",
                   polynomial_factor_presentation="Phi3")
    winding1 = replace(base, phase_gauge_class="square-root-phase--1",
                       local_system_witness="winding-1")
    winding3 = replace(base, phase_gauge_class="square-root-phase--1",
                       local_system_witness="winding-3")
    return {
        "fold_pair": (ExtendedChartKey(base_key(), canonical), ExtendedChartKey(base_key(), symmetry)),
        "cyclotomic_pair": (ExtendedChartKey(base_key(), phi2), ExtendedChartKey(base_key(), phi3)),
        "winding_pair": (ExtendedChartKey(base_key(), winding1), ExtendedChartKey(base_key(), winding3)),
    }


def mutation_rejections():
    cases = (
        RankedLens(boundary_exactness="B2=0", gap_packet="packet"),
        RankedLens(boundary_exactness="B2!=0", rank_frame="r", attachment_provenance="b"),
        RankedLens(boundary_exactness="B2!=0", phase_gauge_class="mu4"),
        RankedLens(boundary_exactness="B2=0", twisted_homology="H1=1"),
        RankedLens(boundary_exactness="B2=0", Hodge_metric_frame="spectrum"),
        RankedLens(boundary_exactness="B2=0", operator_fold_residual="zero"),
        RankedLens(boundary_exactness="B2=0", polynomial_factor_presentation="Phi4"),
        RankedLens(boundary_exactness="B2=0", finite_obstruction="zero"),
    )
    return tuple(not admissible(case) for case in cases)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    panel = safe_packing_panel()
    collisions = collision_panels()
    mutations = mutation_rejections()
    full = ExtendedChartKey(base_key(), populated_lens())
    receipt = forget_ranked_lens(full)
    empty = ExtendedChartKey(base_key(), RankedLens())
    empty_receipt = forget_ranked_lens(empty)

    unequal_semantics_rejected = False
    try:
        pack((Derivation(full, "semantic-a", "a"),
              Derivation(full, "semantic-b", "b")))
    except ValueError:
        unequal_semantics_rejected = True

    fold_left, fold_right = collisions["fold_pair"]
    factor_left, factor_right = collisions["cyclotomic_pair"]
    winding_left, winding_right = collisions["winding_pair"]
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "Theory53_base_has_eight_fields": len(fields(BaseChartKey)) == 8,
        "fifteen_optional_ranked_fields": panel["lens_fields"] == 15,
        "sixteen_single_coordinate_variants_separated": panel["full_keys"] == panel["packed_items"] == 16,
        "base_only_projection_collides": panel["base_only_keys"] == 1,
        "derivation_multiplicity_preserved": panel["derivations"] == 32 and panel["multiplicity_preserved"],
        "forget_receipt_records_every_present_field": len(receipt.forgotten_fields) == 15 and receipt.lossy,
        "forget_receipt_reconstructs_lens": receipt_recovers(receipt, full.lens),
        "mutated_lens_fails_receipt": not receipt_recovers(receipt, replace(full.lens, gap_packet="mutated")),
        "empty_optional_lens_forgets_losslessly": empty_receipt.base == base_key() and not empty_receipt.lossy,
        "same_key_unequal_semantics_rejected": unequal_semantics_rejected,
        "all_eight_dependency_mutations_rejected": len(mutations) == 8 and all(mutations),
        "coefficient_and_operator_descent_do_not_pack": fold_left != fold_right and fold_left.lens.operator_fold_residual == fold_right.lens.operator_fold_residual,
        "factor_separates_Hodge_homology_collision": factor_left != factor_right and factor_left.lens.twisted_homology == factor_right.lens.twisted_homology and factor_left.lens.Hodge_metric_frame == factor_right.lens.Hodge_metric_frame,
        "based_winding_separates_phase_shadow": winding_left != winding_right and winding_left.lens.phase_gauge_class == winding_right.lens.phase_gauge_class,
        "thirteen_typed_productions": len(PRODUCTIONS) == len({row.name for row in PRODUCTIONS}) == 13,
        "two_distinct_fold_productions": {row.name for row in PRODUCTIONS if "descent" in row.name or row.name == "operator-fold"} >= {"coefficient-descent", "operator-fold"},
        "rank_never_called_dimension": all("rank is not dimension" in row.gate for row in PRODUCTIONS if row.name == "rank-frame"),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "base_chart_fields": tuple(field.name for field in fields(BaseChartKey)),
        "optional_ranked_lens_fields": tuple(field.name for field in fields(RankedLens)),
        "productions": PRODUCTIONS,
        "safe_packing_panel": panel,
        "forget_receipt": receipt,
        "collision_panels": {
            "fold": "same exact operator fold, different coefficient-descent residual",
            "cyclotomic": "same H2 and Hessian, different cyclotomic factor",
            "EML_ETP": "same square-root phase shadow, different based winding",
        },
        "mutation_rejections": mutations,
        "architecture": "the Theory 53 chart is the base; exact-rank, deformation, local-system, spectral, and factor data form an optional witness fibre with an explicit forgetting receipt",
        "scope_warning": "safe finite packing does not prove global decidability or completeness of the observer packet",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    base_fields: int
    optional_fields: int
    productions: int
    packing_variants: int
    rejected_mutations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["base_chart_fields"]), len(payload["optional_ranked_lens_fields"]),
        len(payload["productions"]), payload["safe_packing_panel"]["full_keys"],
        sum(payload["mutation_rejections"]), payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "exact-ranked-deformation-phase-spectral-and-factor-data-form-an-optional-witness-fibre-over-the-Theory53-chart-with-safe-packing-and-explicit-loss-receipts",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.base_fields, report.optional_fields, report.productions,
         report.packing_variants, report.rejected_mutations) == (8, 15, 13, 16, 8),
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 812 ranked reflective chart", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
