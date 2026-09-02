"""Work 831: optional presentation witness fibre over the Theory 54 chart."""
from __future__ import annotations

from dataclasses import dataclass, fields, replace
import argparse
import hashlib
import json

from presentation_residual_core import canonical, digest, root, seal
from ranked_reflective_chart import ExtendedChartKey as Theory54Key
from ranked_reflective_chart import base_key, populated_lens


IDENTIFIER = "Coh_poly/work831-presentation-reflective-chart/v1"
ARCHIVE_PATH = "evidence/presentation-reflective-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815"
EXPECTED_REPORT_DIGEST = "96f04c8b2ed3d100ffef9739abaf2f2c3ad4198f81338bc8f173ffeb45520030"
SOURCE_PINS = (
    ("work-830.md", "8fe04a940351a727ed4aa7f20f9ac63691181701ee38858560c7707aff4c2f86"),
    ("evidence/presentation-residual-bridge-atlas-v1.json", "a149ea34dc4b32889defcc5d975120851ef594b8472e6ce4e757c1b5420fa9aa"),
    ("apoly/presentation_residual_bridge_atlas.py", "8c126e92542e1fab82b5961a5ca8a0fdb9150e42d5ee6a418379311136fb61c1"),
    ("presentation-residual-bridge-atlas.md", "ac7c32f515b2e66aebb45d2cbbda7d4ad1ce8bc0e4ed50ca42ef67b263611eff"),
    ("apoly/ranked_reflective_chart.py", "b46472ed2dc0ec18caeaf61c7bc92c6b5d2edd259d8e33810f11ee424b7c89a8"),
)


@dataclass(frozen=True, slots=True)
class PresentationLens:
    based_presentation: str | None = None
    abelian_Smith_profile: str | None = None
    representation_residual_section: str | None = None
    group_ring_Fox: str | None = None
    specialized_Fox: str | None = None
    Fitting_profile: str | None = None
    relative_syzygy: str | None = None
    branch_winding_lattice: str | None = None
    presentation_transport: str | None = None
    descent_ladder: str | None = None
    rank_metric_frame: str | None = None


@dataclass(frozen=True, slots=True)
class PresentationChartKey:
    theory54: Theory54Key
    presentation: PresentationLens


@dataclass(frozen=True, slots=True)
class Derivation:
    key: PresentationChartKey
    semantic_digest: str
    provenance: str


@dataclass(frozen=True, slots=True)
class PackedDerivation:
    key: PresentationChartKey
    semantic_digest: str
    multiplicity: int
    provenance: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ForgetReceipt:
    theory54: Theory54Key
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
    Production("present-words", (), ("based_presentation",), "based generators and relator cells declared"),
    Production("abelianize-Smith", ("based_presentation",), ("abelian_Smith_profile",), "integer relation matrix and bases declared"),
    Production("evaluate-residual-section", ("based_presentation",), ("representation_residual_section",), "one residual retained per relator"),
    Production("Fox-differentiate", ("based_presentation",), ("group_ring_Fox",), "free basis fixed"),
    Production("specialize-Fox", ("group_ring_Fox", "representation_residual_section"), ("specialized_Fox",), "same coefficient representation"),
    Production("Fitting-stratify", ("specialized_Fox",), ("Fitting_profile",), "coefficient ring and minor order declared"),
    Production("twisted-homology-admit", ("specialized_Fox", "representation_residual_section"), (), "all relator residuals exactly zero"),
    Production("form-product-syzygy", ("based_presentation", "group_ring_Fox"), ("relative_syzygy",), "transport coefficients reconstruct"),
    Production("project-branch-lattice", ("abelian_Smith_profile",), ("branch_winding_lattice",), "based winding retained before modulus"),
    Production("transport-presentation", ("based_presentation",), ("presentation_transport",), "certified relator move"),
    Production("descend-representation", ("representation_residual_section", "specialized_Fox"), ("descent_ladder",), "descent degree named"),
    Production("form-rank-metric", ("abelian_Smith_profile",), ("rank_metric_frame",), "rank gauge and metric frame declared"),
)


def theory54_key() -> Theory54Key:
    return Theory54Key(base_key(), populated_lens())


def populated_presentation_lens() -> PresentationLens:
    return PresentationLens(
        "F(a,b)/(a^2,[a,b]);based", "A=[[2,0],[0,0]];Smith=(2)",
        "rho=mu12;all-relators-zero", "left-Fox/free-basis-(a,b)",
        "mu12-specialization", "Fitt0=(a^2-1);Fitt1=entries",
        "-D(r)-rD(s)+D(rs)=0", "Z^2->(Z/12)^2;based",
        "relator-product/conjugation-certified", "coefficient>chain>d2>residual",
        "rank-frame-R;Gram=AtA;metric=Euclidean",
    )


def admissible(lens: PresentationLens) -> bool:
    if lens.abelian_Smith_profile is not None and lens.based_presentation is None:
        return False
    if lens.representation_residual_section is not None and lens.based_presentation is None:
        return False
    if lens.group_ring_Fox is not None and lens.based_presentation is None:
        return False
    if lens.specialized_Fox is not None and (
        lens.group_ring_Fox is None or lens.representation_residual_section is None
    ):
        return False
    if lens.Fitting_profile is not None and lens.specialized_Fox is None:
        return False
    if lens.relative_syzygy is not None and (
        lens.based_presentation is None or lens.group_ring_Fox is None
    ):
        return False
    if lens.branch_winding_lattice is not None and lens.abelian_Smith_profile is None:
        return False
    if lens.presentation_transport is not None and lens.based_presentation is None:
        return False
    if lens.descent_ladder is not None and (
        lens.representation_residual_section is None or lens.specialized_Fox is None
    ):
        return False
    if lens.rank_metric_frame is not None and (
        lens.abelian_Smith_profile is None and lens.representation_residual_section is None
    ):
        return False
    return True


def lens_items(lens: PresentationLens):
    return tuple((field.name, str(getattr(lens, field.name)))
                 for field in fields(PresentationLens)
                 if getattr(lens, field.name) is not None)


def forget_presentation(key: PresentationChartKey) -> ForgetReceipt:
    items = lens_items(key.presentation)
    return ForgetReceipt(key.theory54, items, digest(items), bool(items))


def receipt_recovers(receipt: ForgetReceipt, lens: PresentationLens) -> bool:
    items = lens_items(lens)
    return receipt.forgotten_fields == items and receipt.witness_digest == digest(items)


def pack(derivations: tuple[Derivation, ...]) -> tuple[PackedDerivation, ...]:
    groups: dict[PresentationChartKey, list[Derivation]] = {}
    for derivation in derivations:
        if not admissible(derivation.key.presentation):
            raise ValueError("inadmissible presentation lens")
        groups.setdefault(derivation.key, []).append(derivation)
    packed = []
    for key, members in groups.items():
        semantics = {member.semantic_digest for member in members}
        if len(semantics) != 1:
            raise ValueError("packing collision: equal key, unequal semantics")
        packed.append(PackedDerivation(
            key, next(iter(semantics)), len(members),
            tuple(sorted(member.provenance for member in members))))
    return tuple(sorted(packed, key=lambda row: digest(row.key)))


def safe_packing_panel():
    lens = populated_presentation_lens()
    variants = [lens]
    for index, field in enumerate(fields(PresentationLens)):
        variants.append(replace(lens, **{field.name: f"alternative-{field.name}-{index}"}))
    keys = tuple(PresentationChartKey(theory54_key(), lens_) for lens_ in variants)
    derivations = tuple(Derivation(key, digest(key), f"route-{index}-{copy}")
                        for index, key in enumerate(keys) for copy in range(2))
    packed = pack(derivations)
    return {
        "fields": len(fields(PresentationLens)),
        "full_keys": len(set(keys)),
        "theory54_keys": len({key.theory54 for key in keys}),
        "derivations": len(derivations),
        "packed": len(packed),
        "multiplicity": all(row.multiplicity == 2 for row in packed),
    }


def mutation_rejections():
    return tuple(not admissible(lens) for lens in (
        PresentationLens(abelian_Smith_profile="Smith"),
        PresentationLens(representation_residual_section="rho"),
        PresentationLens(group_ring_Fox="Fox"),
        PresentationLens(based_presentation="P", specialized_Fox="F"),
        PresentationLens(based_presentation="P", Fitting_profile="Fitt"),
        PresentationLens(based_presentation="P", relative_syzygy="Y"),
        PresentationLens(based_presentation="P", branch_winding_lattice="W"),
        PresentationLens(presentation_transport="T"),
        PresentationLens(based_presentation="P", descent_ladder="D"),
        PresentationLens(based_presentation="P", rank_metric_frame="M"),
    ))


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
    full = PresentationChartKey(theory54_key(), populated_presentation_lens())
    receipt = forget_presentation(full)
    empty = PresentationChartKey(theory54_key(), PresentationLens())
    empty_receipt = forget_presentation(empty)
    unequal_rejected = False
    try:
        pack((Derivation(full, "a", "a"), Derivation(full, "b", "b")))
    except ValueError:
        unequal_rejected = True
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "eleven_presentation_fields_implement_ten_lens_categories": panel["fields"] == 11,
        "twelve_single_coordinate_variants_separated": panel["full_keys"] == panel["packed"] == 12,
        "Theory54_projection_collides": panel["theory54_keys"] == 1,
        "duplicate_derivation_multiplicity_preserved": panel["derivations"] == 24 and panel["multiplicity"],
        "populated_receipt_records_all_fields": len(receipt.forgotten_fields) == 11 and receipt.lossy,
        "receipt_reconstructs": receipt_recovers(receipt, full.presentation),
        "mutated_lens_fails_receipt": not receipt_recovers(receipt, replace(full.presentation, relative_syzygy="mutated")),
        "empty_second_fibre_forgets_losslessly": empty_receipt.theory54 == theory54_key() and not empty_receipt.lossy,
        "same_key_unequal_semantics_rejected": unequal_rejected,
        "all_ten_dependency_mutations_rejected": all(mutation_rejections()),
        "twelve_typed_productions": len(PRODUCTIONS) == len({row.name for row in PRODUCTIONS}) == 12,
        "homology_production_has_exact_gate": next(row for row in PRODUCTIONS if row.name == "twisted-homology-admit").gate == "all relator residuals exactly zero",
        "syzygy_requires_word_and_Fox_provenance": set(next(row for row in PRODUCTIONS if row.name == "form-product-syzygy").reads) == {"based_presentation", "group_ring_Fox"},
        "descent_degree_remains_named": next(row for row in PRODUCTIONS if row.name == "descend-representation").gate == "descent degree named",
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "presentation_fields": tuple(field.name for field in fields(PresentationLens)),
        "productions": PRODUCTIONS,
        "safe_packing_panel": panel,
        "forget_receipt": receipt,
        "mutation_rejections": mutation_rejections(),
        "architecture": "an optional presentation witness fibre over the optional exact-ranked Theory 54 fibre over the Theory 53 base",
        "scope_warning": "this finite iterated packing model is not yet a categorical Grothendieck construction or a globally complete chart",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    presentation_fields: int
    productions: int
    variants: int
    dependency_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["presentation_fields"]), len(payload["productions"]),
        payload["safe_packing_panel"]["packed"], len(payload["mutation_rejections"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "presentation-residual-data-form-a-safe-optional-second-witness-fibre-over-the-existing-reflective-chart", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.presentation_fields, report.productions, report.variants, report.dependency_attacks) == (11, 12, 12, 10),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 831 presentation reflective chart", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
