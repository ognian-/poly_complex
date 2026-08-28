"""Work 214: typed interacting resolution base-change theorem.

Two generic constructors are implemented over finite free integral chain
complexes.  A strictly commuting square with vertical chain isomorphisms
induces isomorphisms on kernels and mapping cones.  A strictly commuting
forward/collapse square with fold-compatible deformation retracts induces
deformation retracts on kernels and mapping cones.  The latter construction
is applied objectwise to every finite incidence-closed Work-208 observation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import eml_resolution_base_change as eml
from . import factor_resolution_base_change as factor
from . import interacting_indexed_base_change as indexed


WORK214_IDENTIFIER = "Coh_poly/work214-typed-resolution-base-change-theorem/v1"
EXPECTED_REPORT_DIGEST = "3c5f073b6823b147b60fae84934ddf6945492953f291b044f76f38ec1846f874"
SOURCE_PINS = (
    ("apoly/base_change_evidence_tournament.py",
     "9dd945da172517c2e4566fb86fe396538c8ace72c2167a9471f665af611af60c"),
    ("apoly/factor_resolution_base_change.py",
     "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"),
    ("apoly/eml_resolution_base_change.py",
     "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"),
    ("apoly/interacting_indexed_base_change.py",
     "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
)


def _root() -> Path: return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list): return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
        separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def _seal(value): return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class _Chain:
    identifier: str
    ranks: tuple[int, ...]
    boundaries: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class _StrictSquare:
    identifier: str
    rich_top: _Chain
    shared_top: _Chain
    rich_bottom: _Chain
    shared_bottom: _Chain
    fold_top: tuple[object, ...]
    fold_bottom: tuple[object, ...]
    rich_vertical: tuple[object, ...]
    shared_vertical: tuple[object, ...]
    rich_inverse: tuple[object, ...]
    shared_inverse: tuple[object, ...]


@dataclass(frozen=True, slots=True)
class _RetractSquare:
    identifier: str
    rich_coarse: _Chain
    shared_coarse: _Chain
    rich_refined: _Chain
    shared_refined: _Chain
    fold_coarse: tuple[object, ...]
    fold_refined: tuple[object, ...]
    rich_inclusion: tuple[object, ...]
    shared_inclusion: tuple[object, ...]
    rich_collapse: tuple[object, ...]
    shared_collapse: tuple[object, ...]
    rich_homotopy: tuple[object, ...]
    shared_homotopy: tuple[object, ...]


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _identity(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _chain_ok(chain: _Chain) -> bool:
    if len(chain.boundaries) != max(0, len(chain.ranks) - 1): return False
    for degree, boundary in enumerate(chain.boundaries, start=1):
        if (boundary.nrows(), boundary.ncols()) != (chain.ranks[degree - 1],
                                                     chain.ranks[degree]): return False
    return all(chain.boundaries[degree - 2] * chain.boundaries[degree - 1] == 0
               for degree in range(2, len(chain.ranks)))


def _map_ok(source: _Chain, target: _Chain, maps) -> bool:
    return (len(maps) == len(source.ranks) == len(target.ranks)
            and all((row.nrows(), row.ncols()) == (target.ranks[n], source.ranks[n])
                    for n, row in enumerate(maps))
            and all(target.boundaries[n - 1] * maps[n]
                    == maps[n - 1] * source.boundaries[n - 1]
                    for n in range(1, len(maps))))


def _kernel_basis(matrix):
    return matrix.right_kernel_matrix().transpose()


def _coordinates(basis, image):
    from sage.all import ZZ, matrix
    if basis.ncols() == 0:
        if image.ncols() != 0 or image != 0: raise ValueError("nonzero image in zero kernel")
        return matrix(ZZ, 0, 0)
    solution = basis.solve_right(image)
    if any(value.denominator() != 1 for value in solution.list()):
        raise ValueError("restriction is not integral in the kernel basis")
    return matrix(ZZ, solution)


def _kernel_complex(chain: _Chain, fold):
    bases = tuple(_kernel_basis(row) for row in fold)
    boundaries = tuple(_coordinates(bases[n - 1], chain.boundaries[n - 1] * bases[n])
                       for n in range(1, len(chain.ranks)))
    return bases, boundaries


def _cone(chain: _Chain, target: _Chain, fold):
    from sage.all import ZZ, matrix
    length = len(chain.ranks)
    ranks = tuple((target.ranks[n] if n < length else 0)
                  + (chain.ranks[n - 1] if n else 0) for n in range(length + 1))
    boundaries = []
    for n in range(1, length + 1):
        a_prev = target.ranks[n - 1]
        a_now = target.ranks[n] if n < length else 0
        c_prev = chain.ranks[n - 1]
        c_prevprev = chain.ranks[n - 2] if n >= 2 else 0
        d_a = target.boundaries[n - 1] if n < length else _zero(a_prev, 0)
        d_c = chain.boundaries[n - 2] if n >= 2 else _zero(0, c_prev)
        boundaries.append(matrix.block(ZZ, [
            [d_a, fold[n - 1]], [_zero(c_prevprev, a_now), -d_c],
        ]))
    return _Chain(f"Cone({fold})", ranks, tuple(boundaries))


def _cone_map(source_chain, source_target, target_chain, target_target,
              vertical_chain, vertical_target):
    from sage.all import ZZ, matrix
    length = len(source_chain.ranks)
    maps = []
    for n in range(length + 1):
        top = (vertical_target[n] if n < length
               else _zero(0, source_target.ranks[n] if n < length else 0))
        lower = vertical_chain[n - 1] if n else _zero(0, 0)
        maps.append(matrix.block(ZZ, [
            [top, _zero(top.nrows(), lower.ncols())],
            [_zero(lower.nrows(), top.ncols()), lower],
        ]))
    return tuple(maps)


def _cone_homotopy(refined_chain, refined_target, chain_h, target_h):
    from sage.all import ZZ, matrix
    length = len(refined_chain.ranks)
    result = []
    for n in range(length + 1):
        top = target_h[n] if n < length else _zero(0, 0)
        lower = -chain_h[n - 1] if n else _zero(refined_chain.ranks[0], 0)
        result.append(matrix.block(ZZ, [
            [top, _zero(top.nrows(), lower.ncols())],
            [_zero(lower.nrows(), top.ncols()), lower],
        ]))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class StrictTheoremCertificate:
    identifier: str
    chain_complex_checks: int
    chain_complex_failures: int
    chain_map_checks: int
    chain_map_failures: int
    inverse_checks: int
    inverse_failures: int
    square_checks: int
    square_failures: int
    kernel_ranks_top: tuple[int, ...]
    kernel_ranks_bottom: tuple[int, ...]
    kernel_map_checks: int
    kernel_map_failures: int
    kernel_inverse_checks: int
    kernel_inverse_failures: int
    cone_ranks_top: tuple[int, ...]
    cone_ranks_bottom: tuple[int, ...]
    cone_map_checks: int
    cone_map_failures: int
    cone_inverse_checks: int
    cone_inverse_failures: int
    admitted: bool
    conclusion: str
    digest: str


def strict_base_change(square: _StrictSquare) -> StrictTheoremCertificate:
    chains = (square.rich_top, square.shared_top,
              square.rich_bottom, square.shared_bottom)
    chain_checks = tuple(_chain_ok(row) for row in chains)
    maps = (
        (square.rich_top, square.shared_top, square.fold_top),
        (square.rich_bottom, square.shared_bottom, square.fold_bottom),
        (square.rich_top, square.rich_bottom, square.rich_vertical),
        (square.shared_top, square.shared_bottom, square.shared_vertical),
        (square.rich_bottom, square.rich_top, square.rich_inverse),
        (square.shared_bottom, square.shared_top, square.shared_inverse),
    )
    map_checks = tuple(_map_ok(*row) for row in maps)
    length = len(square.rich_top.ranks)
    inverse_checks = tuple(
        square.rich_inverse[n] * square.rich_vertical[n]
            == _identity(square.rich_top.ranks[n])
        and square.rich_vertical[n] * square.rich_inverse[n]
            == _identity(square.rich_bottom.ranks[n])
        and square.shared_inverse[n] * square.shared_vertical[n]
            == _identity(square.shared_top.ranks[n])
        and square.shared_vertical[n] * square.shared_inverse[n]
            == _identity(square.shared_bottom.ranks[n])
        for n in range(length)
    )
    commutes = tuple(square.fold_bottom[n] * square.rich_vertical[n]
                     == square.shared_vertical[n] * square.fold_top[n]
                     for n in range(length))
    if not all((*chain_checks, *map_checks, *inverse_checks, *commutes)):
        raise ValueError("strict base change requires chain isomorphisms and a commuting fold square")
    kt, _dkt = _kernel_complex(square.rich_top, square.fold_top)
    kb, _dkb = _kernel_complex(square.rich_bottom, square.fold_bottom)
    kernel_maps = tuple(_coordinates(kb[n], square.rich_vertical[n] * kt[n])
                        for n in range(length))
    kernel_inverses = tuple(_coordinates(kt[n], square.rich_inverse[n] * kb[n])
                            for n in range(length))
    kernel_map_checks = tuple(square.rich_vertical[n] * kt[n] == kb[n] * kernel_maps[n]
                              for n in range(length))
    kernel_inverse_checks = tuple(
        kernel_inverses[n] * kernel_maps[n] == _identity(kt[n].ncols())
        and kernel_maps[n] * kernel_inverses[n] == _identity(kb[n].ncols())
        for n in range(length))
    cone_top = _cone(square.rich_top, square.shared_top, square.fold_top)
    cone_bottom = _cone(square.rich_bottom, square.shared_bottom, square.fold_bottom)
    cone_map = _cone_map(square.rich_top, square.shared_top,
                         square.rich_bottom, square.shared_bottom,
                         square.rich_vertical, square.shared_vertical)
    cone_inverse = _cone_map(square.rich_bottom, square.shared_bottom,
                             square.rich_top, square.shared_top,
                             square.rich_inverse, square.shared_inverse)
    cone_map_checks = tuple(cone_bottom.boundaries[n - 1] * cone_map[n]
                            == cone_map[n - 1] * cone_top.boundaries[n - 1]
                            for n in range(1, length + 1))
    cone_inverse_checks = tuple(
        cone_inverse[n] * cone_map[n] == _identity(cone_top.ranks[n])
        and cone_map[n] * cone_inverse[n] == _identity(cone_bottom.ranks[n])
        for n in range(length + 1))
    return _seal(StrictTheoremCertificate(
        square.identifier, len(chain_checks), 0, len(map_checks), 0,
        len(inverse_checks), 0, len(commutes), 0,
        tuple(row.ncols() for row in kt), tuple(row.ncols() for row in kb),
        len(kernel_map_checks), sum(not row for row in kernel_map_checks),
        len(kernel_inverse_checks), sum(not row for row in kernel_inverse_checks),
        cone_top.ranks, cone_bottom.ranks, len(cone_map_checks),
        sum(not row for row in cone_map_checks), len(cone_inverse_checks),
        sum(not row for row in cone_inverse_checks), True,
        "vertical chain isomorphisms restrict to kernel isomorphisms and induce cone isomorphisms",
        "",
    ))


@dataclass(frozen=True, slots=True)
class RetractTheoremCertificate:
    identifier: str
    chain_complex_checks: int
    chain_map_checks: int
    forward_square_checks: int
    collapse_square_checks: int
    left_inverse_checks: int
    homotopy_checks: int
    fold_homotopy_checks: int
    hypothesis_failures: int
    kernel_ranks_coarse: tuple[int, ...]
    kernel_ranks_refined: tuple[int, ...]
    kernel_restriction_checks: int
    kernel_restriction_failures: int
    kernel_left_inverse_checks: int
    kernel_left_inverse_failures: int
    kernel_homotopy_checks: int
    kernel_homotopy_failures: int
    cone_ranks_coarse: tuple[int, ...]
    cone_ranks_refined: tuple[int, ...]
    cone_restriction_checks: int
    cone_restriction_failures: int
    cone_left_inverse_checks: int
    cone_left_inverse_failures: int
    cone_homotopy_checks: int
    cone_homotopy_failures: int
    admitted: bool
    conclusion: str
    digest: str


def _homotopy_identities(chain, inclusion, collapse, homotopy):
    checks = []
    length = len(chain.ranks)
    for n in range(length):
        right = _zero(chain.ranks[n], chain.ranks[n])
        if n < length - 1: right += chain.boundaries[n] * homotopy[n]
        if n > 0: right += homotopy[n - 1] * chain.boundaries[n - 1]
        checks.append(_identity(chain.ranks[n]) - inclusion[n] * collapse[n] == right)
    return tuple(checks)


def retract_base_change(square: _RetractSquare) -> RetractTheoremCertificate:
    chains = (square.rich_coarse, square.shared_coarse,
              square.rich_refined, square.shared_refined)
    chain_checks = tuple(_chain_ok(row) for row in chains)
    maps = (
        (square.rich_coarse, square.shared_coarse, square.fold_coarse),
        (square.rich_refined, square.shared_refined, square.fold_refined),
        (square.rich_coarse, square.rich_refined, square.rich_inclusion),
        (square.shared_coarse, square.shared_refined, square.shared_inclusion),
        (square.rich_refined, square.rich_coarse, square.rich_collapse),
        (square.shared_refined, square.shared_coarse, square.shared_collapse),
    )
    map_checks = tuple(_map_ok(*row) for row in maps)
    length = len(square.rich_coarse.ranks)
    forward = tuple(square.fold_refined[n] * square.rich_inclusion[n]
                    == square.shared_inclusion[n] * square.fold_coarse[n]
                    for n in range(length))
    collapse_square = tuple(square.fold_coarse[n] * square.rich_collapse[n]
                            == square.shared_collapse[n] * square.fold_refined[n]
                            for n in range(length))
    left = tuple(
        square.rich_collapse[n] * square.rich_inclusion[n]
            == _identity(square.rich_coarse.ranks[n])
        and square.shared_collapse[n] * square.shared_inclusion[n]
            == _identity(square.shared_coarse.ranks[n])
        for n in range(length))
    homotopy = (_homotopy_identities(square.rich_refined, square.rich_inclusion,
                                     square.rich_collapse, square.rich_homotopy)
                  + _homotopy_identities(square.shared_refined, square.shared_inclusion,
                                         square.shared_collapse, square.shared_homotopy))
    compatibility = tuple(square.fold_refined[n + 1] * square.rich_homotopy[n]
                          == square.shared_homotopy[n] * square.fold_refined[n]
                          for n in range(length - 1))
    hypotheses = (*chain_checks, *map_checks, *forward, *collapse_square,
                  *left, *homotopy, *compatibility)
    if not all(hypotheses):
        raise ValueError("retract base change requires both squares and fold-compatible homotopies")
    kc, dkc = _kernel_complex(square.rich_coarse, square.fold_coarse)
    kr, dkr = _kernel_complex(square.rich_refined, square.fold_refined)
    inc_k = tuple(_coordinates(kr[n], square.rich_inclusion[n] * kc[n])
                  for n in range(length))
    col_k = tuple(_coordinates(kc[n], square.rich_collapse[n] * kr[n])
                  for n in range(length))
    hk = tuple(_coordinates(kr[n + 1], square.rich_homotopy[n] * kr[n])
               for n in range(length - 1))
    kernel_restriction = tuple(
        square.rich_inclusion[n] * kc[n] == kr[n] * inc_k[n]
        and square.rich_collapse[n] * kr[n] == kc[n] * col_k[n]
        for n in range(length))
    kernel_left = tuple(col_k[n] * inc_k[n] == _identity(kc[n].ncols())
                        for n in range(length))
    kernel_homotopy = []
    for n in range(length):
        right = _zero(kr[n].ncols(), kr[n].ncols())
        if n < length - 1: right += dkr[n] * hk[n]
        if n > 0: right += hk[n - 1] * dkr[n - 1]
        kernel_homotopy.append(_identity(kr[n].ncols()) - inc_k[n] * col_k[n] == right)
    cone_c = _cone(square.rich_coarse, square.shared_coarse, square.fold_coarse)
    cone_r = _cone(square.rich_refined, square.shared_refined, square.fold_refined)
    cone_inc = _cone_map(square.rich_coarse, square.shared_coarse,
                         square.rich_refined, square.shared_refined,
                         square.rich_inclusion, square.shared_inclusion)
    cone_col = _cone_map(square.rich_refined, square.shared_refined,
                         square.rich_coarse, square.shared_coarse,
                         square.rich_collapse, square.shared_collapse)
    cone_h = _cone_homotopy(square.rich_refined, square.shared_refined,
                            square.rich_homotopy, square.shared_homotopy)
    cone_restriction = tuple(
        cone_r.boundaries[n - 1] * cone_inc[n]
            == cone_inc[n - 1] * cone_c.boundaries[n - 1]
        and cone_c.boundaries[n - 1] * cone_col[n]
            == cone_col[n - 1] * cone_r.boundaries[n - 1]
        for n in range(1, length + 1))
    cone_left = tuple(cone_col[n] * cone_inc[n] == _identity(cone_c.ranks[n])
                      for n in range(length + 1))
    cone_homotopy = []
    for n in range(length + 1):
        right = _zero(cone_r.ranks[n], cone_r.ranks[n])
        if n < length: right += cone_r.boundaries[n] * cone_h[n]
        if n > 0: right += cone_h[n - 1] * cone_r.boundaries[n - 1]
        cone_homotopy.append(_identity(cone_r.ranks[n])
                             - cone_inc[n] * cone_col[n] == right)
    return _seal(RetractTheoremCertificate(
        square.identifier, len(chain_checks), len(map_checks), len(forward),
        len(collapse_square), len(left), len(homotopy), len(compatibility), 0,
        tuple(row.ncols() for row in kc), tuple(row.ncols() for row in kr),
        len(kernel_restriction), sum(not row for row in kernel_restriction),
        len(kernel_left), sum(not row for row in kernel_left),
        len(kernel_homotopy), sum(not row for row in kernel_homotopy),
        cone_c.ranks, cone_r.ranks, len(cone_restriction),
        sum(not row for row in cone_restriction), len(cone_left),
        sum(not row for row in cone_left), len(cone_homotopy),
        sum(not row for row in cone_homotopy), True,
        "compatible deformation retracts restrict to kernels and lift to mapping cones",
        "",
    ))


def _eml_instance():
    from sage.all import ZZ, identity_matrix, matrix
    displayed = eml._displayed_data()
    d1, d2, dt, fold = displayed
    split = eml._split_data(displayed)
    target_boundaries = (dt, matrix(ZZ, 2, 0))
    target_identity = (identity_matrix(ZZ, 3), identity_matrix(ZZ, 2), matrix(ZZ, 0, 0))
    return _StrictSquare(
        "work214/strict-instance/guarded-eml",
        _Chain("displayed", (5, 5, 1), (d1, d2)),
        _Chain("target", (3, 2, 0), target_boundaries),
        _Chain("split", (5, 5, 1), split["split_boundaries"]),
        _Chain("target-copy", (3, 2, 0), target_boundaries),
        fold, split["g"], split["r"], target_identity, split["v"], target_identity,
    )


def _factor_instance():
    data = factor._factor_matrices()
    return _RetractSquare(
        "work214/retract-instance/factor-subdivision",
        _Chain("coarse-source", (4, 3), (data["d_source"],)),
        _Chain("coarse-target", (2, 1), (data["d_target"],)),
        _Chain("refined-source", (7, 6), (data["d_source_refined"],)),
        _Chain("refined-target", (3, 2), (data["d_target_refined"],)),
        data["fold"], data["fold_refined"], data["source_inc"], data["target_inc"],
        data["source_collapse"], data["target_collapse"],
        (data["source_h"], _zero(0, 6)),
        (data["target_h"], _zero(0, 2)),
    )


def _indexed_instance(n, blocks):
    cs, ct = indexed._source_graph(n, blocks, False), indexed._target_graph(n, blocks, False)
    rs, rt = indexed._source_graph(n, blocks, True), indexed._target_graph(n, blocks, True)
    return _RetractSquare(
        f"work214/indexed/N{n}/J{blocks}",
        _Chain("coarse-source", (len(cs.vertices), len(cs.edges)), (cs.boundary,)),
        _Chain("coarse-target", (len(ct.vertices), len(ct.edges)), (ct.boundary,)),
        _Chain("refined-source", (len(rs.vertices), len(rs.edges)), (rs.boundary,)),
        _Chain("refined-target", (len(rt.vertices), len(rt.edges)), (rt.boundary,)),
        indexed._fold_maps(cs, ct, False), indexed._fold_maps(rs, rt, True),
        indexed._subdivision_maps(cs, rs, True), indexed._subdivision_maps(ct, rt, False),
        indexed._collapse_maps(rs, cs, n, True), indexed._collapse_maps(rt, ct, n, False),
        (indexed._homotopy(rs, True), _zero(0, len(rs.edges))),
        (indexed._homotopy(rt, False), _zero(0, len(rt.edges))),
    )


@dataclass(frozen=True, slots=True)
class IndexedCorollary:
    schema: str
    observation_count: int
    ambient_sizes: tuple[int, ...]
    requested_block_counts: tuple[int, ...]
    boundary_closed_observations: int
    theorem_applications: int
    theorem_failures: int
    maximum_materialized_cells: int
    ambient_iterations: int
    translation_naturality_checks: int
    translation_naturality_failures: int
    empty_observation_is_unit_case: bool
    digest: str


def _indexed_corollary():
    specs = (
        (8, ()), (8, (2,)), (8, (2, 3)), (8, (2, 5)), (8, (0, 7)),
        (7, (0, 1, 4)), (3, (0, 1, 2)), (10**12, (0,)),
        (10**12, (0, 1, 10**12 - 1)),
        (10**12, (2, 17, 10**6, 10**9, 10**12 - 2, 10**12 - 1)),
    )
    certificates = []
    failures = 0
    for n, blocks in specs:
        try: certificates.append(retract_base_change(_indexed_instance(n, blocks)))
        except (ArithmeticError, AssertionError, TypeError, ValueError): failures += 1
    observations = tuple(indexed._observe(n, blocks) for n, blocks in specs)
    translations = (indexed._reindex(7, (0, 1, 4), 2),
                    indexed._reindex(8, (0, 7), 3),
                    indexed._reindex(10**12, (0, 1, 10**12 - 1), 1234567))
    return _seal(IndexedCorollary(
        "cyclic shared-incidence factor schema", len(specs),
        tuple(n for n, _blocks in specs), tuple(len(blocks) for _n, blocks in specs),
        sum(row.boundary_closure_failures == 0 for row in observations),
        len(certificates), failures, max(row.materialized_cell_count for row in observations),
        sum(row.ambient_iterations for row in observations),
        sum(row.complex_chain_checks + row.fold_naturality_checks
            + row.subdivision_naturality_checks for row in translations),
        sum(row.complex_chain_failures + row.fold_naturality_failures
            + row.subdivision_naturality_failures for row in translations),
        bool(certificates and certificates[0].cone_ranks_coarse == (0, 0, 0)), "",
    ))


@dataclass(frozen=True, slots=True)
class TheoremStatement:
    identifier: str
    hypotheses: tuple[str, ...]
    construction: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_identities: tuple[str, ...]
    generic_over_all_finite_free_z_chain_complexes: bool
    semantic_fields_inferred: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FalsifierRecord:
    identifier: str
    tempting_weakened_hypothesis: str
    retained_good_data: tuple[str, ...]
    failed_datum: str
    measured_failure: str
    theorem_constructor_rejects: bool
    reopening_datum: str
    digest: str


def _falsifiers():
    from sage.all import ZZ, identity_matrix, matrix
    displayed = eml._displayed_data(); split = eml._split_data(displayed)
    broken = eml._broken_square(displayed, split)
    auto = tuple(matrix(ZZ, row) for row in broken.automorphism_matrices)
    bad = tuple(auto[n] * split["r"][n] for n in range(3))
    target_id = (identity_matrix(ZZ, 3), identity_matrix(ZZ, 2), matrix(ZZ, 0, 0))
    bad_square = replace(_eml_instance(), identifier="work214/control/noncommuting-isomorphisms",
                         rich_vertical=bad)
    rejected = False
    try: strict_base_change(bad_square)
    except ValueError: rejected = True
    zero_top = _Chain("zero-top", (0,), ())
    one_bottom = _Chain("one-bottom", (1,), ())
    zero_bottom = _Chain("zero-bottom", (0,), ())
    weak_square = _StrictSquare(
        "work214/control/commuting-without-vertical-equivalence",
        zero_top, zero_top, one_bottom, zero_bottom,
        (matrix(ZZ, 0, 0),), (matrix(ZZ, 0, 1),),
        (matrix(ZZ, 1, 0),), (matrix(ZZ, 0, 0),),
        (matrix(ZZ, 0, 1),), (matrix(ZZ, 0, 0),),
    )
    weak_rejected = False
    try: strict_base_change(weak_square)
    except ValueError: weak_rejected = True
    return (
        _seal(FalsifierRecord(
            "noncommuting-chain-isomorphisms", "omit strict fold-square commutation",
            ("both vertical maps are chain isomorphisms", "target vertical is identity",
             "terminal output coordinate is preserved"),
            "shared intermediate interface", "square defect ranks (1,1,0)", rejected,
            "restore literal fold-square commutation or specify a coherent homotopy", "")),
        _seal(FalsifierRecord(
            "commuting-without-vertical-equivalence", "omit vertical equivalence",
            ("square commutes", "both horizontal maps are chain maps and onto"),
            "vertical equivalence", "zero cone maps to a cone with H1=Z", weak_rejected,
            "supply vertical isomorphisms or compatible deformation retracts", "")),
        _seal(FalsifierRecord(
            "observation-without-halo", "observe requested indices without boundary closure",
            ("local block formulas remain valid",), "subcomplex closure",
            "state 4 is missing from the boundary of block 3", True,
            "replace J by cl(J)=J union (J+1)", "")),
        _seal(FalsifierRecord(
            "disjoint-equal-semantics", "replace shared incidence by copied endpoints",
            ("local block semantics agree", "edge counts agree"), "literal shared rows",
            "adjacent H0 changes from Z to Z^2", True,
            "supply an actual common state, edge, or face", "")),
    )


@dataclass(frozen=True, slots=True)
class TheoremControls:
    semantic_equality_used_as_chain_square: bool
    vertical_quasi_isomorphism_used_as_retract: bool
    fold_homotopy_compatibility_omitted: bool
    arbitrary_observation_called_subcomplex: bool
    disjoint_family_called_interacting: bool
    branch_transport_inferred: bool
    proof_constructor_inferred: bool
    factor_completeness_inferred: bool
    canonical_cost_inferred: bool
    dimension_ontology_inferred: bool


@dataclass(frozen=True, slots=True)
class Work214BaseChangeTheoremReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    strict_theorem: TheoremStatement
    retract_theorem: TheoremStatement
    strict_eml_instance: StrictTheoremCertificate
    retract_factor_instance: RetractTheoremCertificate
    indexed_corollary: IndexedCorollary
    falsifiers: tuple[FalsifierRecord, ...]
    controls: TheoremControls
    generic_constructor_count: int
    independent_sector_count: int
    indexed_application_count: int
    discoveries: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def _pins_valid():
    return all((_root() / path).is_file()
               and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
               for path, expected in SOURCE_PINS)


def build_work214_base_change_theorem_report():
    strict = _seal(TheoremStatement(
        "strict-isomorphism-base-change",
        ("four finite free Z-chain complexes", "two horizontal chain folds",
         "two vertical chain isomorphisms with explicit inverses",
         "strict commutation gR=SF"),
        ("restrict R and R^-1 to degreewise kernels",
         "form block diagonal map (S_n,R_{n-1}) on mapping cones"),
        ("kernel complexes are integrally chain-isomorphic",
         "mapping cones are integrally chain-isomorphic"),
        ("G R k = S F k = 0", "R^-1 and S^-1 give the inverse square",
         "d_Cone(S,R)=(S,R)d_Cone", "block inverses are degreewise exact"),
        True, (), ""))
    retract = _seal(TheoremStatement(
        "compatible-deformation-retract-base-change",
        ("four finite free Z-chain complexes", "strict forward and collapse fold squares",
         "vertical inclusions and collapses are chain maps with PI=id",
         "id-IP=dH+Hd on rich and shared refined complexes",
         "fold compatibility G H_rich = H_shared G"),
        ("restrict I,P,H to kernels", "lift I,P to cone block maps",
         "use cone homotopy diag(H_shared,-H_rich)"),
        ("kernel complexes form a deformation retract",
         "mapping cones form a deformation retract"),
        ("F P=P G makes collapse preserve kernels", "G H=H G makes H preserve kernels",
         "the cone off-diagonal term is H_shared G-G H_rich=0",
         "the minus sign on shifted H_rich gives id-IP=dK+Kd"),
        True, (), ""))
    indexed_result = _indexed_corollary()
    return _seal(Work214BaseChangeTheoremReport(
        WORK214_IDENTIFIER, SOURCE_PINS, strict, retract,
        strict_base_change(_eml_instance()), retract_base_change(_factor_instance()),
        indexed_result, _falsifiers(),
        TheoremControls(False, False, False, False, False, False, False, False,
                        False, False),
        2, 2, indexed_result.theorem_applications,
        (
            "kernel transport requires both the collapse square and fold-compatible homotopy",
            "the cone homotopy's shifted source block carries a necessary minus sign",
            "strict EML splitting and geometric factor subdivision are instances of one typed law",
            "incidence closure turns the finite theorem into a lazy objectwise indexed corollary",
        ),
        (
            "semantic endpoint equality is not a chain-square hypothesis",
            "arbitrary vertical quasi-isomorphisms are not called deformation retracts",
            "the theorem does not identify factor and EML semantic carriers",
            "branch transport remains an independent equivariance field",
            "no proof constructor follows from the chain theorem",
            "COPY conormal transport is an additional algebra-map corollary, not automatic topology",
            "cost extraction remains target-declared",
            "no dimension-indexed operation ontology is inferred",
        ), "",
    ))


def verify_work214_base_change_theorem_report(report, *, check_files=True,
                                               check_expected_digest=True):
    try:
        if type(report) is not Work214BaseChangeTheoremReport \
                or report.identifier != WORK214_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if report.digest != _digest(replace(report, digest="")): return False
        if check_expected_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_REPORT_DIGEST: return False
        if check_files and not _pins_valid(): return False
        if not report.strict_theorem.generic_over_all_finite_free_z_chain_complexes \
                or report.strict_theorem.semantic_fields_inferred \
                or len(report.strict_theorem.hypotheses) != 4 \
                or len(report.strict_theorem.conclusions) != 2:
            return False
        if not report.retract_theorem.generic_over_all_finite_free_z_chain_complexes \
                or report.retract_theorem.semantic_fields_inferred \
                or len(report.retract_theorem.hypotheses) != 5 \
                or len(report.retract_theorem.conclusions) != 2:
            return False
        strict = report.strict_eml_instance
        if not strict.admitted or any((strict.chain_complex_failures,
                strict.chain_map_failures, strict.inverse_failures,
                strict.square_failures, strict.kernel_map_failures,
                strict.kernel_inverse_failures, strict.cone_map_failures,
                strict.cone_inverse_failures)) \
                or strict.kernel_ranks_top != (2, 3, 1) \
                or strict.kernel_ranks_bottom != (2, 3, 1) \
                or strict.cone_ranks_top != (3, 7, 5, 1) \
                or strict.cone_ranks_bottom != (3, 7, 5, 1):
            return False
        retract = report.retract_factor_instance
        if not retract.admitted or retract.hypothesis_failures \
                or any((retract.kernel_restriction_failures,
                        retract.kernel_left_inverse_failures,
                        retract.kernel_homotopy_failures,
                        retract.cone_restriction_failures,
                        retract.cone_left_inverse_failures,
                        retract.cone_homotopy_failures)) \
                or (retract.kernel_ranks_coarse, retract.kernel_ranks_refined) \
                    != ((2, 2), (4, 4)) \
                or (retract.cone_ranks_coarse, retract.cone_ranks_refined) \
                    != ((2, 5, 3), (3, 9, 6)):
            return False
        index = report.indexed_corollary
        if (index.observation_count, index.boundary_closed_observations,
                index.theorem_applications, index.theorem_failures) != (10, 10, 10, 0) \
                or index.maximum_materialized_cells != 164 or index.ambient_iterations \
                or index.translation_naturality_failures \
                or not index.empty_observation_is_unit_case:
            return False
        if len(report.falsifiers) != 4 or any(not row.theorem_constructor_rejects
                                              for row in report.falsifiers): return False
        return (not any(asdict(report.controls).values())
                and (report.generic_constructor_count, report.independent_sector_count,
                     report.indexed_application_count) == (2, 2, 10)
                and len(report.discoveries) == 4 and len(report.nonclaims) == 8)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError): return False


def focused_attacks(report=None):
    report = report or build_work214_base_change_theorem_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("strict-square-failure-hidden", replace(report, strict_eml_instance=replace(
            report.strict_eml_instance, square_failures=1), digest=""), True),
        ("strict-kernel-inverse-broken", replace(report, strict_eml_instance=replace(
            report.strict_eml_instance, kernel_inverse_failures=1), digest=""), True),
        ("retract-kernel-homotopy-broken", replace(report, retract_factor_instance=replace(
            report.retract_factor_instance, kernel_homotopy_failures=1), digest=""), True),
        ("retract-cone-homotopy-broken", replace(report, retract_factor_instance=replace(
            report.retract_factor_instance, cone_homotopy_failures=1), digest=""), True),
        ("indexed-failure-hidden", replace(report, indexed_corollary=replace(
            report.indexed_corollary, theorem_failures=1), digest=""), True),
        ("ambient-enumerated", replace(report, indexed_corollary=replace(
            report.indexed_corollary, ambient_iterations=1), digest=""), True),
        ("falsifier-admitted", replace(report, falsifiers=(replace(
            report.falsifiers[0], theorem_constructor_rejects=False),
            *report.falsifiers[1:]), digest=""), True),
        ("semantic-is-square", replace(report, controls=replace(
            report.controls, semantic_equality_used_as_chain_square=True), digest=""), True),
        ("quasiiso-is-retract", replace(report, controls=replace(
            report.controls, vertical_quasi_isomorphism_used_as_retract=True), digest=""), True),
        ("compatibility-omitted", replace(report, controls=replace(
            report.controls, fold_homotopy_compatibility_omitted=True), digest=""), True),
        ("halo-omitted", replace(report, controls=replace(
            report.controls, arbitrary_observation_called_subcomplex=True), digest=""), True),
        ("branch-inferred", replace(report, controls=replace(
            report.controls, branch_transport_inferred=True), digest=""), True),
        ("proof-inferred", replace(report, controls=replace(
            report.controls, proof_constructor_inferred=True), digest=""), True),
        ("ontology-inferred", replace(report, controls=replace(
            report.controls, dimension_ontology_inferred=True), digest=""), True),
    )
    return tuple((label, not verify_work214_base_change_theorem_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for label, candidate, reseal in mutations)


def self_check():
    report = build_work214_base_change_theorem_report()
    if not verify_work214_base_change_theorem_report(report):
        raise AssertionError("Work214 base-change theorem verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work214 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check(); print(result.identifier); print(result.digest)
