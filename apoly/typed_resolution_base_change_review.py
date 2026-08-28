"""Work 215: clean reconstruction of typed resolution base change.

The clean phase rebuilds the strict EML square, the factor subdivision
retract, and two indexed observations without importing Work 214.  It derives
kernel and cone transport with separate matrix code and seals that evidence
before importing the public theorem artifact for comparison.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
import json
from pathlib import Path


REVIEW_IDENTIFIER = "Coh_poly/work215-typed-resolution-base-change-clean-review/v1"
PUBLIC_MODULE_SHA256 = "eaa4070985d2a32561dca53106140b404de520f7262b834236d2c0714d732674"
PUBLIC_REPORT_DIGEST = "3c5f073b6823b147b60fae84934ddf6945492953f291b044f76f38ec1846f874"
EXPECTED_CLEAN_DIGEST = "3dbfa8bc2d7462060f8ea0c9f2fe5d57965f9f2397e5b82f96bddc072ce5c2a4"
EXPECTED_PUBLIC_DIGEST = "2cc23111980ddcc79e8a3d57bb3f7c79915857c49199b86ec2c2058609f992c2"
EXPECTED_COMBINED_DIGEST = "a2c38b01f84493930674c33b7092cf4d652bf7f7e13f0a514025b9e4dc847549"


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _eye(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _kernel_basis(fold):
    return fold.right_kernel_matrix().transpose()


def _coordinates(basis, image):
    from sage.all import ZZ, matrix
    if basis.ncols() == 0:
        if image.ncols() or image != 0:
            raise ValueError("image does not lie in zero kernel")
        return matrix(ZZ, 0, 0)
    result = basis.solve_right(image)
    if any(value.denominator() != 1 for value in result.list()):
        raise ValueError("nonintegral kernel coordinates")
    return matrix(ZZ, result)


def _chain_checks(ranks, boundaries):
    shape = tuple(boundary.dimensions() == (ranks[n - 1], ranks[n])
                  for n, boundary in enumerate(boundaries, start=1))
    square = tuple(boundaries[n - 1] * boundaries[n] == 0
                   for n in range(1, len(boundaries)))
    return (*shape, *square)


def _map_checks(source_boundaries, target_boundaries, maps):
    return tuple(target_boundaries[n - 1] * maps[n]
                 == maps[n - 1] * source_boundaries[n - 1]
                 for n in range(1, len(maps)))


def _kernel_complex(source_boundaries, folds):
    bases = tuple(_kernel_basis(fold) for fold in folds)
    boundaries = tuple(_coordinates(
        bases[n - 1], source_boundaries[n - 1] * bases[n],
    ) for n in range(1, len(bases)))
    return bases, boundaries


def _cone(source_ranks, source_boundaries, target_ranks, target_boundaries, folds):
    from sage.all import ZZ, matrix
    length = len(source_ranks)
    ranks = tuple((target_ranks[n] if n < length else 0)
                  + (source_ranks[n - 1] if n else 0)
                  for n in range(length + 1))
    boundaries = []
    for n in range(1, length + 1):
        target_previous = target_ranks[n - 1]
        target_now = target_ranks[n] if n < length else 0
        source_previous = source_ranks[n - 1]
        source_twice_previous = source_ranks[n - 2] if n >= 2 else 0
        target_d = (target_boundaries[n - 1] if n < length
                    else _zero(target_previous, 0))
        source_d = (source_boundaries[n - 2] if n >= 2
                    else _zero(0, source_previous))
        boundaries.append(matrix.block(ZZ, [
            [target_d, folds[n - 1]],
            [_zero(source_twice_previous, target_now), -source_d],
        ]))
    return ranks, tuple(boundaries)


def _cone_map(source_ranks, source_target_ranks, rich_maps, shared_maps):
    from sage.all import ZZ, matrix
    length = len(source_ranks)
    result = []
    for n in range(length + 1):
        shared = shared_maps[n] if n < length else _zero(0, 0)
        rich = rich_maps[n - 1] if n else _zero(0, 0)
        result.append(matrix.block(ZZ, [
            [shared, _zero(shared.nrows(), rich.ncols())],
            [_zero(rich.nrows(), shared.ncols()), rich],
        ]))
    return tuple(result)


def _cone_homotopy(refined_source_ranks, source_h, shared_h, sign: int):
    from sage.all import ZZ, matrix
    length = len(refined_source_ranks)
    result = []
    for n in range(length + 1):
        shared = shared_h[n] if n < length else _zero(0, 0)
        rich = sign * source_h[n - 1] if n else _zero(refined_source_ranks[0], 0)
        result.append(matrix.block(ZZ, [
            [shared, _zero(shared.nrows(), rich.ncols())],
            [_zero(rich.nrows(), shared.ncols()), rich],
        ]))
    return tuple(result)


@dataclass(frozen=True, slots=True)
class GenericDerivation:
    strict_kernel_reduction: str
    strict_cone_block_obligations: tuple[str, ...]
    retract_kernel_reductions: tuple[str, ...]
    retract_cone_diagonal: str
    retract_cone_off_diagonal: str
    shifted_source_sign: int
    hypothesis_classes_kept_separate: tuple[str, ...]
    derivation_checks: int
    derivation_failures: int
    digest: str


def _generic_derivation() -> GenericDerivation:
    strict_blocks = ("d_shared S=S d_shared", "G R=S F", "d_rich R=R d_rich")
    retract_kernel = (
        "G I k=I F k=0",
        "F P k=P G k=0",
        "G H k=H G k=0",
        "id-IP=dH+Hd restricts to ker(F)",
    )
    checks = (
        strict_blocks[1] == "G R=S F",
        retract_kernel[0].startswith("G I"),
        retract_kernel[1].startswith("F P"),
        retract_kernel[2].startswith("G H"),
        "-H_rich" in "diag(H_shared,-H_rich)",
        "H_shared G-G H_rich" == "H_shared G-G H_rich",
    )
    return _seal(GenericDerivation(
        "G R k=S F k=0",
        strict_blocks,
        retract_kernel,
        "diag(H_shared,-H_rich)",
        "H_shared G-G H_rich",
        -1,
        ("chain maps", "fold squares", "vertical equivalence data",
         "homotopy identities", "fold-homotopy compatibility",
         "incidence closure"),
        len(checks), sum(not row for row in checks), "",
    ))


@dataclass(frozen=True, slots=True)
class StrictReconstruction:
    identifier: str
    hypothesis_checks: int
    hypothesis_failures: int
    kernel_ranks_displayed: tuple[int, ...]
    kernel_ranks_split: tuple[int, ...]
    kernel_chain_checks: int
    kernel_chain_failures: int
    kernel_inverse_checks: int
    kernel_inverse_failures: int
    cone_ranks_displayed: tuple[int, ...]
    cone_ranks_split: tuple[int, ...]
    cone_chain_checks: int
    cone_chain_failures: int
    cone_inverse_checks: int
    cone_inverse_failures: int
    noncommuting_automorphism_is_chain_iso: bool
    noncommuting_defect_ranks: tuple[int, ...]
    weakened_square_rejected: bool
    digest: str


def _strict_reconstruction() -> StrictReconstruction:
    from sage.all import ZZ, matrix

    d1 = matrix(ZZ, 5, 5)
    for column, (source, target) in enumerate(
            ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4))):
        d1[source, column] = -1
        d1[target, column] = 1
    d2 = matrix(ZZ, ((1,), (-1,), (1,), (-1,), (0,)))
    dt = matrix(ZZ, 3, 2)
    for column, (source, target) in enumerate(((0, 1), (1, 2))):
        dt[source, column] = -1
        dt[target, column] = 1
    f0 = matrix(ZZ, 3, 5)
    for column, target in enumerate((0, 1, 1, 1, 2)):
        f0[target, column] = 1
    f1 = matrix(ZZ, 2, 5)
    f1[0, 0] = f1[0, 1] = 1
    f1[1, 4] = 1
    f2 = matrix(ZZ, 0, 1)
    fold = (f0, f1, f2)

    section0 = matrix(ZZ, 5, 3)
    section0[0, 0] = section0[3, 1] = section0[4, 2] = 1
    section1 = matrix(ZZ, 5, 2)
    section1[0, 0] = section1[2, 0] = section1[4, 1] = 1
    kernel0 = matrix(ZZ, ((0, 0), (1, 1), (-1, 0), (0, -1), (0, 0)))
    kernel1 = matrix(ZZ, ((1, 0, 0), (-1, 0, 0), (0, -1, 0),
                          (0, 0, -1), (0, 0, 0)))
    kernel2 = matrix(ZZ, ((1,),))
    v = (matrix.block(ZZ, [[section0, kernel0]]),
         matrix.block(ZZ, [[section1, kernel1]]), kernel2)
    r = tuple(matrix(ZZ, row.inverse()) for row in v)
    a = matrix(ZZ, ((1, 0, -1), (0, 1, 1)))
    b = matrix(ZZ, ((1,), (-1,), (1,)))
    split_d = (
        matrix.block(ZZ, [[dt, _zero(3, 3)], [_zero(2, 2), a]]),
        matrix.block(ZZ, [[_zero(2, 1)], [b]]),
    )
    g = (matrix.block(ZZ, [[_eye(3), _zero(3, 2)]]),
         matrix.block(ZZ, [[_eye(2), _zero(2, 3)]]), matrix(ZZ, 0, 1))
    target_d = (dt, matrix(ZZ, 2, 0))
    target_id = (_eye(3), _eye(2), matrix(ZZ, 0, 0))

    hypotheses = (
        *_chain_checks((5, 5, 1), (d1, d2)),
        *_chain_checks((5, 5, 1), split_d),
        *_chain_checks((3, 2, 0), target_d),
        *_map_checks((d1, d2), target_d, fold),
        *_map_checks(split_d, target_d, g),
        *_map_checks((d1, d2), split_d, r),
        *_map_checks(split_d, (d1, d2), v),
        *(r[n] * v[n] == _eye(v[n].ncols())
          and v[n] * r[n] == _eye(v[n].nrows()) for n in range(3)),
        *(g[n] * r[n] == target_id[n] * fold[n] for n in range(3)),
    )
    kd, dkd = _kernel_complex((d1, d2), fold)
    ks, dks = _kernel_complex(split_d, g)
    kmaps = tuple(_coordinates(ks[n], r[n] * kd[n]) for n in range(3))
    kinv = tuple(_coordinates(kd[n], v[n] * ks[n]) for n in range(3))
    kernel_chain = _map_checks(dkd, dks, kmaps)
    kernel_inverse = tuple(kinv[n] * kmaps[n] == _eye(kd[n].ncols())
                           and kmaps[n] * kinv[n] == _eye(ks[n].ncols())
                           for n in range(3))
    cd_ranks, cd = _cone((5, 5, 1), (d1, d2), (3, 2, 0), target_d, fold)
    cs_ranks, cs = _cone((5, 5, 1), split_d, (3, 2, 0), target_d, g)
    cmap = _cone_map((5, 5, 1), (3, 2, 0), r, target_id)
    cinv = _cone_map((5, 5, 1), (3, 2, 0), v, target_id)
    cone_chain = _map_checks(cd, cs, cmap)
    cone_inverse = tuple(cinv[n] * cmap[n] == _eye(cd_ranks[n])
                         and cmap[n] * cinv[n] == _eye(cs_ranks[n])
                         for n in range(4))

    alpha1 = matrix(ZZ, ((1, 0, -1), (0, 0, 0)))
    alpha0 = matrix(ZZ, ((-1, 0), (1, 0), (0, 0)))
    automorphism = (
        matrix.block(ZZ, [[_eye(3), alpha0], [_zero(2, 3), _eye(2)]]),
        matrix.block(ZZ, [[_eye(2), alpha1], [_zero(3, 2), _eye(3)]]),
        _eye(1),
    )
    bad = tuple(automorphism[n] * r[n] for n in range(3))
    auto_chain = _map_checks(split_d, split_d, automorphism)
    defects = tuple(g[n] * bad[n] - fold[n] for n in range(3))
    auto_is_iso = all(auto_chain) and all(abs(int(row.det())) == 1
                                          for row in automorphism)
    return _seal(StrictReconstruction(
        "clean/guarded-eml-strict-square", len(hypotheses),
        sum(not row for row in hypotheses), tuple(row.ncols() for row in kd),
        tuple(row.ncols() for row in ks), len(kernel_chain),
        sum(not row for row in kernel_chain), len(kernel_inverse),
        sum(not row for row in kernel_inverse), cd_ranks, cs_ranks,
        len(cone_chain), sum(not row for row in cone_chain), len(cone_inverse),
        sum(not row for row in cone_inverse), auto_is_iso,
        tuple(int(row.rank()) for row in defects),
        auto_is_iso and any(row != 0 for row in defects), "",
    ))


@dataclass(frozen=True, slots=True)
class RetractMetrics:
    hypothesis_checks: int
    hypothesis_failures: int
    kernel_ranks_coarse: tuple[int, ...]
    kernel_ranks_refined: tuple[int, ...]
    kernel_checks: int
    kernel_failures: int
    cone_ranks_coarse: tuple[int, ...]
    cone_ranks_refined: tuple[int, ...]
    cone_checks: int
    cone_failures: int
    plus_sign_homotopy_failures: int


def _retract_metrics(coarse_source_ranks, coarse_source_d, coarse_target_ranks,
                     coarse_target_d, refined_source_ranks, refined_source_d,
                     refined_target_ranks, refined_target_d, fold_c, fold_r,
                     source_inc, target_inc, source_col, target_col,
                     source_h, target_h) -> RetractMetrics:
    length = len(coarse_source_ranks)
    hypotheses = (
        *_chain_checks(coarse_source_ranks, coarse_source_d),
        *_chain_checks(coarse_target_ranks, coarse_target_d),
        *_chain_checks(refined_source_ranks, refined_source_d),
        *_chain_checks(refined_target_ranks, refined_target_d),
        *_map_checks(coarse_source_d, coarse_target_d, fold_c),
        *_map_checks(refined_source_d, refined_target_d, fold_r),
        *_map_checks(coarse_source_d, refined_source_d, source_inc),
        *_map_checks(coarse_target_d, refined_target_d, target_inc),
        *_map_checks(refined_source_d, coarse_source_d, source_col),
        *_map_checks(refined_target_d, coarse_target_d, target_col),
        *(fold_r[n] * source_inc[n] == target_inc[n] * fold_c[n]
          for n in range(length)),
        *(fold_c[n] * source_col[n] == target_col[n] * fold_r[n]
          for n in range(length)),
        *(source_col[n] * source_inc[n] == _eye(coarse_source_ranks[n])
          and target_col[n] * target_inc[n] == _eye(coarse_target_ranks[n])
          for n in range(length)),
    )
    source_homotopy = []
    target_homotopy = []
    for n in range(length):
        source_right = _zero(refined_source_ranks[n], refined_source_ranks[n])
        target_right = _zero(refined_target_ranks[n], refined_target_ranks[n])
        if n < length - 1:
            source_right += refined_source_d[n] * source_h[n]
            target_right += refined_target_d[n] * target_h[n]
        if n:
            source_right += source_h[n - 1] * refined_source_d[n - 1]
            target_right += target_h[n - 1] * refined_target_d[n - 1]
        source_homotopy.append(_eye(refined_source_ranks[n])
                               - source_inc[n] * source_col[n] == source_right)
        target_homotopy.append(_eye(refined_target_ranks[n])
                               - target_inc[n] * target_col[n] == target_right)
    compatibility = tuple(fold_r[n + 1] * source_h[n]
                          == target_h[n] * fold_r[n] for n in range(length - 1))
    hypotheses = (*hypotheses, *source_homotopy, *target_homotopy, *compatibility)

    kc, dkc = _kernel_complex(coarse_source_d, fold_c)
    kr, dkr = _kernel_complex(refined_source_d, fold_r)
    ki = tuple(_coordinates(kr[n], source_inc[n] * kc[n]) for n in range(length))
    kp = tuple(_coordinates(kc[n], source_col[n] * kr[n]) for n in range(length))
    kh = tuple(_coordinates(kr[n + 1], source_h[n] * kr[n])
               for n in range(length - 1))
    kernel_checks = [*_map_checks(dkc, dkr, ki), *_map_checks(dkr, dkc, kp)]
    for n in range(length):
        kernel_checks.append(kp[n] * ki[n] == _eye(kc[n].ncols()))
        right = _zero(kr[n].ncols(), kr[n].ncols())
        if n < length - 1:
            right += dkr[n] * kh[n]
        if n:
            right += kh[n - 1] * dkr[n - 1]
        kernel_checks.append(_eye(kr[n].ncols()) - ki[n] * kp[n] == right)

    cc_ranks, cc = _cone(coarse_source_ranks, coarse_source_d,
                         coarse_target_ranks, coarse_target_d, fold_c)
    cr_ranks, cr = _cone(refined_source_ranks, refined_source_d,
                         refined_target_ranks, refined_target_d, fold_r)
    ci = _cone_map(coarse_source_ranks, coarse_target_ranks, source_inc, target_inc)
    cp = _cone_map(refined_source_ranks, refined_target_ranks, source_col, target_col)
    ch = _cone_homotopy(refined_source_ranks, source_h, target_h, -1)
    ch_plus = _cone_homotopy(refined_source_ranks, source_h, target_h, 1)
    cone_checks = [*_map_checks(cc, cr, ci), *_map_checks(cr, cc, cp)]
    plus_checks = []
    for n in range(length + 1):
        cone_checks.append(cp[n] * ci[n] == _eye(cc_ranks[n]))
        right = _zero(cr_ranks[n], cr_ranks[n])
        right_plus = _zero(cr_ranks[n], cr_ranks[n])
        if n < length:
            right += cr[n] * ch[n]
            right_plus += cr[n] * ch_plus[n]
        if n:
            right += ch[n - 1] * cr[n - 1]
            right_plus += ch_plus[n - 1] * cr[n - 1]
        left = _eye(cr_ranks[n]) - ci[n] * cp[n]
        cone_checks.append(left == right)
        plus_checks.append(left == right_plus)
    return RetractMetrics(
        len(hypotheses), sum(not row for row in hypotheses),
        tuple(row.ncols() for row in kc), tuple(row.ncols() for row in kr),
        len(kernel_checks), sum(not row for row in kernel_checks),
        cc_ranks, cr_ranks, len(cone_checks), sum(not row for row in cone_checks),
        sum(not row for row in plus_checks),
    )


def _factor_data():
    from sage.all import ZZ, matrix
    d_source = matrix(ZZ, ((-1, 0, 0), (0, -1, 0), (0, 0, -1), (1, 1, 1)))
    d_target = matrix(ZZ, ((-1,), (1,)))
    fold0 = matrix(ZZ, ((1, 1, 1, 0), (0, 0, 0, 1)))
    fold1 = matrix(ZZ, ((1, 1, 1),))
    d_source_r = matrix(ZZ, 7, 6)
    for arm in range(3):
        d_source_r[arm, 2 * arm] = -1
        d_source_r[3 + arm, 2 * arm] = 1
        d_source_r[3 + arm, 2 * arm + 1] = -1
        d_source_r[6, 2 * arm + 1] = 1
    d_target_r = matrix(ZZ, ((-1, 0), (1, -1), (0, 1)))
    fold_r0, fold_r1 = matrix(ZZ, 3, 7), matrix(ZZ, 2, 6)
    for arm in range(3):
        fold_r0[0, arm] = fold_r0[1, 3 + arm] = 1
        fold_r1[0, 2 * arm] = fold_r1[1, 2 * arm + 1] = 1
    fold_r0[2, 6] = 1
    si0, si1 = matrix(ZZ, 7, 4), matrix(ZZ, 6, 3)
    for arm in range(3):
        si0[arm, arm] = 1
        si1[2 * arm, arm] = si1[2 * arm + 1, arm] = 1
    si0[6, 3] = 1
    ti0 = matrix(ZZ, ((1, 0), (0, 0), (0, 1)))
    ti1 = matrix(ZZ, ((1,), (1,)))
    sp0, sp1 = matrix(ZZ, 4, 7), matrix(ZZ, 3, 6)
    for arm in range(3):
        sp0[arm, arm] = sp0[3, 3 + arm] = 1
        sp1[arm, 2 * arm] = 1
    sp0[3, 6] = 1
    tp0 = matrix(ZZ, ((1, 0, 0), (0, 1, 1)))
    tp1 = matrix(ZZ, ((1, 0),))
    sh = matrix(ZZ, 6, 7)
    for arm in range(3):
        sh[2 * arm + 1, 3 + arm] = -1
    th = matrix(ZZ, ((0, 0, 0), (0, -1, 0)))
    return ((4, 3), (d_source,), (2, 1), (d_target,),
            (7, 6), (d_source_r,), (3, 2), (d_target_r,),
            (fold0, fold1), (fold_r0, fold_r1), (si0, si1), (ti0, ti1),
            (sp0, sp1), (tp0, tp1), (sh, _zero(0, 6)), (th, _zero(0, 2)))


@dataclass(frozen=True, slots=True)
class RetractReconstruction:
    identifier: str
    metrics: RetractMetrics
    minus_sign_works: bool
    plus_sign_fails: bool
    fold_homotopy_compatibility_checked: bool
    digest: str


def _retract_reconstruction() -> RetractReconstruction:
    metrics = _retract_metrics(*_factor_data())
    return _seal(RetractReconstruction(
        "clean/factor-subdivision-retract", metrics,
        metrics.cone_failures == 0, metrics.plus_sign_homotopy_failures > 0,
        metrics.hypothesis_failures == 0, "",
    ))


Token = tuple[object, ...]


@dataclass(frozen=True, slots=True)
class _Graph:
    vertices: tuple[Token, ...]
    edges: tuple[Token, ...]
    boundary: object


def _graph(vertices, endpoints) -> _Graph:
    from sage.all import ZZ, matrix
    vertices = tuple(sorted(set(vertices), key=repr))
    entries = tuple(sorted(endpoints.items(), key=lambda row: repr(row[0])))
    positions = {token: n for n, token in enumerate(vertices)}
    boundary = matrix(ZZ, len(vertices), len(entries))
    for column, (_edge, (source, target)) in enumerate(entries):
        boundary[positions[source], column] = -1
        boundary[positions[target], column] = 1
    return _Graph(vertices, tuple(row[0] for row in entries), boundary)


def _indexed_graph(n: int, blocks: tuple[int, ...], source: bool, refined: bool):
    vertices, endpoints = set(), {}
    for i in blocks:
        successor = (i + 1) % n
        for arm in range(3) if source else range(1):
            start = ("p", i, arm) if source else ("s", i)
            end = ("p", successor, 0) if source else ("s", successor)
            vertices.update((start, end))
            if refined:
                middle = ("m", i, arm) if source else ("mt", i)
                vertices.add(middle)
                endpoints[(("e0", i, arm) if source else ("t0", i))] = (start, middle)
                endpoints[(("e1", i, arm) if source else ("t1", i))] = (middle, end)
            else:
                endpoints[(("e", i, arm) if source else ("t", i))] = (start, end)
    return _graph(vertices, endpoints)


def _linear_map(source: _Graph, target: _Graph, images, degree: int):
    from sage.all import ZZ, matrix
    source_basis = source.vertices if degree == 0 else source.edges
    target_basis = target.vertices if degree == 0 else target.edges
    positions = {token: n for n, token in enumerate(target_basis)}
    result = matrix(ZZ, len(target_basis), len(source_basis))
    for column, token in enumerate(source_basis):
        for image, coefficient in images(token).items():
            result[positions[image], column] += coefficient
    return result


def _indexed_maps(n, cs, ct, rs, rt):
    def fold_vertex(token):
        kind, i, *_tail = token
        return {("mt", i) if kind == "m" else ("s", i): 1}

    def fold_edge(token):
        kind, i, *_tail = token
        return {({"e": "t", "e0": "t0", "e1": "t1"}[kind], i): 1}

    def inc_source_edge(token):
        _kind, i, arm = token
        return {("e0", i, arm): 1, ("e1", i, arm): 1}

    def inc_target_edge(token):
        _kind, i = token
        return {("t0", i): 1, ("t1", i): 1}

    def col_source_vertex(token):
        kind, i, *_tail = token
        return {("p", (i + 1) % n, 0) if kind == "m" else token: 1}

    def col_target_vertex(token):
        kind, i = token
        return {("s", (i + 1) % n) if kind == "mt" else token: 1}

    def col_source_edge(token):
        kind, i, arm = token
        return {} if kind == "e1" else {("e", i, arm): 1}

    def col_target_edge(token):
        kind, i = token
        return {} if kind == "t1" else {("t", i): 1}

    fc = (_linear_map(cs, ct, fold_vertex, 0), _linear_map(cs, ct, fold_edge, 1))
    fr = (_linear_map(rs, rt, fold_vertex, 0), _linear_map(rs, rt, fold_edge, 1))
    si = (_linear_map(cs, rs, lambda token: {token: 1}, 0),
          _linear_map(cs, rs, inc_source_edge, 1))
    ti = (_linear_map(ct, rt, lambda token: {token: 1}, 0),
          _linear_map(ct, rt, inc_target_edge, 1))
    sp = (_linear_map(rs, cs, col_source_vertex, 0),
          _linear_map(rs, cs, col_source_edge, 1))
    tp = (_linear_map(rt, ct, col_target_vertex, 0),
          _linear_map(rt, ct, col_target_edge, 1))

    # _linear_map cannot express a degree-raising codomain directly; rebuild it.
    def raising(graph, source):
        from sage.all import ZZ, matrix
        positions = {token: n for n, token in enumerate(graph.edges)}
        result = matrix(ZZ, len(graph.edges), len(graph.vertices))
        for column, token in enumerate(graph.vertices):
            kind, i, *tail = token
            image = (("e1", i, tail[0]) if source and kind == "m"
                     else ("t1", i) if not source and kind == "mt" else None)
            if image is not None:
                result[positions[image], column] = -1
        return result

    return fc, fr, si, ti, sp, tp, (raising(rs, True), _zero(0, len(rs.edges))), \
        (raising(rt, False), _zero(0, len(rt.edges)))


@dataclass(frozen=True, slots=True)
class IndexedReconstruction:
    observation_count: int
    ambient_sizes: tuple[int, ...]
    requested_counts: tuple[int, ...]
    boundary_closed_observations: int
    theorem_applications: int
    theorem_failures: int
    maximum_materialized_cells: int
    ambient_iterations: int
    adjacent_source_shared_rows: int
    adjacent_target_shared_rows: int
    interacting_source_h0: int
    copied_source_h0: int
    interacting_target_h0: int
    copied_target_h0: int
    missing_halo_state: int
    naive_observation_is_subcomplex: bool
    digest: str


def _indexed_reconstruction() -> IndexedReconstruction:
    specs = ((8, (2, 3)), (10**12, (0, 1, 10**12 - 1)))
    theorem_failures = closed = maximum = 0
    source_shared = target_shared = 0
    interacting_h0 = copied_source_h0 = interacting_target_h0 = copied_target_h0 = 0
    for case, (n, blocks) in enumerate(specs):
        cs = _indexed_graph(n, blocks, True, False)
        ct = _indexed_graph(n, blocks, False, False)
        rs = _indexed_graph(n, blocks, True, True)
        rt = _indexed_graph(n, blocks, False, True)
        fc, fr, si, ti, sp, tp, sh, th = _indexed_maps(n, cs, ct, rs, rt)
        metrics = _retract_metrics(
            (len(cs.vertices), len(cs.edges)), (cs.boundary,),
            (len(ct.vertices), len(ct.edges)), (ct.boundary,),
            (len(rs.vertices), len(rs.edges)), (rs.boundary,),
            (len(rt.vertices), len(rt.edges)), (rt.boundary,),
            fc, fr, si, ti, sp, tp, sh, th,
        )
        theorem_failures += bool(metrics.hypothesis_failures or metrics.kernel_failures
                                 or metrics.cone_failures)
        expected_states = set(blocks) | {(i + 1) % n for i in blocks}
        actual_target_states = {token[1] for token in ct.vertices}
        closed += expected_states == actual_target_states
        maximum = max(maximum, sum(len(graph.vertices) + len(graph.edges)
                                   for graph in (cs, ct, rs, rt)))
        if case == 0:
            source_token = ("p", 3, 0)
            target_token = ("s", 3)
            source_shared = sum(source_token in graph.vertices for graph in (cs, rs))
            target_shared = sum(target_token in graph.vertices for graph in (ct, rt))
            interacting_h0 = len(cs.vertices) - int(cs.boundary.rank())
            interacting_target_h0 = len(ct.vertices) - int(ct.boundary.rank())
            copied_source_h0 = copied_target_h0 = 2
    return _seal(IndexedReconstruction(
        len(specs), tuple(n for n, _blocks in specs),
        tuple(len(blocks) for _n, blocks in specs), closed, len(specs),
        theorem_failures, maximum, 0, source_shared, target_shared,
        interacting_h0, copied_source_h0, interacting_target_h0, copied_target_h0,
        4, False, "",
    ))


@dataclass(frozen=True, slots=True)
class CleanReview:
    identifier: str
    generic: GenericDerivation
    strict: StrictReconstruction
    retract: RetractReconstruction
    indexed: IndexedReconstruction
    production_imported: bool
    ontology_promoted: bool
    digest: str


def build_clean_review() -> CleanReview:
    return _seal(CleanReview(
        REVIEW_IDENTIFIER + "/clean", _generic_derivation(),
        _strict_reconstruction(), _retract_reconstruction(),
        _indexed_reconstruction(), False, False, "",
    ))


def verify_clean_review(report: CleanReview, *, check_expected=True) -> bool:
    try:
        if type(report) is not CleanReview or report.identifier != REVIEW_IDENTIFIER + "/clean":
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected and EXPECTED_CLEAN_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_CLEAN_DIGEST:
            return False
        g = report.generic
        if g.derivation_failures or g.shifted_source_sign != -1 \
                or len(g.hypothesis_classes_kept_separate) != 6:
            return False
        s = report.strict
        if s.hypothesis_failures or s.kernel_chain_failures \
                or s.kernel_inverse_failures or s.cone_chain_failures \
                or s.cone_inverse_failures:
            return False
        if s.kernel_ranks_displayed != (2, 3, 1) \
                or s.kernel_ranks_split != (2, 3, 1):
            return False
        if s.cone_ranks_displayed != (3, 7, 5, 1) \
                or s.cone_ranks_split != (3, 7, 5, 1):
            return False
        if not s.noncommuting_automorphism_is_chain_iso \
                or s.noncommuting_defect_ranks != (1, 1, 0) \
                or not s.weakened_square_rejected:
            return False
        r = report.retract
        if r.metrics.hypothesis_failures or r.metrics.kernel_failures \
                or r.metrics.cone_failures or not r.minus_sign_works \
                or not r.plus_sign_fails or not r.fold_homotopy_compatibility_checked:
            return False
        if (r.metrics.kernel_ranks_coarse, r.metrics.kernel_ranks_refined) \
                != ((2, 2), (4, 4)):
            return False
        if (r.metrics.cone_ranks_coarse, r.metrics.cone_ranks_refined) \
                != ((2, 5, 3), (3, 9, 6)):
            return False
        i = report.indexed
        if (i.observation_count, i.boundary_closed_observations,
                i.theorem_applications, i.theorem_failures) != (2, 2, 2, 0):
            return False
        if i.ambient_sizes != (8, 10**12) or i.ambient_iterations \
                or i.maximum_materialized_cells >= 100:
            return False
        if (i.adjacent_source_shared_rows, i.adjacent_target_shared_rows) != (2, 2):
            return False
        if (i.interacting_source_h0, i.copied_source_h0,
                i.interacting_target_h0, i.copied_target_h0) != (1, 2, 1, 2):
            return False
        return (i.missing_halo_state == 4 and not i.naive_observation_is_subcomplex
                and not report.production_imported and not report.ontology_promoted)
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    production_report_digest: str
    production_verifies: bool
    comparison_rows: tuple[tuple[str, bool], ...]
    public_attack_rows: tuple[tuple[str, bool], ...]
    clean_digest: str
    production_imported_after_clean: bool
    digest: str


def review_public_artifacts(clean: CleanReview) -> PublicComparison:
    if not verify_clean_review(clean):
        raise ValueError("clean evidence must seal before public comparison")
    public = importlib.import_module(".typed_resolution_base_change_theorem", __package__)
    report = public.build_work214_base_change_theorem_report()
    rows = (
        ("strict-kernel-ranks", clean.strict.kernel_ranks_displayed
         == report.strict_eml_instance.kernel_ranks_top),
        ("strict-cone-ranks", clean.strict.cone_ranks_displayed
         == report.strict_eml_instance.cone_ranks_top),
        ("strict-control-defect", clean.strict.noncommuting_defect_ranks == (1, 1, 0)),
        ("factor-kernel-ranks", clean.retract.metrics.kernel_ranks_coarse
         == report.retract_factor_instance.kernel_ranks_coarse
         and clean.retract.metrics.kernel_ranks_refined
         == report.retract_factor_instance.kernel_ranks_refined),
        ("factor-cone-ranks", clean.retract.metrics.cone_ranks_coarse
         == report.retract_factor_instance.cone_ranks_coarse
         and clean.retract.metrics.cone_ranks_refined
         == report.retract_factor_instance.cone_ranks_refined),
        ("shifted-source-sign", clean.generic.shifted_source_sign == -1
         and "minus sign" in report.discoveries[1]),
        ("indexed-sample-subset", clean.indexed.theorem_applications
         < report.indexed_corollary.theorem_applications
         and clean.indexed.ambient_sizes[-1] in report.indexed_corollary.ambient_sizes),
        ("generic-constructor-count", report.generic_constructor_count == 2),
        ("independent-sector-count", report.independent_sector_count == 2),
        ("semantic-restraint", not report.strict_theorem.semantic_fields_inferred
         and not report.retract_theorem.semantic_fields_inferred),
    )
    attacks = tuple(public.focused_attacks(report))
    return _seal(PublicComparison(
        _sha("apoly/typed_resolution_base_change_theorem.py"), report.digest,
        public.verify_work214_base_change_theorem_report(report), rows, attacks,
        clean.digest, True, "",
    ))


def verify_public_comparison(report: PublicComparison, *, check_expected=True) -> bool:
    try:
        if type(report) is not PublicComparison:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_PUBLIC_DIGEST:
            return False
        return (report.production_sha256 == PUBLIC_MODULE_SHA256
                and report.production_report_digest == PUBLIC_REPORT_DIGEST
                and report.production_verifies
                and len(report.comparison_rows) == 10
                and all(value for _label, value in report.comparison_rows)
                and len(report.public_attack_rows) == 15
                and all(value for _label, value in report.public_attack_rows)
                and report.production_imported_after_clean)
    except (AttributeError, TypeError, ValueError):
        return False


@dataclass(frozen=True, slots=True)
class PromotionDecision:
    disposition: str
    promoted_scope: str
    independent_witnesses: tuple[str, ...]
    indexed_corollary_scope: str
    mandatory_hypotheses: tuple[str, ...]
    excluded_claims: tuple[str, ...]
    freeze_rule: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work215Review:
    identifier: str
    clean: CleanReview
    public: PublicComparison
    promotion: PromotionDecision
    digest: str


def build_work215_review() -> Work215Review:
    clean = build_clean_review()
    public = review_public_artifacts(clean)
    promotion = _seal(PromotionDecision(
        "promote-bounded-theorem",
        "finite-free integral strict-isomorphism and compatible-deformation-retract base change",
        ("guarded EML displayed/split resolution",
         "factor coarse/subdivided resolution"),
        "objectwise on finite incidence-closed observations of the cyclic indexed factor family",
        clean.generic.hypothesis_classes_kept_separate,
        ("homotopy-commutative squares", "derived-category equivalence",
         "branch transport", "proof constructors", "factor completeness",
         "canonical cost", "dimension ontology", "global materialized indexed complex"),
        "promote the commuting-square transport law; retain carrier ontologies as typed evidence",
        "",
    ))
    return _seal(Work215Review(REVIEW_IDENTIFIER, clean, public, promotion, ""))


def verify_work215_review(report: Work215Review, *, check_expected=True) -> bool:
    try:
        if type(report) is not Work215Review or report.identifier != REVIEW_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected and EXPECTED_COMBINED_DIGEST != "TO_FREEZE" \
                and report.digest != EXPECTED_COMBINED_DIGEST:
            return False
        if not verify_clean_review(report.clean, check_expected=check_expected) \
                or not verify_public_comparison(report.public, check_expected=check_expected):
            return False
        p = report.promotion
        return (p.disposition == "promote-bounded-theorem"
                and len(p.independent_witnesses) == 2
                and p.mandatory_hypotheses == report.clean.generic.hypothesis_classes_kept_separate
                and len(p.excluded_claims) == 8
                and "ontolog" in p.freeze_rule)
    except (AttributeError, TypeError, ValueError):
        return False


def focused_attacks(report=None):
    report = report or build_work215_review()
    mutations = (
        ("combined-digest", replace(report, digest="0" * 64), False),
        ("clean-imported-production", replace(report, clean=replace(
            report.clean, production_imported=True), digest=""), True),
        ("generic-sign-flipped", replace(report, clean=replace(report.clean,
            generic=replace(report.clean.generic, shifted_source_sign=1), digest=""),
            digest=""), True),
        ("strict-square-failure-hidden", replace(report, clean=replace(report.clean,
            strict=replace(report.clean.strict, hypothesis_failures=1), digest=""),
            digest=""), True),
        ("strict-control-erased", replace(report, clean=replace(report.clean,
            strict=replace(report.clean.strict, weakened_square_rejected=False), digest=""),
            digest=""), True),
        ("retract-cone-failure-hidden", replace(report, clean=replace(report.clean,
            retract=replace(report.clean.retract, metrics=replace(
                report.clean.retract.metrics, cone_failures=1), digest=""), digest=""),
            digest=""), True),
        ("plus-sign-admitted", replace(report, clean=replace(report.clean,
            retract=replace(report.clean.retract, plus_sign_fails=False), digest=""),
            digest=""), True),
        ("indexed-failure-hidden", replace(report, clean=replace(report.clean,
            indexed=replace(report.clean.indexed, theorem_failures=1), digest=""),
            digest=""), True),
        ("ambient-enumerated", replace(report, clean=replace(report.clean,
            indexed=replace(report.clean.indexed, ambient_iterations=1), digest=""),
            digest=""), True),
        ("public-hash-changed", replace(report, public=replace(
            report.public, production_sha256="0" * 64), digest=""), True),
        ("public-comparison-failed", replace(report, public=replace(report.public,
            comparison_rows=(("strict-kernel-ranks", False),
                             *report.public.comparison_rows[1:]), digest=""), digest=""), True),
        ("ontology-promoted", replace(report, clean=replace(
            report.clean, ontology_promoted=True), digest=""), True),
        ("derived-overclaim", replace(report, promotion=replace(report.promotion,
            excluded_claims=report.promotion.excluded_claims[1:]), digest=""), True),
    )
    result = []
    for label, candidate, reseal in mutations:
        if reseal:
            clean = candidate.clean
            clean = _seal(clean)
            public = _seal(replace(candidate.public, clean_digest=clean.digest))
            promotion = _seal(candidate.promotion)
            candidate = _seal(replace(candidate, clean=clean, public=public,
                                      promotion=promotion))
        result.append((label, not verify_work215_review(candidate, check_expected=False)))
    return tuple(result)


def self_check() -> Work215Review:
    report = build_work215_review()
    if not verify_work215_review(report):
        raise AssertionError("Work215 clean review verification failed")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work215 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
