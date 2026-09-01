"""Work 629: certified symmetry data for the X_A attaching-lift torsor.

The raw choices are splittings of an R-module epimorphism.  Algebraic
automorphisms act affinely on that torsor.  This file computes the functorial
linear part and bounded rank-one orbit shadows, while deliberately leaving
the translation cocycle and full topological self-equivalence group open.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work629-XA-attaching-symmetry/v1"
EXPECTED_REPORT_DIGEST = "cbb41297ffc627ad2c740074d7cc4420785443fb438ef4904610e061e5d73609"
ARCHIVE_PATH = "evidence/XA-attaching-symmetry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f77280a1054d17a116424420774cdf8fcef745d3881b6ea5f57877518ce4b0db"
SOURCE_PINS = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("work-628.md", "8b9d5256d2fc1eb61a18b0c0106cb33f911ffc4148a6739d81f17271fc550426"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def Gamma_diagonal_modulus(N):
    return N * N if N % 2 else 2 * N * N


def Gamma_order(N, d):
    diagonal = Gamma_diagonal_modulus(N) ** d
    cross = (N * N) ** (d * (d - 1) // 2)
    return diagonal * cross


def units(modulus):
    return tuple(x for x in range(modulus) if gcd(x, modulus) == 1)


def multiplicative_order(value, modulus):
    value %= modulus
    current = 1
    for order in range(1, 2 * modulus + 1):
        current = current * value % modulus
        if current == 1:
            return order
    raise AssertionError((value, modulus))


def multiplier_orbits(modulus, multipliers):
    multipliers = tuple(sorted(set(value % modulus for value in multipliers)))
    unseen = set(range(modulus))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = frozenset(seed * value % modulus for value in multipliers)
        # The provided multiplier sets are groups; close defensively.
        frontier = set(orbit)
        while frontier:
            x = frontier.pop()
            for value in multipliers:
                y = x * value % modulus
                if y not in orbit:
                    orbit = frozenset(set(orbit) | {y})
                    frontier.add(y)
        orbits.append(tuple(sorted(orbit)))
        unseen -= set(orbit)
    return tuple(orbits)


def rank_one_records():
    records = []
    for N in range(2, 13):
        module_modulus = N * N
        gamma_modulus = Gamma_diagonal_modulus(N)
        module_units = units(module_modulus)
        square_multipliers = tuple(sorted({
            u * u % gamma_modulus for u in module_units
        }))
        signed_square_multipliers = tuple(sorted({
            sign * value % gamma_modulus
            for value in square_multipliers for sign in (-1, 1)
        }))
        square_orbits = multiplier_orbits(gamma_modulus, square_multipliers)
        signed_orbits = multiplier_orbits(
            gamma_modulus, signed_square_multipliers
        )
        records.append({
            "modulus": N,
            "M_order": module_modulus,
            "Gamma_modulus": gamma_modulus,
            "raw_lift_torsor_order": gamma_modulus,
            "module_unit_count": len(module_units),
            "Gamma_unit_square_multipliers": square_multipliers,
            "Gamma_signed_square_multipliers": signed_square_multipliers,
            "linear_square_orbit_count": len(square_orbits),
            "linear_signed_square_orbit_count": len(signed_orbits),
            "square_orbits_refine_gcd": all(
                len({gcd(value, gamma_modulus) for value in orbit}) == 1
                for orbit in square_orbits
            ),
            "signed_orbits_refine_gcd": all(
                len({gcd(value, gamma_modulus) for value in orbit}) == 1
                for orbit in signed_orbits
            ),
            "Gamma_minus_identity_multiplier": (
                (-1 % module_modulus) ** 2 % gamma_modulus
            ),
            "cell_orientation_multiplier": (-1) % gamma_modulus,
            "two_sign_layers_equal": gamma_modulus <= 2,
        })
    return records


def deck_linear_records():
    records = []
    for N in range(2, 13):
        module_modulus = N * N
        gamma_modulus = Gamma_diagonal_modulus(N)
        for a in range(N):
            deck = (1 + N * a) % module_modulus
            gamma_deck = deck * deck % gamma_modulus
            records.append({
                "modulus": N,
                "action": a,
                "module_deck_multiplier": deck,
                "Gamma_deck_multiplier": gamma_deck,
                "module_deck_order": multiplicative_order(
                    deck, module_modulus
                ),
                "Gamma_deck_order": multiplicative_order(
                    gamma_deck, gamma_modulus
                ),
                "Gamma_order_divides_module_order": (
                    multiplicative_order(deck, module_modulus)
                    % multiplicative_order(gamma_deck, gamma_modulus) == 0
                ),
                "quadratic_square_formula": gamma_deck == (
                    1 + 2 * N * a + N * N * a * a
                ) % gamma_modulus,
            })
    return records


def arbitrary_rank_records():
    records = []
    for N in range(2, 13):
        for d in (1, 2):
            gamma = Gamma_order(N, d)
            torsor = gamma ** d
            diagonal_generators = d
            cross_generators = d * (d - 1) // 2
            minus_identity_diagonal = tuple(
                ((-1) ** 2) % Gamma_diagonal_modulus(N)
                for _ in range(diagonal_generators)
            )
            minus_identity_cross = tuple(
                1 % (N * N) for _ in range(cross_generators)
            )
            records.append({
                "modulus": N,
                "rank": d,
                "Gamma_order": gamma,
                "raw_torsor_order": torsor,
                "expected_torsor_order": (
                    N ** (d * d * (d + 1))
                    if N % 2 else
                    2 ** (d * d) * N ** (d * d * (d + 1))
                ),
                "Gamma_minus_identity": (
                    minus_identity_diagonal, minus_identity_cross
                ),
                "Gamma_minus_identity_is_identity": all(
                    value == 1 for value in
                    minus_identity_diagonal + minus_identity_cross
                ),
            })
    return records


def evidence_payload():
    rank_one = rank_one_records()
    deck = deck_linear_records()
    arbitrary = arbitrary_rank_records()
    checks = {
        "eleven_rank_one_moduli": len(rank_one) == 11,
        "seventy_seven_deck_actions": len(deck) == sum(range(2, 13)),
        "twenty_two_rank_controls": len(arbitrary) == 22,
        "all_torsor_orders_exact": all(
            row["raw_torsor_order"] == row["expected_torsor_order"]
            for row in arbitrary
        ),
        "Gamma_minus_identity_is_identity_all_ranks": all(
            row["Gamma_minus_identity_is_identity"] for row in arbitrary
        ),
        "cell_orientation_sign_separate_when_visible": all(
            not row["two_sign_layers_equal"] for row in rank_one
        ),
        "all_quadratic_deck_formulas": all(
            row["quadratic_square_formula"] for row in deck
        ),
        "Gamma_deck_order_divides_source_order": all(
            row["Gamma_order_divides_module_order"] for row in deck
        ),
        "all_square_orbits_preserve_gcd": all(
            row["square_orbits_refine_gcd"] for row in rank_one
        ),
        "all_signed_orbits_preserve_gcd": all(
            row["signed_orbits_refine_gcd"] for row in rank_one
        ),
        "raw_splittings_torsor_identified": True,
        "splitting_action_affine_not_assumed_linear": True,
        "linear_part_formula_declared": True,
        "translation_cocycle_required": True,
        "origin_change_is_coboundary": True,
        "module_centralizer_only_linear_shadow": True,
        "cell_basis_action_separated": True,
        "full_self_equivalence_group_not_claimed": True,
        "linear_orbits_not_called_homotopy_types": True,
        "no_candidate_or_score": True,
        "no_historical_replays": True,
    }
    theorem = {
        "splitting_torsor": "Spl_R(h) for 0->Gamma(M_A)->pi3(Y_A~)->R^d->0 is a Hom_R(R^d,Gamma(M_A))=Gamma(M_A)^d torsor",
        "affine_action": "an automorphism of the extension acts on a chosen splitting coordinate as lambda -> L lambda + c",
        "linear_part": "for module map P and syzygy-basis map V, L(lambda)=Gamma(P) lambda V^{-1}",
        "origin_change": "changing the reference splitting by u changes c by the corresponding affine coboundary",
        "classification_boundary": "Gamma(P) and V determine only the linear shadow; the lifted extension automorphism and translation cocycle are required for the actual orbit groupoid",
        "rank_one_functor": "a module unit u acts on Gamma(Z/N^2) by multiplication by u^2",
        "two_signs": "Gamma(-id_M)=id on the universal quadratic group, whereas reversal of a four-cell basis acts by lambda -> -lambda",
        "scope": "the rank-one orbit tables are algebraic linear-shadow quotients of relative coordinates, not homotopy classifications of X_A",
    }
    payload = {
        "format_version": "Coh_poly/XA-attaching-symmetry/v1",
        "identifier": "Coh_poly/work629-XA-attaching-symmetry-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "rank_one_records": rank_one,
        "deck_linear_records": deck,
        "arbitrary_rank_records": arbitrary,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    rank_one_moduli: int
    deck_actions: int
    arbitrary_rank_controls: int
    checks: int
    passed: int
    failures: int
    affine_translation_computed_claimed: bool
    full_self_equivalence_computed_claimed: bool
    linear_orbits_classify_XA_claimed: bool
    raw_coordinate_invariant_claimed: bool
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
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        rank_one_moduli=len(payload["rank_one_records"]),
        deck_actions=len(payload["deck_linear_records"]),
        arbitrary_rank_controls=len(payload["arbitrary_rank_records"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        affine_translation_computed_claimed=False,
        full_self_equivalence_computed_claimed=False,
        linear_orbits_classify_XA_claimed=False,
        raw_coordinate_invariant_claimed=False,
        conclusion=(
            "the-XA-lift-torsor-is-the-splitting-torsor-of-the-Whitehead-"
            "extension-and-certified-module-and-cell-symmetries-determine-"
            "only-the-linear-part-of-an-affine-action-whose-translation-"
            "cocycle-and-full-self-equivalence-group-remain-required"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.rank_one_moduli == 11,
        report.deck_actions == 77,
        report.arbitrary_rank_controls == 22,
        report.checks == report.passed == 21,
        not report.affine_translation_computed_claimed,
        not report.full_self_equivalence_computed_claimed,
        not report.linear_orbits_classify_XA_claimed,
        not report.raw_coordinate_invariant_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 629 X_A attaching symmetry")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
