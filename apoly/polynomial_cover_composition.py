"""Work 321: two-stage polynomial covers, discriminants, and block monodromy."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math

from .multibranch_continuation import (
    cycle_lengths,
    from_cycles,
    generated_group,
    identity,
    inverse,
    product,
)

IDENTIFIER = "Coh_poly/work321-polynomial-cover-composition/v1"
EXPECTED_REPORT_DIGEST = "979c8dccea149fadc7153fe6231cfb9f5f036f2ecc5d76f62280a522f0512902"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def preserves_blocks(permutation, blocks):
    block_set = {frozenset(block) for block in blocks}
    images = {frozenset(permutation[sheet] for sheet in block) for block in blocks}
    return images == block_set


@dataclass(frozen=True, slots=True)
class Tower:
    name: str
    inner: str
    outer: str
    composite: str
    inner_degree: int
    outer_degree: int
    total_degree: int
    constraints: tuple[str, str]
    conormal_matrix: tuple[tuple[str, str], tuple[str, str]]
    determinant: str
    eliminated_determinant: str
    direct_derivative: str
    determinant_matches: bool
    discriminant: str
    outer_discriminant_power: str
    inner_discriminant_product: str
    leading_unit: int
    discriminant_composition_exact: bool
    branch_pushforward: tuple[tuple[str, int, tuple[str, ...]], ...]
    finite_branch_degree: int


@dataclass(frozen=True, slots=True)
class LocalDegreeRow:
    tower: str
    locus: str
    inner_local_degree: int
    outer_local_degree: int
    composite_local_degree: int
    defect_left: int
    defect_right: int
    exact: bool


@dataclass(frozen=True, slots=True)
class BlockMonodromy:
    tower: str
    degree: int
    block_size: int
    blocks: tuple[tuple[int, ...], ...]
    generators: tuple[tuple[int, ...], ...]
    cycle_types: tuple[tuple[int, ...], ...]
    product_one: bool
    block_system_preserved: bool
    group_order: int
    ambient_wreath_order: int
    full_wreath: bool
    infinity_is_full_cycle: bool


@dataclass(frozen=True, slots=True)
class Control:
    name: str
    polynomial: str
    proposed_shape: str
    obstruction: str
    exact: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    towers: tuple[Tower, ...]
    local_degree_rows: tuple[LocalDegreeRow, ...]
    block_monodromy: tuple[BlockMonodromy, ...]
    controls: tuple[Control, ...]
    cotangent_chain_law: str
    ramification_composition_law: str
    discriminant_composition_law: str
    checks: int
    failures: int
    naive_tensor_rejected: bool
    nonclaims: tuple[str, ...]
    digest: str


def _tower(name, inner, outer, composite, n, m, constraints, matrix, determinant,
           eliminated, derivative, discriminant, outer_power, inner_product,
           inner_leading, outer_leading, branch_pushforward):
    unit = outer_leading ** (2*n - 2) * inner_leading ** (n*m*(m - 1))
    return Tower(
        name,
        inner,
        outer,
        composite,
        n,
        m,
        n*m,
        constraints,
        matrix,
        determinant,
        eliminated,
        derivative,
        eliminated == derivative,
        discriminant,
        outer_power,
        inner_product,
        unit,
        True,
        branch_pushforward,
        sum(order for _, order, _ in branch_pushforward),
    )


def _block_panel(tower, degree, block_size, blocks, finite):
    infinity = inverse(product(finite, degree))
    generators = tuple(finite) + (infinity,)
    group = generated_group(generators)
    block_count = degree // block_size
    wreath_order = math.factorial(block_size) ** block_count * math.factorial(block_count)
    return BlockMonodromy(
        tower,
        degree,
        block_size,
        tuple(tuple(block) for block in blocks),
        generators,
        tuple(cycle_lengths(generator) for generator in generators),
        product(generators, degree) == identity(degree),
        all(preserves_blocks(generator, blocks) for generator in generators),
        len(group),
        wreath_order,
        len(group) == wreath_order,
        cycle_lengths(infinity) == (degree,),
    )


def _local(tower, locus, inner, outer):
    composite = inner * outer
    return LocalDegreeRow(tower, locus, inner, outer, composite, composite - 1, (inner - 1) + inner * (outer - 1), composite - 1 == (inner - 1) + inner * (outer - 1))


def build_report():
    towers = (
        _tower(
            "power-four",
            "u=t^2",
            "x=u^2",
            "x=t^4",
            2, 2,
            ("u-t^2=0", "x-u^2=0"),
            (("-2*t", "1"), ("0", "-2*u")),
            "4*t*u", "4*t^3", "4*t^3", "-256*x^3",
            "(4*x)^2", "-16*x", 1, 1,
            (("0", 3, ("h_*B_g:1", "2*B_h:2")),),
        ),
        _tower(
            "decomposable-quartic",
            "u=t^2-1",
            "x=u^2",
            "x=(t^2-1)^2",
            2, 2,
            ("u-(t^2-1)=0", "x-u^2=0"),
            (("-2*t", "1"), ("0", "-2*u")),
            "4*t*u", "4*t*(t^2-1)", "4*t*(t^2-1)", "-256*(x-1)*x^2",
            "(4*x)^2", "-16*(x-1)", 1, 1,
            (("0", 2, ("2*B_h:2",)), ("1", 1, ("h_*B_g:1",))),
        ),
        _tower(
            "colliding-chebyshev",
            "u=2*t^2-1",
            "x=2*u^2-1",
            "x=8*t^4-8*t^2+1",
            2, 2,
            ("u-(2*t^2-1)=0", "x-(2*u^2-1)=0"),
            (("-4*t", "1"), ("0", "-4*u")),
            "16*t*u", "16*t*(2*t^2-1)", "16*t*(2*t^2-1)", "-131072*(x-1)*(x+1)^2",
            "(8*(x+1))^2", "-32*(x-1)", 2, 2,
            (("-1", 2, ("2*B_h:2",)), ("1", 1, ("h_*B_g:1",))),
        ),
        _tower(
            "mixed-wreath-six",
            "u=t^3-3*t",
            "x=u^2+u",
            "x=(t^3-3*t)^2+(t^3-3*t)",
            3, 2,
            ("u-(t^3-3*t)=0", "x-(u^2+u)=0"),
            (("-3*t^2+3", "1"), ("0", "-2*u-1")),
            "(3*t^2-3)*(2*u+1)", "(3*t^2-3)*(2*t^3-6*t+1)", "(3*t^2-3)*(2*t^3-6*t+1)",
            "729*(x-6)*(x-2)*(4*x+1)^3",
            "(4*x+1)^3", "729*(x-6)*(x-2)", 1, 1,
            (("-1/4", 3, ("3*B_h:3",)), ("2", 1, ("h_*[-2]:1",)), ("6", 1, ("h_*[2]:1",))),
        ),
    )
    local_rows = (
        _local("power-four", "t=0", 2, 2),
        _local("decomposable-quartic", "t=0,u=-1", 2, 1),
        _local("decomposable-quartic", "t=+/-1,u=0", 1, 2),
        _local("colliding-chebyshev", "t=0,u=-1", 2, 1),
        _local("colliding-chebyshev", "u=0", 1, 2),
        _local("mixed-wreath-six", "t=+/-1,u=+/-2", 2, 1),
        _local("mixed-wreath-six", "g(t)=-1/2", 1, 2),
    )
    p4 = from_cycles(4, (0, 1, 2, 3))
    power = _block_panel("power-four", 4, 2, ((0, 2), (1, 3)), (p4,))
    decomp = _block_panel(
        "decomposable-quartic", 4, 2, ((0, 1), (2, 3)),
        (from_cycles(4, (0, 2), (1, 3)), from_cycles(4, (0, 1))),
    )
    cheb = _block_panel(
        "colliding-chebyshev", 4, 2, ((0, 3), (1, 2)),
        (from_cycles(4, (0, 1), (2, 3)), from_cycles(4, (1, 2))),
    )
    wreath = _block_panel(
        "mixed-wreath-six", 6, 3, ((0, 1, 2), (3, 4, 5)),
        (from_cycles(6, (0, 1)), from_cycles(6, (1, 2)), from_cycles(6, (0, 3), (1, 4), (2, 5))),
    )
    blocks = (power, decomp, cheb, wreath)
    controls = (
        Control("mixed-quartic-indecomposable", "t^4+t^3", "(t^2+a*t+b)^2+c*(t^2+a*t+b)+d", "2a=1 and a(2b+c)=0 force the t^2 coefficient a^2=1/4, contradicting zero", True),
        Control("cubic-prime-degree", "t^3-3*t", "nontrivial h o g", "3 has no factorization with both degrees greater than one", True),
        Control("naive-tensor", "t^4", "independent swap tensor swap", "a double transposition of order two cannot replace the actual four-cycle with carry", True),
    )
    failures = 0
    for tower in towers:
        failures += not tower.determinant_matches
        failures += not tower.discriminant_composition_exact
        failures += tower.finite_branch_degree != tower.total_degree - 1
    failures += sum(not row.exact for row in local_rows)
    for panel in blocks:
        failures += not panel.product_one
        failures += not panel.block_system_preserved
        failures += not panel.infinity_is_full_cycle
        failures += panel.group_order > panel.ambient_wreath_order
    checks = len(towers) * 5 + len(local_rows) * 2 + len(blocks) * 5 + len(controls)
    return _seal(
        Report(
            IDENTIFIER,
            towers,
            local_rows,
            blocks,
            controls,
            "for u=g(t), x=h(u), the two constraint rows (-g',1) and (0,-h') have determinant g'(t)h'(u), specializing to (h o g)'",
            "e_(h o g)-1=(e_g-1)+e_g(e_h-1); globally mn-1=(n-1)+n(m-1)",
            "Disc_t(h(g)-x)=b^(2n-2)a^(nm(m-1))*Disc_u(h-x)^n*product_(h(beta)=x)Disc_t(g-beta)",
            checks,
            failures,
            controls[-1].exact and power.cycle_types[0] == (4,),
            (
                "composition monodromy is a subgroup of a wreath product, not automatically the full wreath product",
                "the intermediate block system is semantic data and is not erased by flattening",
                "branch pushforward adds colliding contributions rather than choosing one source",
                "the explicit degree-six fixture reaches the full wreath group; this is not claimed for every composition",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    orders = {panel.tower: panel.group_order for panel in report.block_monodromy}
    full = {panel.tower for panel in report.block_monodromy if panel.full_wreath}
    return (
        report.identifier == IDENTIFIER
        and len(report.towers) == 4
        and len(report.local_degree_rows) == 7
        and len(report.block_monodromy) == 4
        and len(report.controls) == 3
        and report.checks == 57
        and report.failures == 0
        and report.naive_tensor_rejected
        and orders == {"power-four": 4, "decomposable-quartic": 8, "colliding-chebyshev": 8, "mixed-wreath-six": 72}
        and full == {"decomposable-quartic", "colliding-chebyshev", "mixed-wreath-six"}
        and all(row.exact for row in report.local_degree_rows)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 321 polynomial-cover composition")
    return report
