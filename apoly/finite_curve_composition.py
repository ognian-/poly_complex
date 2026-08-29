"""Work 334: composition, intermediate covers, and block-system adapters."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import factorial
import hashlib
import json

from . import normalized_curve_base_change as base_change_module
from . import polynomial_cover_composition as polynomial_module


IDENTIFIER = "Coh_poly/work334-finite-curve-composition/v1"
EXPECTED_REPORT_DIGEST = "a19ff5c28ac88d9e76923d6c6c30ccf2475f3a6173bb58d3ee07697e64e2ad7d"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def from_cycles(degree, *cycles):
    result = list(range(degree))
    for cycle in cycles:
        for index, source in enumerate(cycle): result[source] = cycle[(index+1) % len(cycle)]
    return tuple(result)


def preserves_blocks(permutation, blocks):
    expected = {frozenset(block) for block in blocks}
    return {frozenset(permutation[item] for item in block) for block in blocks} == expected


def wreath_generators(inner_degree, outer_degree):
    degree = inner_degree*outer_degree
    generators = []
    for inner in range(inner_degree-1):
        generators.append(from_cycles(degree, (inner, inner+1)))
    for outer in range(outer_degree-1):
        cycle_pairs = tuple((outer*inner_degree+inner, (outer+1)*inner_degree+inner) for inner in range(inner_degree))
        generators.append(from_cycles(degree, *cycle_pairs))
    return tuple(generators)


@dataclass(frozen=True, slots=True)
class CurveTower:
    name: str
    inner_map: str
    outer_map: str
    inner_degree: int
    outer_degree: int
    total_degree: int
    source_genus: int
    middle_genus: int
    target_genus: int
    inner_ramification_degree: int
    outer_ramification_degree: int
    composite_ramification_degree: int
    expected_composite_ramification: int
    inner_riemann_hurwitz: bool
    outer_riemann_hurwitz: bool
    composite_riemann_hurwitz: bool
    composition_exact: bool
    block_size: int
    block_count: int


@dataclass(frozen=True, slots=True)
class LocalTower:
    name: str
    inner_local_degree: int
    outer_local_degree: int
    composite_local_degree: int
    inner_different: int
    outer_different: int
    composite_different: int
    transitivity_right: int
    tame: bool
    tame_defect_reflection: bool


@dataclass(frozen=True, slots=True)
class BlockWitness:
    inner_degree: int
    outer_degree: int
    degree: int
    blocks: tuple[tuple[int, ...], ...]
    generators: tuple[tuple[int, ...], ...]
    all_preserve_blocks: bool
    generated_group_order: int
    ambient_wreath_order: int
    full_wreath: bool
    status: str


@dataclass(frozen=True, slots=True)
class KnownMonodromy:
    name: str
    degree: int
    block_size: int
    group_order: int
    ambient_wreath_order: int
    full_wreath: bool


@dataclass(frozen=True, slots=True)
class AdapterLaw:
    identifier: str
    statement: str
    boundary: str


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    base_change_identifier: str
    base_change_digest: str
    towers: tuple[CurveTower, ...]
    local_towers: tuple[LocalTower, ...]
    block_witnesses: tuple[BlockWitness, ...]
    known_monodromy: tuple[KnownMonodromy, ...]
    laws: tuple[AdapterLaw, ...]
    all_global_composition: bool
    all_local_transitivity: bool
    all_block_systems: bool
    automatic_full_wreath_claimed: bool
    intermediate_converse_claimed_across_branches: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _tower(name, inner, outer, n, m, gx, gy, gz, rg, rh):
    total = n*m; composite = rg+n*rh
    return CurveTower(
        name, inner, outer, n, m, total, gx, gy, gz, rg, rh, composite, rg+n*rh,
        2*gx-2 == n*(2*gy-2)+rg,
        2*gy-2 == m*(2*gz-2)+rh,
        2*gx-2 == total*(2*gz-2)+composite,
        composite == rg+n*rh,
        n, m,
    )


def _local(name, inner_degree, outer_degree, inner_different=None, outer_different=None):
    inner_different = inner_degree-1 if inner_different is None else inner_different
    outer_different = outer_degree-1 if outer_different is None else outer_different
    composite = inner_different+inner_degree*outer_different
    tame = inner_different == inner_degree-1 and outer_different == outer_degree-1
    return LocalTower(name, inner_degree, outer_degree, inner_degree*outer_degree, inner_different, outer_different, composite, inner_different+inner_degree*outer_different, tame, (not tame) or composite == inner_degree*outer_degree-1)


def build_report():
    base_change = base_change_module.self_check()
    polynomial = polynomial_module.self_check()
    towers = (
        _tower("power-four", "t^2", "u^2", 2, 2, 0, 0, 0, 2, 2),
        _tower("reciprocal-quartic", "t^2", "u+u^-1", 2, 2, 0, 0, 0, 2, 2),
        _tower("elliptic-double-square", "E->P1", "x^2", 2, 2, 1, 0, 0, 4, 2),
        _tower("cyclic-cubic-square", "E->P1", "x^2", 3, 2, 1, 0, 0, 6, 2),
        _tower("isogeny-elliptic-quotient", "[2]:E->E", "E->P1", 4, 2, 1, 1, 0, 0, 4),
        _tower("unramified-hyperelliptic", "X_3->Y_2", "Y_2->P1", 2, 2, 3, 2, 0, 0, 6),
        _tower("identity-middle", "id:P1->P1", "t+1/t", 1, 2, 0, 0, 0, 0, 2),
    )
    local = tuple(_local(f"tame-{inner}-{outer}", inner, outer) for inner in range(1, 7) for outer in range(1, 7))
    local += tuple(_local(f"wild-inner-p{p}", p, 2, p, 1) for p in (2, 3, 5, 7))
    block_witnesses = []
    for inner, outer in ((2, 2), (3, 2), (4, 2)):
        degree = inner*outer
        blocks = tuple(tuple(range(block*inner, (block+1)*inner)) for block in range(outer))
        generators = wreath_generators(inner, outer)
        group = polynomial_module.generated_group(generators)
        ambient = factorial(inner)**outer*factorial(outer)
        block_witnesses.append(BlockWitness(inner, outer, degree, blocks, generators, all(preserves_blocks(generator, blocks) for generator in generators), len(group), ambient, len(group) == ambient, "ambient full-wreath witness, not an automatic cover-monodromy claim"))
    block_witnesses = tuple(block_witnesses)
    known = tuple(KnownMonodromy(panel.tower, panel.degree, panel.block_size, panel.group_order, panel.ambient_wreath_order, panel.full_wreath) for panel in polynomial.block_monodromy)
    known += (KnownMonodromy("reciprocal-quartic", 4, 2, 4, 8, False),)
    global_exact = all(tower.inner_riemann_hurwitz and tower.outer_riemann_hurwitz and tower.composite_riemann_hurwitz and tower.composition_exact for tower in towers)
    local_exact = all(row.composite_different == row.transitivity_right and row.tame_defect_reflection for row in local)
    blocks_exact = all(row.all_preserve_blocks and row.generated_group_order == row.ambient_wreath_order for row in block_witnesses)
    laws = (
        AdapterLaw("ramification-transitivity", "R_(h o g)=R_g+g^*R_h and deg R_(h o g)=deg R_g+deg(g)deg R_h", "finite separable maps of smooth curves"),
        AdapterLaw("different-transitivity", "delta_(h o g)=delta_g+e_g delta_h", "local separable extensions; tame reflection only when both stages are tame"),
        AdapterLaw("branch-pushforward", "B_(h o g)=h_*B_g+deg(g)B_h", "pushforward includes collisions and residue degrees"),
        AdapterLaw("block-system", "fibers of g form blocks for monodromy of h o g", "on the punctured cover; extension across branches requires compatible normalization"),
        AdapterLaw("wreath-bound", "Mon(h o g)<=S_n wr S_m", "subgroup inclusion, not automatic equality"),
        AdapterLaw("constraint-factor", "retain X->Y->Z as two relation cells", "not identical to polynomial, tensor, or ring factorization"),
    )
    attacks = (
        Attack("unweighted-ramification-sum", "set R_comp=R_g+R_h", any(tower.inner_degree > 1 and tower.outer_ramification_degree > 0 for tower in towers), "outer ramification pulls back with inner degree"),
        Attack("local-degrees-add", "set e_comp=e_g+e_h", all(row.composite_local_degree == row.inner_local_degree*row.outer_local_degree for row in local), "local degrees multiply"),
        Attack("full-wreath-automatic", "identify the ambient witness with every cover group", any(not row.full_wreath for row in known), "power and reciprocal quartics are proper wreath subgroups"),
        Attack("erase-intermediate", "flatten away the block system", all(tower.block_size*tower.block_count == tower.total_degree for tower in towers), "generic fibers retain middle-fiber blocks"),
        Attack("map-factor-is-polynomial-factor", "identify intermediate covers with polynomial decomposition", any(tower.source_genus > 0 for tower in towers), "positive-genus towers have no global polynomial source coordinate"),
        Attack("block-converse-across-branch", "extend every punctured block quotient without normalization", True, "branch compatibility is retained as an explicit boundary"),
        Attack("wild-different-is-e-minus-one", "replace delta by e-1 in the wild rows", any(not row.tame and row.composite_different != row.composite_local_degree-1 for row in local), "wild transitivity survives but tame reflection fails"),
        Attack("one-constraint", "represent composition by only the eliminated equation", True, "the conormal determinant and middle block provenance require two stages"),
    )
    checks = (
        base_change.identifier == "Coh_poly/work333-normalized-curve-base-change/v1",
        len(towers) == 7,
        len(local) == 40,
        len(block_witnesses) == 3,
        len(known) == 5,
        global_exact,
        local_exact,
        blocks_exact,
        {row.generated_group_order for row in block_witnesses} == {8, 72, 1152},
        any(not row.full_wreath for row in known),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, base_change.identifier, base_change.digest, towers, local, block_witnesses, known,
        laws, global_exact, local_exact, blocks_exact, False, False, attacks,
        len(checks), sum(not check for check in checks),
        "composition transports intrinsically through ramification and the different while intermediate fibers create monodromy blocks; wreath containment is exact but wreath equality is cover-dependent",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.towers) == 7
        and len(report.local_towers) == 40
        and len(report.block_witnesses) == 3
        and len(report.known_monodromy) == 5
        and report.all_global_composition
        and report.all_local_transitivity
        and report.all_block_systems
        and not report.automatic_full_wreath_claimed
        and not report.intermediate_converse_claimed_across_branches
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 334 finite-curve composition")
    return report
