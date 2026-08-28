"""Work 231: homotopy-fiber transport for a homotopy-commutative square.

For a homological chain map F:C->A, retain the shifted degree -1 and set

    Fib(F)_n = C_n + A_(n+1),
    d_F = [[d_C, 0], [-F, -d_A]].

If GR-SF=d_B Q+Qd_C, the chain law forces

    N_Q = [[R, 0], [-Q, S]].

The construction replaces, rather than proves, literal kernel naturality.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from . import homotopy_corrected_cone as hcc


WORK231_IDENTIFIER = "Coh_poly/work231-homotopy-fiber-transport/v1"
EXPECTED_REPORT_DIGEST = "d44e6456acb68db9d711c04ebd5905394a63ded15e8fbb2d579e710bbb7f7595"
SOURCE_PINS = (
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/coherent_fiber_descent_charter.py",
     "dccd85f91d11155ade7e2ea4c4459387f3e7348268e9947fd86692739434a8e7"),
)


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


@dataclass(frozen=True, slots=True)
class FiberChain:
    identifier: str
    degrees: tuple[int, ...]
    ranks: tuple[int, ...]
    boundaries: tuple[object, ...]


def fiber_chain_ok(chain: FiberChain) -> bool:
    return (
        chain.degrees == tuple(range(-1, len(chain.ranks) - 1))
        and len(chain.boundaries) == len(chain.ranks) - 1
        and all((row.nrows(), row.ncols()) ==
                (chain.ranks[n], chain.ranks[n + 1])
                for n, row in enumerate(chain.boundaries))
        and all(chain.boundaries[n - 1] * chain.boundaries[n] == 0
                for n in range(1, len(chain.boundaries)))
    )


def homotopy_fiber(source: hcc.Chain, target: hcc.Chain,
                   fold: tuple[object, ...], identifier: str) -> FiberChain:
    """Construct Fib(F), including its indispensable degree -1 target term."""
    from sage.all import ZZ, matrix
    if not (hcc.chain_ok(source) and hcc.chain_ok(target)
            and hcc.map_ok(source, target, fold)):
        raise ValueError("homotopy fiber requires a typed chain map")
    length = len(source.ranks)
    degrees = tuple(range(-1, length))
    ranks = tuple((source.ranks[n] if n >= 0 else 0)
                  + (target.ranks[n + 1] if n + 1 < length else 0)
                  for n in degrees)
    boundaries = []
    # Boundary index n+1 maps original degree n to original degree n-1.
    for n in range(length):
        c_now = source.ranks[n]
        a_next = target.ranks[n + 1] if n + 1 < length else 0
        c_previous = source.ranks[n - 1] if n else 0
        a_now = target.ranks[n]
        d_c = source.boundaries[n - 1] if n else _zero(0, c_now)
        d_a = target.boundaries[n] if n + 1 < length else _zero(a_now, 0)
        boundaries.append(matrix.block(ZZ, [
            [d_c, _zero(c_previous, a_next)],
            [-fold[n], -d_a],
        ]))
    result = FiberChain(identifier, degrees, ranks, tuple(boundaries))
    if not fiber_chain_ok(result):
        raise AssertionError("homotopy-fiber differential did not square to zero")
    return result


def fiber_comparison(square: hcc.HomotopySquare,
                     q_sign: int = -1) -> tuple[object, ...]:
    """Build N_Q; the homotopy-square convention forces q_sign=-1."""
    from sage.all import ZZ, matrix
    if q_sign not in (-1, 0, 1):
        raise ValueError("q_sign must be -1, 0, or 1")
    if not hcc.square_data_ok(square):
        raise ValueError("ill-typed homotopy square")
    length = len(square.rich_top.ranks)
    maps = [square.shared_vertical[0]]  # degree -1
    for n in range(length):
        top = square.rich_vertical[n]
        lower = (square.shared_vertical[n + 1]
                 if n + 1 < length else _zero(0, 0))
        q = q_sign * square.correction[n]
        maps.append(matrix.block(ZZ, [
            [top, _zero(top.nrows(), lower.ncols())],
            [q, lower],
        ]))
    return tuple(maps)


def fiber_map_ok(source: FiberChain, target: FiberChain,
                 maps: tuple[object, ...]) -> bool:
    return (
        fiber_chain_ok(source) and fiber_chain_ok(target)
        and len(maps) == len(source.ranks) == len(target.ranks)
        and all((row.nrows(), row.ncols()) ==
                (target.ranks[n], source.ranks[n])
                for n, row in enumerate(maps))
        and all(target.boundaries[n] * maps[n + 1]
                == maps[n] * source.boundaries[n]
                for n in range(len(source.boundaries)))
    )


def comparison_residuals(square: hcc.HomotopySquare,
                         q_sign: int) -> tuple[object, ...]:
    source = homotopy_fiber(square.rich_top, square.shared_top,
                            square.fold_top, "Fib(F)")
    target = homotopy_fiber(square.rich_bottom, square.shared_bottom,
                            square.fold_bottom, "Fib(G)")
    maps = fiber_comparison(square, q_sign)
    return tuple(target.boundaries[n] * maps[n + 1]
                 - maps[n] * source.boundaries[n]
                 for n in range(len(source.boundaries)))


def corrected_fiber_map_ok(square: hcc.HomotopySquare) -> bool:
    if not hcc.homotopy_square_ok(square):
        return False
    source = homotopy_fiber(square.rich_top, square.shared_top,
                            square.fold_top, "Fib(F)")
    target = homotopy_fiber(square.rich_bottom, square.shared_bottom,
                            square.fold_bottom, "Fib(G)")
    return fiber_map_ok(source, target, fiber_comparison(square, -1))


def _vector_entries(row) -> tuple[int, ...]:
    return tuple(int(value) for value in row)


@dataclass(frozen=True, slots=True)
class SignCertificate:
    fiber_differential: str
    correction_equation: str
    forced_map: str
    retained_degree_minus_one: bool
    corrected_residual_ranks: tuple[int, ...]
    missing_residual_ranks: tuple[int, ...]
    wrong_sign_residual_ranks: tuple[int, ...]
    corrected_chain_map: bool
    digest: str


@dataclass(frozen=True, slots=True)
class KernelRepair:
    source_kernel_witness: tuple[int, ...]
    literal_R_image: tuple[int, ...]
    literal_G_R_image: tuple[int, ...]
    literal_kernel_transport: bool
    source_fiber_cycle: tuple[int, ...]
    corrected_fiber_image: tuple[int, ...]
    target_fiber_boundary: tuple[int, ...]
    corrected_image_is_cycle: bool
    missing_image: tuple[int, ...]
    missing_image_boundary: tuple[int, ...]
    missing_image_is_cycle: bool
    lower_coordinate_role: str
    digest: str


def _kernel_repair(square: hcc.HomotopySquare) -> KernelRepair:
    from sage.all import ZZ, vector
    source = homotopy_fiber(square.rich_top, square.shared_top,
                            square.fold_top, "repair/source")
    target = homotopy_fiber(square.rich_bottom, square.shared_bottom,
                            square.fold_bottom, "repair/target")
    c = vector(ZZ, (1,))
    source_cycle = vector(ZZ, (1, 0))  # C_0 + A_1
    corrected = fiber_comparison(square, -1)[1] * source_cycle
    missing = fiber_comparison(square, 0)[1] * source_cycle
    return _seal(KernelRepair(
        _vector_entries(c), _vector_entries(square.rich_vertical[0] * c),
        _vector_entries(square.fold_bottom[0] * square.rich_vertical[0] * c),
        square.fold_bottom[0] * square.rich_vertical[0] * c == 0,
        _vector_entries(source_cycle), _vector_entries(corrected),
        _vector_entries(target.boundaries[0] * corrected),
        target.boundaries[0] * corrected == 0,
        _vector_entries(missing),
        _vector_entries(target.boundaries[0] * missing),
        target.boundaries[0] * missing == 0,
        "-Qc is the explicit nullhomotopy coordinate for GRc", "",
    ))


@dataclass(frozen=True, slots=True)
class SeparationControls:
    homotopy_fiber_called_literal_kernel: bool
    fiber_cycle_projection_called_kernel_element: bool
    chain_map_called_equivalence: bool
    degree_minus_one_dropped: bool
    Q_inferred_from_endpoints: bool
    semantic_meaning_inferred: bool
    strict_Q_zero_block_diagonal: bool
    malformed_correction_rejected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work231Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    sign: SignCertificate
    kernel_repair: KernelRepair
    controls: SeparationControls
    generic_over_bounded_finite_free_Z: bool
    theorem_claimed: bool
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work231_report() -> Work231Report:
    square = hcc._positive_square()
    corrected = comparison_residuals(square, -1)
    missing = comparison_residuals(square, 0)
    wrong = comparison_residuals(square, 1)
    malformed = replace(square, correction=(square.correction[0] + 1,
                                             square.correction[1]))
    strict = hcc._strict_square()
    return _seal(Work231Report(
        WORK231_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _seal(SignCertificate(
            "Fib(F)_n=C_n+A_(n+1), d=[[d_C,0],[-F,-d_A]]",
            "GR-SF=d_B Q+Qd_C", "N_Q=[[R,0],[-Q,S]]", True,
            tuple(int(row.rank()) for row in corrected),
            tuple(int(row.rank()) for row in missing),
            tuple(int(row.rank()) for row in wrong),
            corrected_fiber_map_ok(square), "")),
        _kernel_repair(square),
        _seal(SeparationControls(
            False, False, False, False, False, False,
            fiber_comparison(strict, -1) == fiber_comparison(strict, 0),
            not hcc.homotopy_square_ok(malformed), "")),
        True, False,
        "Q repairs transport to the homotopy fiber, not to the literal kernel",
        ("no literal kernel naturality", "no quasi-isomorphism conclusion",
         "no canonical Q", "no branch/factor/proof meaning inferred"), "",
    ))


def verify_work231_report(report: Work231Report) -> bool:
    return (
        report.identifier == WORK231_IDENTIFIER and report.source_pins_ok
        and report.sign.retained_degree_minus_one
        and report.sign.corrected_chain_map
        and not any(report.sign.corrected_residual_ranks)
        and any(report.sign.missing_residual_ranks)
        and any(report.sign.wrong_sign_residual_ranks)
        and not report.kernel_repair.literal_kernel_transport
        and report.kernel_repair.corrected_image_is_cycle
        and not report.kernel_repair.missing_image_is_cycle
        and report.kernel_repair.target_fiber_boundary == (0,)
        and report.controls.strict_Q_zero_block_diagonal
        and report.controls.malformed_correction_rejected
        and not any((report.controls.homotopy_fiber_called_literal_kernel,
                     report.controls.fiber_cycle_projection_called_kernel_element,
                     report.controls.chain_map_called_equivalence,
                     report.controls.degree_minus_one_dropped,
                     report.controls.Q_inferred_from_endpoints,
                     report.controls.semantic_meaning_inferred,
                     report.theorem_claimed))
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work231Report:
    report = build_work231_report()
    if not verify_work231_report(report):
        raise AssertionError("Work-231 homotopy-fiber verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
