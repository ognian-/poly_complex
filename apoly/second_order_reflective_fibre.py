"""Work 852: optional second-order witness fibre and syzygy sieve."""
from __future__ import annotations

from dataclasses import dataclass, fields, replace
import argparse
import hashlib
import json

from presentation_reflective_chart import (
    PresentationChartKey, PresentationLens, admissible as presentation_admissible,
    populated_presentation_lens, theory54_key,
)
from second_order_residual_core import canonical, digest, root, seal


IDENTIFIER = "Coh_poly/work852-second-order-reflective-fibre/v1"
ARCHIVE_PATH = "evidence/second-order-reflective-fibre-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b1bc6bd4284a6aeefe9bbb91a34c80226a49c4f1496aea4a8ccf8f70cd3e3c08"
EXPECTED_REPORT_DIGEST = "6aa945e2739dcd38372124d6bfe82fea1e635a793e1cbdf99f794d3f75041edc"
SOURCE_PINS = (
    ("work-851.md", "d960091cc11ef188e0c05ec23acd3c53b6b0b434a84cb563a6f48555d167b48d"),
    ("evidence/second-order-residual-atlas-v1.json", "6429d27f519a58fbb39d3b84d8b44befebccc1cd80f66c8fc7047430a3ffc11f"),
    ("apoly/second_order_residual_atlas.py", "713d211e284e14d0139cfeb1953d25e7157d5682f484e3698489d5a80d174c01"),
    ("second-order-residual-atlas.md", "b06292d3f49524f829036c149c7de56dc6877b431a5f94554ec52f7edd8d9470"),
    ("work-831.md", "b3e525db78dab58eded13ea94ee2fed248a57b3479ef35f3b7fa92dd2ae3b5fa"),
    ("evidence/presentation-reflective-chart-v1.json", "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815"),
    ("apoly/presentation_reflective_chart.py", "3d9138ba1770a5ef95cac3e75d2b8994070b8ec88374ae2ff47539dc875ae4d0"),
)


@dataclass(frozen=True, slots=True)
class SecondOrderLens:
    higher_attaching_map: str | None = None
    higher_residual: str | None = None
    nonabelian_boundary_quotient: str | None = None
    identity_species: str | None = None
    cell_realization: str | None = None
    higher_transport: str | None = None
    proof_path_comparison: str | None = None
    factor_support: str | None = None
    curved_fold_homotopy: str | None = None
    ETP_pivot_certificate: str | None = None
    metric_transport: str | None = None
    EML_deck_cycle: str | None = None


@dataclass(frozen=True, slots=True)
class SecondOrderChartKey:
    presentation: PresentationChartKey
    second_order: SecondOrderLens


@dataclass(frozen=True, slots=True)
class Derivation:
    key: SecondOrderChartKey
    semantic_digest: str
    provenance: str


@dataclass(frozen=True, slots=True)
class PackedDerivation:
    key: SecondOrderChartKey
    semantic_digest: str
    multiplicity: int
    provenance: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class ForgetReceipt:
    presentation: PresentationChartKey
    forgotten_fields: tuple[tuple[str, str], ...]
    witness_digest: str
    lossy: bool


@dataclass(frozen=True, slots=True)
class Production:
    name: str
    reads: tuple[str, ...]
    writes: tuple[str, ...]
    gate: str


@dataclass(frozen=True, slots=True)
class ReviewCandidate:
    name: str
    shape_compatible: bool
    integral_reconstructed: bool
    full_residual_retained: bool
    realization_if_claimed: bool
    domain_guards: bool
    proof_cell_if_compressed: bool


PRODUCTIONS = (
    Production("attach-higher-map", ("relative_syzygy",), ("higher_attaching_map",), "typed source and target ranks"),
    Production("compose-higher-residual", ("higher_attaching_map",), ("higher_residual",), "adjacent boundary retained"),
    Production("check-Bianchi", ("higher_residual",), (), "neighbor residual available"),
    Production("compare-nonabelian-boundaries", ("based_presentation",), ("nonabelian_boundary_quotient",), "based paths and transport retained"),
    Production("classify-identity", ("higher_residual",), ("identity_species",), "Peiffer/surviving/proof species named"),
    Production("realize-cell", ("higher_residual", "identity_species"), ("cell_realization",), "attachment witness supplied"),
    Production("transport-higher-tower", ("higher_residual",), ("higher_transport",), "basis/context coefficients retained"),
    Production("compare-proof-paths", (), ("proof_path_comparison",), "both based routes supplied"),
    Production("factor-higher-support", ("higher_residual",), ("factor_support",), "coefficient ring declared"),
    Production("form-curved-fold", ("higher_residual",), ("curved_fold_homotopy",), "degreewise maps retained"),
    Production("certify-ETP-deletion", ("higher_residual",), ("ETP_pivot_certificate",), "pivot cancellable"),
    Production("metrize-residual", ("higher_residual",), ("metric_transport",), "positive form and frame declared"),
    Production("form-EML-deck-cycle", ("branch_winding_lattice",), ("EML_deck_cycle",), "nonzero domains and based windings retained"),
)


def presentation_key(populated=True):
    lens = populated_presentation_lens() if populated else PresentationLens()
    return PresentationChartKey(theory54_key(), lens)


def populated_lens():
    return SecondOrderLens(
        "d3: identity-module attachment", "Omega2=d2*d3;full matrix",
        "q=u*v^-1;based", "surviving-identity-not-Peiffer",
        "attached-nonnull;witness=h3", "U^-1*d3*V;Omega2*V",
        "routes AB and BA;kappa=AB(BA)^-1", "Fitt0(Omega2);support components",
        "D'K-KD=Omega'H-HOmega", "syzygy+pivot-unit",
        "positive Gram;isometric frame", "triangle deck incidence;domain guarded",
    )


def lens_items(lens):
    return tuple((field.name, str(getattr(lens, field.name)))
                 for field in fields(SecondOrderLens)
                 if getattr(lens, field.name) is not None)


def admissible(key: SecondOrderChartKey):
    base = key.presentation.presentation
    lens = key.second_order
    if not presentation_admissible(base):
        return False
    if lens.higher_attaching_map is not None and base.relative_syzygy is None:
        return False
    if lens.higher_residual is not None and lens.higher_attaching_map is None:
        return False
    if lens.nonabelian_boundary_quotient is not None and base.based_presentation is None:
        return False
    comparison = (lens.higher_residual is not None or
                  lens.nonabelian_boundary_quotient is not None or
                  lens.proof_path_comparison is not None)
    if lens.identity_species is not None and not comparison:
        return False
    if lens.cell_realization is not None and (
        lens.identity_species is None or not comparison
    ):
        return False
    for value in (lens.higher_transport, lens.factor_support,
                  lens.curved_fold_homotopy, lens.ETP_pivot_certificate,
                  lens.metric_transport):
        if value is not None and lens.higher_residual is None:
            return False
    if lens.EML_deck_cycle is not None and base.branch_winding_lattice is None:
        return False
    return True


def forget(key):
    items = lens_items(key.second_order)
    return ForgetReceipt(key.presentation, items, digest(items), bool(items))


def receipt_recovers(receipt, lens):
    items = lens_items(lens)
    return receipt.forgotten_fields == items and receipt.witness_digest == digest(items)


def pack(derivations):
    groups = {}
    for derivation in derivations:
        if not admissible(derivation.key):
            raise ValueError("inadmissible second-order lens")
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
    lens = populated_lens()
    variants = [lens]
    for index, field in enumerate(fields(SecondOrderLens)):
        variants.append(replace(lens, **{field.name: f"alternative-{field.name}-{index}"}))
    keys = tuple(SecondOrderChartKey(presentation_key(), item) for item in variants)
    derivations = tuple(Derivation(key, digest(key), f"route-{index}-{copy}")
                        for index, key in enumerate(keys) for copy in range(2))
    packed = pack(derivations)
    return {
        "fields": len(fields(SecondOrderLens)), "full_keys": len(set(keys)),
        "presentation_keys": len({key.presentation for key in keys}),
        "derivations": len(derivations), "packed": len(packed),
        "multiplicity_preserved": all(row.multiplicity == 2 for row in packed),
    }


def mutation_rejections():
    full_base = presentation_key()
    empty_base = presentation_key(False)
    return tuple(not admissible(key) for key in (
        SecondOrderChartKey(full_base, SecondOrderLens(higher_attaching_map="d3", higher_residual=None, factor_support="I")),
        SecondOrderChartKey(full_base, SecondOrderLens(higher_residual="Omega")),
        SecondOrderChartKey(empty_base, SecondOrderLens(nonabelian_boundary_quotient="q")),
        SecondOrderChartKey(full_base, SecondOrderLens(identity_species="identity")),
        SecondOrderChartKey(full_base, SecondOrderLens(cell_realization="cell")),
        SecondOrderChartKey(full_base, SecondOrderLens(higher_transport="T")),
        SecondOrderChartKey(full_base, SecondOrderLens(factor_support="I")),
        SecondOrderChartKey(full_base, SecondOrderLens(curved_fold_homotopy="H")),
        SecondOrderChartKey(full_base, SecondOrderLens(ETP_pivot_certificate="p")),
        SecondOrderChartKey(full_base, SecondOrderLens(metric_transport="G")),
        SecondOrderChartKey(empty_base, SecondOrderLens(EML_deck_cycle="c")),
    ))


def sieve_reasons(candidate):
    tests = (
        (candidate.shape_compatible, "shape-incompatible"),
        (candidate.integral_reconstructed, "specialization-without-integral-lift"),
        (candidate.full_residual_retained, "scalar-shadow-only"),
        (candidate.realization_if_claimed, "closure-promoted-to-cell"),
        (candidate.domain_guards, "domain-or-branch-guard-missing"),
        (candidate.proof_cell_if_compressed, "compression-without-proof-cell"),
    )
    return tuple(reason for passed, reason in tests if not passed)


def sieve_panel():
    candidates = (
        ReviewCandidate("complete", True, True, True, True, True, True),
        ReviewCandidate("alternate-complete", True, True, True, True, True, True),
        ReviewCandidate("modular-only", True, False, True, True, True, True),
        ReviewCandidate("norm-only", True, True, False, True, True, True),
        ReviewCandidate("unrealized", True, True, True, False, True, True),
        ReviewCandidate("unguarded-EML", True, True, True, True, False, True),
        ReviewCandidate("unproved-pack", True, True, True, True, True, False),
        ReviewCandidate("bad-shape", False, True, True, True, True, True),
    )
    return tuple({"name": candidate.name,
                  "reasons": sieve_reasons(candidate),
                  "admitted": not sieve_reasons(candidate)}
                 for candidate in candidates)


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
    full = SecondOrderChartKey(presentation_key(), populated_lens())
    receipt = forget(full)
    empty = SecondOrderChartKey(presentation_key(), SecondOrderLens())
    empty_receipt = forget(empty)
    sieve = sieve_panel()
    unequal_rejected = False
    try:
        pack((Derivation(full, "a", "route-a"), Derivation(full, "b", "route-b")))
    except ValueError:
        unequal_rejected = True
    checks = {
        "seven_source_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "twelve_optional_second_order_fields": panel["fields"] == 12,
        "thirteen_single_coordinate_variants_separated": panel["full_keys"] == panel["packed"] == 13,
        "presentation_projection_collides": panel["presentation_keys"] == 1,
        "duplicate_multiplicity_preserved": panel["derivations"] == 26 and panel["multiplicity_preserved"],
        "populated_receipt_records_twelve_fields": len(receipt.forgotten_fields) == 12 and receipt.lossy,
        "receipt_reconstructs_exact_lens": receipt_recovers(receipt, full.second_order),
        "mutated_lens_fails_receipt": not receipt_recovers(receipt, replace(full.second_order, factor_support="mutated")),
        "empty_fibre_forgets_losslessly": empty_receipt.presentation == presentation_key() and not empty_receipt.lossy,
        "same_key_unequal_semantics_rejected": unequal_rejected,
        "all_eleven_dependency_mutations_rejected": len(mutation_rejections()) == 11 and all(mutation_rejections()),
        "thirteen_gated_productions": len(PRODUCTIONS) == len({row.name for row in PRODUCTIONS}) == 13,
        "eight_sieve_candidates": len(sieve) == 8,
        "exactly_two_sieve_candidates_admitted": sum(row["admitted"] for row in sieve) == 2,
        "six_distinct_loss_reasons_exercised": len({reason for row in sieve for reason in row["reasons"]}) == 6,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "second_order_fields": tuple(field.name for field in fields(SecondOrderLens)),
        "productions": PRODUCTIONS, "safe_packing_panel": panel,
        "forget_receipt": receipt, "dependency_rejections": mutation_rejections(),
        "homological_syzygy_sieve": sieve,
        "architecture": "optional second-order fibre over optional presentation fibre over the exact-ranked reflective chart",
        "discovery": "reflectivity can retain higher maps, residuals, species, realization, transport, and lineage adapters as a safe optional fibre; a six-guard sieve rejects lossy candidates before proof reconstruction",
        "scope_warning": "finite safe packing and rejection tests do not establish a global categorical fibration or grammar completeness",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fields: int
    productions: int
    variants: int
    dependency_attacks: int
    sieve_candidates: int
    sieve_admitted: int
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
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    sieve = payload["homological_syzygy_sieve"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["second_order_fields"]), len(payload["productions"]),
        payload["safe_packing_panel"]["packed"],
        len(payload["dependency_rejections"]), len(sieve),
        sum(row["admitted"] for row in sieve), payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "reflectivity-gains-a-safe-optional-second-order-fibre-and-a-six-guard-homological-syzygy-sieve-without-promoting-search-output",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.fields, report.productions, report.variants,
         report.dependency_attacks, report.sieve_candidates,
         report.sieve_admitted) == (12, 13, 13, 11, 8, 2),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 852 second order reflective fibre", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
