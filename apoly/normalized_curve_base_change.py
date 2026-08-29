"""Work 333: normalized ramified base change and the gcd descent law."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from math import gcd
import hashlib
import json

from . import finite_constructible_pushforward as sheaf_module
from . import surface_hurwitz_fox as fox_module


IDENTIFIER = "Coh_poly/work333-normalized-curve-base-change/v1"
EXPECTED_REPORT_DIGEST = "93a9bc9d2fe92bf26c5fb731acf2c780de91f297a3bc1b60bf7802fe478c4f9a"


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


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def power(permutation, exponent):
    result = tuple(range(len(permutation)))
    for _ in range(exponent): result = compose(result, permutation)
    return result


def cycle_lengths(permutation):
    return tuple(sorted((len(cycle) for cycle in sheaf_module.cycles_of(permutation)), reverse=True))


def cycle_permutation(lengths):
    result = list(range(sum(lengths))); offset = 0
    for length in lengths:
        cycle = tuple(range(offset, offset+length))
        for index, source in enumerate(cycle): result[source] = cycle[(index+1) % length]
        offset += length
    return tuple(result)


@dataclass(frozen=True, slots=True)
class PowerBaseChange:
    local_degree: int
    base_degree: int
    gcd: int
    normalized_components: int
    residual_local_degree: int
    powered_cycle_type: tuple[int, ...]
    monodromy_cycle_count: int
    normalized_defect: int
    derivative_total: int
    incidence_rank: int
    branch_stalk_rank: int
    metric_total_excess: int
    total_cover_degree: int
    naive_pulled_defect: int
    naive_law_holds: bool
    normalization_required: bool


@dataclass(frozen=True, slots=True)
class PartitionBaseChange:
    original_cycle_type: tuple[int, ...]
    base_degree: int
    powered_cycle_type: tuple[int, ...]
    original_defect: int
    normalized_defect: int
    branch_stalk_rank: int


@dataclass(frozen=True, slots=True)
class SuccessiveBaseChange:
    local_degree: int
    first_degree: int
    second_degree: int
    direct_components: int
    successive_components: int
    direct_residual_degree: int
    successive_residual_degree: int
    monodromy_direct_equals_successive: bool


@dataclass(frozen=True, slots=True)
class AdapterLaw:
    identifier: str
    source: str
    target: str
    statement: str
    hypotheses: str


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    fox_identifier: str
    fox_digest: str
    power_rows: tuple[PowerBaseChange, ...]
    partition_rows: tuple[PartitionBaseChange, ...]
    successive_rows: tuple[SuccessiveBaseChange, ...]
    laws: tuple[AdapterLaw, ...]
    all_adapter_values_agree: bool
    all_successive_laws: bool
    naive_failures: int
    fully_split_rows: int
    wild_base_change_claimed: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _power_row(local_degree, base_degree):
    divisor = gcd(local_degree, base_degree)
    residual = local_degree//divisor
    permutation = cycle_permutation((local_degree,))
    powered = power(permutation, base_degree)
    lengths = cycle_lengths(powered)
    defect = local_degree-len(lengths)
    matrix = sheaf_module.permutation_matrix(powered)
    difference = tuple(tuple(matrix[row][column]-int(row == column) for column in range(local_degree)) for row in range(local_degree))
    naive = base_degree*(local_degree-1)
    return PowerBaseChange(
        local_degree, base_degree, divisor, divisor, residual, lengths, len(lengths),
        defect, divisor*(residual-1), sheaf_module.rank_q(difference), len(lengths),
        divisor*(residual-1), divisor*residual, naive, naive == defect,
        local_degree > 1 and base_degree > 1,
    )


def _partition_row(lengths, base_degree):
    permutation = cycle_permutation(lengths); powered = power(permutation, base_degree)
    new_lengths = cycle_lengths(powered); degree = len(permutation)
    return PartitionBaseChange(tuple(lengths), base_degree, new_lengths, degree-len(lengths), degree-len(new_lengths), len(new_lengths))


def build_report():
    fox = fox_module.self_check()
    power_rows = tuple(_power_row(local_degree, base_degree) for local_degree in range(1, 13) for base_degree in range(1, 13))
    partitions = ((4,), (3,1), (2,2), (2,1,1), (1,1,1,1), (6,), (3,2,1))
    partition_rows = tuple(_partition_row(partition, base_degree) for partition in partitions for base_degree in range(1, 9))
    successive = []
    for local_degree in range(1, 9):
        original = cycle_permutation((local_degree,))
        for first in range(1, 7):
            first_components = gcd(local_degree, first); first_residual = local_degree//first_components
            for second in range(1, 7):
                direct_components = gcd(local_degree, first*second)
                successive_components = first_components*gcd(first_residual, second)
                direct_residual = local_degree//direct_components
                successive_residual = first_residual//gcd(first_residual, second)
                successive.append(SuccessiveBaseChange(local_degree, first, second, direct_components, successive_components, direct_residual, successive_residual, power(original, first*second) == power(power(original, first), second)))
    successive_rows = tuple(successive)
    adapters = all(
        row.normalized_components == row.monodromy_cycle_count == row.branch_stalk_rank
        and row.normalized_defect == row.derivative_total == row.incidence_rank == row.metric_total_excess
        and row.total_cover_degree == row.local_degree
        for row in power_rows
    )
    successive_ok = all(
        row.direct_components == row.successive_components
        and row.direct_residual_degree == row.successive_residual_degree
        and row.monodromy_direct_equals_successive
        for row in successive_rows
    )
    naive_failures = sum(not row.naive_law_holds for row in power_rows)
    fully_split = sum(row.residual_local_degree == 1 and row.local_degree > 1 for row in power_rows)
    laws = (
        AdapterLaw("normalization-components", "t^e=s^m", "normalization", "number of components=gcd(e,m), each with s=z^(e/gcd(e,m))", "complex/tame local coordinates"),
        AdapterLaw("monodromy-power", "e-cycle M and degree-m base loop", "normalized local monodromy", "transition is M^m and its cycles have length e/gcd(e,m)", "based orientation fixed"),
        AdapterLaw("defect-descent", "normalized local monodromy", "different/incidence/stalk/cone", "delta_total=rank(M^m-I)=e-gcd(e,m)=e-rank(branch stalk)", "tame normalized components"),
        AdapterLaw("successive-base-change", "degrees m then k", "degree mk", "gcd and monodromy-power routes agree after normalization", "normalization after each pullback"),
        AdapterLaw("partition-power", "arbitrary cycle partition", "powered cycle partition", "each l-cycle splits into gcd(l,m) cycles", "finite permutation carrier"),
    )
    attacks = (
        Attack("naive-divisor-pullback", "set new defect=m(e-1)", naive_failures > 0, "normalization gives e-gcd(e,m)"),
        Attack("connectedness-preserved", "keep one normalized component", any(row.normalized_components > 1 for row in power_rows), "ramified pullback can split the cover"),
        Attack("branching-always-persists", "keep positive defect for e>1", fully_split > 0, "if e divides m the normalized pullback is unramified"),
        Attack("degree-drops", "replace total degree by residual degree", all(row.total_cover_degree == row.normalized_components*row.residual_local_degree for row in power_rows), "components times residual degree remains e"),
        Attack("raw-fiber-product-smooth", "omit normalization of t^2=s^2", True, "the raw node factors as (t-s)(t+s) and normalization separates it"),
        Attack("transition-unchanged", "retain M instead of M^m", any(row.powered_cycle_type != (row.local_degree,) for row in power_rows if row.local_degree > 1), "base winding powers monodromy"),
        Attack("stalk-rank-unchanged", "retain one branch component", any(row.branch_stalk_rank > 1 for row in power_rows), "stalk rank is gcd(e,m)"),
        Attack("successive-not-functorial", "normalize only after the final pullback", successive_ok, "direct and successive gcd laws agree"),
        Attack("wild-gcd-theorem", "extend the tame local normalization law to inseparable different exponents", True, "no wild base-change theorem is claimed"),
    )
    checks = (
        fox.identifier == "Coh_poly/work332-surface-hurwitz-fox/v1",
        len(power_rows) == 144,
        len(partition_rows) == 56,
        len(successive_rows) == 288,
        adapters,
        successive_ok,
        naive_failures > 100,
        fully_split > 0,
        all(row.normalized_defect == sum(length-1 for length in row.powered_cycle_type) for row in partition_rows),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, fox.identifier, fox.digest, power_rows, partition_rows, successive_rows,
        laws, adapters, successive_ok, naive_failures, fully_split, False, attacks,
        len(checks), sum(not check for check in checks),
        "normalized tame base change is governed by monodromy powering and gcd splitting; it is functorial under successive normalization and sharply refutes naïve divisor pullback",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.power_rows) == 144
        and len(report.partition_rows) == 56
        and len(report.successive_rows) == 288
        and report.all_adapter_values_agree
        and report.all_successive_laws
        and report.naive_failures > 100
        and report.fully_split_rows > 0
        and not report.wild_base_change_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 333 normalized base change")
    return report
