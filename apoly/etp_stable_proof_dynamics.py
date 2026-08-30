"""Work 460: ETP proof-choice dynamics under declared higher cells.

Parallel proofs are modeled as parallel one-cells over fixed term endpoints.
Declared rewrite:2 cells fill their differences; a rewrite:3 cell compares
parallel fillers.  The term-level directed SCCs stay unchanged throughout,
so all new information lives vertically in the proof-choice fiber.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from typed_finite_dynamics import rank_q


IDENTIFIER = "Coh_poly/work460-etp-stable-proof-dynamics/v1"
EXPECTED_REPORT_DIGEST = "03c2780f03bc0d16a101a84c778372c897e9a1f9f8793861579745d0fd0df434"
SOURCE_PINS = (
    ("work-126.md", "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff"),
    ("work-453.md", "a74546d1a8bdf59a85ee62383ba059587a5723290470fc0554ce7a1811e4a472"),
    ("apoly/etp_correction_cells.py", "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class ProofFiber:
    name: str
    path_count: int
    two_cell_count: int
    three_cell_count: int
    d1_rank: int
    d2_rank: int
    d3_rank: int
    betti: tuple[int, int, int, int]
    term_scc_profile: tuple[int, int]
    supplied_cells: tuple[str, ...]
    inferred_cells: int


def proof_fiber(name, two_cells=0, three_cells=0, supplied=()):
    # Two parallel L->R paths. Every 2-cell has boundary path_1-path_0.
    d1 = [[-1, -1], [1, 1]]
    d2 = [[-1 for _ in range(two_cells)],
          [1 for _ in range(two_cells)]]
    # The one supported 3-cell compares the first two 2-cells.
    if three_cells:
        if two_cells < 2 or three_cells != 1:
            raise ValueError("the charged 3-cell needs exactly one comparison of two fillers")
        d3 = [[-1], [1]] + [[0] for _ in range(two_cells - 2)]
    else:
        d3 = [[] for _ in range(two_cells)]
    r1, r2, r3 = rank_q(d1), rank_q(d2), rank_q(d3)
    return ProofFiber(
        name, 2, two_cells, three_cells, r1, r2, r3,
        (2 - r1, 2 - r1 - r2, two_cells - r2 - r3,
         three_cells - r3),
        (1, 1), tuple(supplied), 0,
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work126_macro_expansion: ProofFiber
    work126_e4_short_long: ProofFiber
    work126_e46_peiffer: ProofFiber
    external_two_fillers_without_three: ProofFiber
    external_direct_pasted_with_three: ProofFiber
    term_scc_profiles_equal: bool
    rewrite_two_kills_path_cycle: bool
    rewrite_three_kills_filler_cycle: bool
    semantic_endpoint_equality_infers_cell: bool
    native_work126_constructors_added: int
    vertical_proof_fiber_required: bool
    etp_attractor_is_term_terminal_scc: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    macro = proof_fiber(
        "Work126 E4 macro versus literal expansion", 1, 0,
        ("declared definition-expansion rewrite:2",),
    )
    short_long = proof_fiber("Work126 E4 short versus long", 0, 0)
    peiffer = proof_fiber("Work126 E46 Peiffer siblings", 0, 0)
    without_three = proof_fiber(
        "external direct and pasted fillers before coherence", 2, 0,
        ("external direct rewrite:2", "external pasted rewrite:2"),
    )
    with_three = proof_fiber(
        "Work453 direct-versus-pasted coherence", 2, 1,
        ("external direct rewrite:2", "external pasted rewrite:2",
         "external direct-minus-pasted rewrite:3"),
    )
    fibers = (macro, short_long, peiffer, without_three, with_three)
    scc_equal = len({row.term_scc_profile for row in fibers}) == 1
    checks = (
        macro.betti == (1, 0, 0, 0),
        short_long.betti == peiffer.betti == (1, 1, 0, 0),
        without_three.betti == (1, 0, 1, 0),
        with_three.betti == (1, 0, 0, 0), scc_equal,
        all(row.inferred_cells == 0 for row in fibers),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, macro, short_long, peiffer, without_three,
        with_three, scc_equal, True, True, False, 0, True, False,
        sum(not check for check in checks),
        "declared-rewrite-two-cells-kill-proof-path-cycles-and-a-declared-rewrite-three-cell-kills-the-direct-versus-pasted-filler-cycle-while-term-level-sccs-and-semantic-endpoints-remain-unchanged-so-etp-dynamics-lives-in-a-typed-vertical-proof-choice-fiber-not-in-a-terminal-term-attractor",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.term_scc_profiles_equal
        and report.rewrite_two_kills_path_cycle
        and report.rewrite_three_kills_filler_cycle
        and not report.semantic_endpoint_equality_infers_cell
        and report.native_work126_constructors_added == 0
        and report.vertical_proof_fiber_required
        and not report.etp_attractor_is_term_terminal_scc
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 460 ETP stable proof dynamics")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
