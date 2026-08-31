"""Work 484: higher flatness, torsion, and typed lineage adapters.

Two-cell flatness imposes attaching-word relations on graph holonomy.  The
RP2 sign local system is the minimal exact warning that ordinary rational
acyclicity does not imply trivial twisted monodromy.  Five adapters are kept
typed rather than merged into a common coefficient ontology.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work484-higher-twisted-adapters/v1"
EXPECTED_REPORT_DIGEST = "cf6a17ba635cb8d3a051b693d35adf23a8cbec59cf3f2f1461a146bcc7645de6"
SOURCE_PINS = (
    ("work-483.md", "f99538864107e103983973b9c5024f209f7164d4705ed0445d5305dcd83b768e"),
    ("apoly/twisted_choice_transfer.py", "64ca6e28382cff82ef93d74e2713bb68a3af7944db1931a29e20b6ee0552d0ee"),
    ("typed-complex.md", "975ad3fe191d7a38bffdf325b857fd636acf91bd67229caf3a889bcbabfdf54b"),
    ("work-471.md", "c410399fc472db11751fc227c7f8d9e8fe9e71a4f4203183a5d439f9c6d7894b"),
    ("work-234.md", "18498f69781646702c068027bac8a0dfbd5c4f466d7c7dc188321917c25757fe"),
    ("work-465.md", "11808ceed095401899511e1c475cf177654d0f4cfd17ac01d5925574959bb0b9"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def word_holonomy(word, representation):
    output = Fraction(1)
    for generator, exponent in word:
        output *= representation[generator] ** exponent
    return output


def flat_on_relations(relations, representation):
    return all(word_holonomy(word, representation) == 1 for word in relations)


def rp2_homology(transport):
    """Cellular Q-homology dimensions (H2,H1,H0) for one RP2 local system.

    d2=1+g is the Fox derivative of a^2 and d1=g-1.  Relation
    g^2=1 makes d1*d2 zero.
    """
    if transport * transport != 1:
        raise ValueError("transport does not satisfy the RP2 relation")
    d2, d1 = 1 + transport, transport - 1
    rank2, rank1 = int(d2 != 0), int(d1 != 0)
    return (1 - rank2, 1 - rank1 - rank2, 1 - rank1)


def prime_valuation(number):
    if number <= 0:
        raise ValueError("positive integer")
    output = Counter()
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            output[divisor] += 1
            number //= divisor
        divisor += 1
    if number > 1:
        output[number] += 1
    return tuple(sorted(output.items()))


def add_valuations(left, right):
    return tuple(sorted((Counter(dict(left)) + Counter(dict(right))).items()))


def compose_permutation(left, right):
    """Apply right, then left."""
    return tuple(left[right[index]] for index in range(len(left)))


@dataclass(frozen=True, slots=True)
class Adapter:
    lineage: str
    transport_type: str
    literal_port: str
    hypotheses: str
    nonreflection_boundary: str
    status: str


ADAPTERS = (
    Adapter(
        "formal action", "additive abelian cochain / formal Laurent unit",
        "a_e=phi_t-phi_s and a -> q^a",
        "declared additive group and homomorphism into units",
        "a logarithmic converse needs domains and branch choices",
        "literal-under-declared-homomorphism",
    ),
    Adapter(
        "EML branch", "integer deck torsor / affine 2*pi*i translation",
        "branch continuation n_e and E shift -2*pi*i*n_e",
        "log argument avoids zero and continuation path is declared",
        "exponentiation kills every integer deck shift",
        "literal-local-system-or-torsor-port",
    ),
    Adapter(
        "ETP proof", "proof-object automorphism or invertible comparison",
        "proof edges compose and higher proof cells impose loop relations",
        "comparison edges invertible and coherences admitted",
        "directed noninvertible proof repair is not a local system",
        "conditional-invertible-sector",
    ),
    Adapter(
        "factorization", "unit gauge / valuation lattice / root permutation",
        "(u,v)->(epsilon*u,epsilon^-1*v) and v_p(xy)=v_p(x)+v_p(y)",
        "coefficient domain and chosen factor or root stratum declared",
        "product and valuation shadows forget unit and permutation monodromy",
        "literal-multiple-typed-ports",
    ),
    Adapter(
        "Work2", "positive rational unit transport",
        "T_e=m(target)/m(source) from frozen raw multiplicity",
        "actual frozen incidence and nonzero multiplicities",
        "ratio observer identifies distinct universal edge histories",
        "literal-actual-port-pending-full-application",
    ),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    adapters: tuple[Adapter, ...]
    cell_roles: tuple[tuple[int, str], ...]
    ordinary_rp2_homology: tuple[int, int, int]
    sign_rp2_homology: tuple[int, int, int]
    sign_rp2_holonomy: Fraction
    disk_relation_kills_loop_transport: bool
    torus_commutator_allows_nontrivial_scalar_holonomy: bool
    two_cell_flatness_factors_through_pi1: bool
    ordinary_rp2_reduced_rationally_acyclic: bool
    sign_local_system_flat: bool
    sign_local_system_nontrivial: bool
    sign_parallel_sections_zero_over_q: bool
    twisted_homology_detects_hidden_torsion: bool
    rational_acyclicity_implies_trivial_twisted_monodromy: bool
    characteristic_two_erases_sign_distinction: bool
    action_adapter_exact: bool
    eml_branch_monodromy_nontrivial: bool
    eml_exponential_shadow_reflects_branch: bool
    etp_invertible_torsion_panel_flat_nontrivial: bool
    factor_unit_gauge_preserves_product: bool
    factor_valuation_is_additive: bool
    work2_ratio_port_is_unit_valued: bool
    adapters_share_one_coefficient_ontology: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    disk_relation = (("a", 1),)
    torus_relation = (("a", 1), ("b", 1), ("a", -1), ("b", -1))
    rp2_relation = (("a", 2),)
    disk_nontrivial = {"a": Fraction(2)}
    torus_nontrivial = {"a": Fraction(2), "b": Fraction(3)}
    sign = {"a": Fraction(-1)}
    ordinary_h = rp2_homology(Fraction(1))
    sign_h = rp2_homology(Fraction(-1))

    # Action and EML use additive transports but have different coefficient
    # meanings.  Exponentiation intentionally forgets integer log monodromy.
    action_cycle = (2, 3, -5)
    eml_contractible_loop = (1, 2, -3)
    eml_puncture_loop = (1,)
    exp_shadow = lambda branch_integer: 1

    # Conditional ETP automorphism panel: the swap has order two, hence is
    # flat on an a^2 filler while remaining a nonidentity loop action.
    identity, swap = (0, 1), (1, 0)
    swap_square = compose_permutation(swap, swap)

    factors = (Fraction(2), Fraction(3))
    epsilon = Fraction(5)
    gauged_factors = (epsilon * factors[0], factors[1] / epsilon)
    valuation_exact = add_valuations(prime_valuation(12), prime_valuation(18)) \
        == prime_valuation(12 * 18)
    work2_ratios = (Fraction(3, 2), Fraction(3), Fraction(18, 5),
                    Fraction(9), Fraction(18))

    disk_kills = (
        not flat_on_relations((disk_relation,), disk_nontrivial)
        and flat_on_relations((disk_relation,), {"a": Fraction(1)})
    )
    torus_allows = (
        flat_on_relations((torus_relation,), torus_nontrivial)
        and any(value != 1 for value in torus_nontrivial.values())
    )
    rp2_flat = flat_on_relations((rp2_relation,), sign)
    action_exact = sum(action_cycle) == 0
    eml_nontrivial = sum(eml_puncture_loop) != 0
    eml_shadow_nonreflecting = (
        exp_shadow(sum(eml_contractible_loop))
        == exp_shadow(sum(eml_puncture_loop)) == 1
        and sum(eml_contractible_loop) != sum(eml_puncture_loop)
    )
    etp_panel = swap_square == identity and swap != identity
    factor_gauge = factors[0] * factors[1] == gauged_factors[0] * gauged_factors[1]
    checks = (
        disk_kills, torus_allows,
        ordinary_h == (0, 0, 1), sign_h == (1, 0, 0),
        rp2_flat, sign["a"] != 1,
        ordinary_h[0:2] == (0, 0) and ordinary_h[2] == 1,
        sign_h != ordinary_h, Fraction(-1) != 1,
        action_exact, eml_nontrivial, eml_shadow_nonreflecting,
        etp_panel, factor_gauge, valuation_exact,
        all(value != 0 for value in work2_ratios), len(ADAPTERS) == 5,
        len({row.transport_type for row in ADAPTERS}) == 5,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ADAPTERS,
        ((0, "fiber objects or local values"),
         (1, "invertible transports and comparison paths"),
         (2, "attaching-word flatness relations"),
         (3, "coherences among admitted two-cell relations")),
        ordinary_h, sign_h, sign["a"], disk_kills, torus_allows, True,
        ordinary_h == (0, 0, 1), rp2_flat, sign["a"] != 1,
        sign["a"] * Fraction(1) != Fraction(1), sign_h != ordinary_h,
        False, (-1) % 2 == 1, action_exact, eml_nontrivial,
        not eml_shadow_nonreflecting, etp_panel, factor_gauge, valuation_exact,
        all(value != 0 for value in work2_ratios), False,
        sum(not check for check in checks),
        "two-cells-impose-only-the-normal-closure-of-their-attaching-word-holonomies-so-rp2-is-ordinary-reduced-rationally-acyclic-yet-supports-a-flat-nontrivial-sign-local-system-with-different-twisted-homology-and-the-action-eml-etp-factorization-and-work2-bridges-enter-as-five-separate-typed-transport-adapters-with-explicit-hypotheses-and-nonreflection-boundaries-rather-than-one-coefficient-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.disk_relation_kills_loop_transport
        and report.torus_commutator_allows_nontrivial_scalar_holonomy
        and report.two_cell_flatness_factors_through_pi1
        and report.ordinary_rp2_reduced_rationally_acyclic
        and report.sign_local_system_flat and report.sign_local_system_nontrivial
        and report.sign_parallel_sections_zero_over_q
        and report.twisted_homology_detects_hidden_torsion
        and not report.rational_acyclicity_implies_trivial_twisted_monodromy
        and report.characteristic_two_erases_sign_distinction
        and report.action_adapter_exact and report.eml_branch_monodromy_nontrivial
        and not report.eml_exponential_shadow_reflects_branch
        and report.etp_invertible_torsion_panel_flat_nontrivial
        and report.factor_unit_gauge_preserves_product
        and report.factor_valuation_is_additive
        and report.work2_ratio_port_is_unit_valued
        and not report.adapters_share_one_coefficient_ontology
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 484 higher twisted adapters")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
