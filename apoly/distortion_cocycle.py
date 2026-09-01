"""Work 688: exact distortion-form cocycle and congruence calculus.

All arithmetic is rational and all literal fixtures are generated before any
defect property is queried.  Matrices are immutable tuples in row-major form.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work688-distortion-cocycle/v1"
ARCHIVE_PATH = "evidence/distortion-cocycle-v1.json"
EXPECTED_REPORT_DIGEST = "22664ef8c174bd9c308e33644e3e160840aa10606541a5a13cf38035a96b2449"
SOURCE_PINS = (
    ("work-687.md", "f0e2cc6de99e61742e07d70bf74a31df7f607e2a17a2ab3a123961b80a27ec78"),
    ("apoly/distortion_associahedral_charter.py", "b59d4dc7e173ba3a23b97b4b0f85aaad8e2bbaf79b4376f6791da3810c59fbd3"),
    ("evidence/distortion-associahedral-charter-v1.json", "bd2d9d0eb5c3bc9e8dd32409a0741b9796bb31558ae4d452f97752d026b24375"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def F(value=0) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def M(rows):
    rows = tuple(tuple(F(value) for value in row) for row in rows)
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("matrix must be nonempty and rectangular")
    return rows


def shape(value):
    return len(value), len(value[0])


def zeros(rows, columns):
    return tuple(tuple(F(0) for _ in range(columns)) for _ in range(rows))


def eye(size):
    return tuple(tuple(F(i == j) for j in range(size)) for i in range(size))


def transpose(value):
    return tuple(tuple(value[i][j] for i in range(len(value))) for j in range(len(value[0])))


def add(left, right):
    if shape(left) != shape(right):
        raise ValueError("matrix addition shape mismatch")
    return tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(left, right))


def sub(left, right):
    if shape(left) != shape(right):
        raise ValueError("matrix subtraction shape mismatch")
    return tuple(tuple(x - y for x, y in zip(a, b)) for a, b in zip(left, right))


def mul(left, right):
    if len(left[0]) != len(right):
        raise ValueError("matrix product shape mismatch")
    rt = transpose(right)
    return tuple(tuple(sum((x * y for x, y in zip(row, column)), F(0)) for column in rt) for row in left)


def scalar(value, factor):
    factor = F(factor)
    return tuple(tuple(factor * item for item in row) for row in value)


def pullback(metric, linear_map):
    return mul(transpose(linear_map), mul(metric, linear_map))


def determinant(value):
    rows, columns = shape(value)
    if rows != columns:
        raise ValueError("determinant needs square matrix")
    work = [list(row) for row in value]
    answer = F(1)
    for column in range(rows):
        pivot = next((row for row in range(column, rows) if work[row][column]), None)
        if pivot is None:
            return F(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        item = work[column][column]
        answer *= item
        for row in range(column + 1, rows):
            ratio = work[row][column] / item
            for j in range(column + 1, rows):
                work[row][j] -= ratio * work[column][j]
    return answer


def inverse(value):
    rows, columns = shape(value)
    if rows != columns:
        raise ValueError("inverse needs square matrix")
    work = [list(value[i]) + list(eye(rows)[i]) for i in range(rows)]
    for column in range(rows):
        pivot = next((row for row in range(column, rows) if work[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        item = work[column][column]
        work[column] = [entry / item for entry in work[column]]
        for row in range(rows):
            if row == column:
                continue
            ratio = work[row][column]
            work[row] = [x - ratio * y for x, y in zip(work[row], work[column])]
    return tuple(tuple(row[rows:]) for row in work)


def rank(value):
    work = [list(row) for row in value]
    rows, columns = shape(value)
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        item = work[pivot_row][column]
        work[pivot_row] = [entry / item for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                ratio = work[row][column]
                work[row] = [x - ratio * y for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def symmetric(value):
    return value == transpose(value)


def positive_definite(value):
    return symmetric(value) and all(determinant(tuple(row[:k] for row in value[:k])) > 0 for k in range(1, len(value) + 1))


def frobenius_square(value):
    return sum((item * item for row in value for item in row), F(0))


def gram(seed: int, dimension: int):
    lower = tuple(tuple(
        F(0) if j > i else F(2 + ((seed + i) % 3)) if i == j else F(((seed + 2 * i + j) % 5) - 2)
        for j in range(dimension)
    ) for i in range(dimension))
    return add(mul(lower, transpose(lower)), eye(dimension))


def literal_map(seed: int, rows: int, columns: int):
    return tuple(tuple(F(((seed + 2 * i + 3 * j + i * j) % 7) - 3) for j in range(columns)) for i in range(rows))


def unimodular(seed: int, dimension: int):
    value = [list(row) for row in eye(dimension)]
    if dimension > 1:
        i = seed % dimension
        j = (i + 1) % dimension
        value[i][j] += F(1 if seed % 2 else -1)
    if seed % 3 == 0:
        value[0][0] = -value[0][0]
    return tuple(tuple(row) for row in value)


@dataclass(frozen=True, slots=True)
class MetricMap:
    name: str
    source_metric: tuple
    target_metric: tuple
    linear_map: tuple

    def validates(self):
        target, source = shape(self.linear_map)
        return (
            shape(self.source_metric) == (source, source)
            and shape(self.target_metric) == (target, target)
            and positive_definite(self.source_metric)
            and positive_definite(self.target_metric)
        )

    def defect(self):
        if not self.validates():
            raise ValueError("invalid typed metric map")
        return sub(pullback(self.target_metric, self.linear_map), self.source_metric)


def compose(first: MetricMap, second: MetricMap, name="composite"):
    """Return ``second after first`` with a strict intermediate metric gate."""
    if first.target_metric != second.source_metric:
        raise ValueError("intermediate metric mismatch")
    return MetricMap(name, first.source_metric, second.target_metric, mul(second.linear_map, first.linear_map))


def transported_sum(first: MetricMap, second: MetricMap):
    return add(pullback(second.defect(), first.linear_map), first.defect())


def change_frames(item: MetricMap, source_frame, target_frame):
    source_new = pullback(item.source_metric, source_frame)
    target_new = pullback(item.target_metric, target_frame)
    linear_new = mul(inverse(target_frame), mul(item.linear_map, source_frame))
    return MetricMap(item.name + "-frame", source_new, target_new, linear_new)


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class LiteralFixture:
    name: str
    first: MetricMap
    second: MetricMap
    third: MetricMap
    source_frame: tuple
    target_frame: tuple


def freeze_fixtures():
    fixtures = []
    for seed in range(48):
        c = 1 + seed % 3
        a = c + ((seed // 3) % 2)
        b = a + ((seed // 6) % 2)
        d = b + ((seed // 12) % 2)
        gc, ga, gb, gd = gram(4 * seed, c), gram(4 * seed + 1, a), gram(4 * seed + 2, b), gram(4 * seed + 3, d)
        fixtures.append(LiteralFixture(
            name=f"chain-{seed}-d{c}-{a}-{b}-{d}",
            first=MetricMap(f"K-{seed}", gc, ga, literal_map(5 * seed, a, c)),
            second=MetricMap(f"J-{seed}", ga, gb, literal_map(5 * seed + 1, b, a)),
            third=MetricMap(f"L-{seed}", gb, gd, literal_map(5 * seed + 2, d, b)),
            source_frame=unimodular(seed, c),
            target_frame=unimodular(seed + 1, b),
        ))
    return tuple(fixtures)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixture_digest: str
    fixtures: int
    typed_maps: int
    cocycle_checks: int
    three_path_checks: int
    congruence_checks: int
    identity_checks: int
    positive_semidefinite_closure_checks: int
    noninvertible_isometry_rank: int
    noninvertible_isometry_source_dimension: int
    cancellation_first_defect: tuple
    cancellation_second_defect: tuple
    cancellation_composite_defect: tuple
    norm_additivity_counterexample: bool
    defect_reconstruction_collision: bool
    strict_intermediate_gate_rejects: bool
    scalar_norm_called_cocycle: bool
    zero_defect_called_invertible: bool
    defect_called_conservative: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 688 source pin changed: {path}")
    fixtures = freeze_fixtures()
    fixture_digest = digest(fixtures)
    cocycle = []
    three_path = []
    congruence = []
    identities = []
    psd_closure = []
    for fixture in fixtures:
        f, s, t = fixture.first, fixture.second, fixture.third
        fs = compose(f, s, fixture.name + "-fs")
        fst_left = compose(fs, t, fixture.name + "-fst")
        st = compose(s, t, fixture.name + "-st")
        fst_right = compose(f, st, fixture.name + "-fst2")
        cocycle.append(fs.defect() == transported_sum(f, s))
        three_path.append(
            fst_left.linear_map == fst_right.linear_map
            and fst_left.defect() == fst_right.defect()
            and fst_left.defect() == add(
                add(f.defect(), pullback(s.defect(), f.linear_map)),
                pullback(t.defect(), mul(s.linear_map, f.linear_map)),
            )
        )
        changed = change_frames(fs, fixture.source_frame, fixture.target_frame)
        congruence.append(changed.defect() == pullback(fs.defect(), fixture.source_frame))
        ident = MetricMap("identity", f.source_metric, f.source_metric, eye(len(f.source_metric)))
        identities.append(ident.defect() == zeros(len(f.source_metric), len(f.source_metric)))
    # Positive defects compose to a positive defect: use scalar expansions.
    for seed in range(32):
        g0 = ((F(1 + seed % 3),),)
        g1 = ((g0[0][0] + F(1 + seed % 2),),)
        g2 = ((g1[0][0] + F(2 + seed % 3),),)
        first = MetricMap("psd-first", g0, g1, ((F(1),),))
        second = MetricMap("psd-second", g1, g2, ((F(1),),))
        psd_closure.append(first.defect()[0][0] >= 0 and second.defect()[0][0] >= 0 and compose(first, second).defect()[0][0] >= 0)
    embedding = MetricMap("noninvertible-isometry", ((F(1),),), eye(2), ((F(1),), (F(0),)))
    cancellation_first = MetricMap("cancel-expand", ((F(1),),), ((F(2),),), ((F(1),),))
    cancellation_second = MetricMap("cancel-contract", ((F(2),),), ((F(1),),), ((F(1),),))
    cancelled = compose(cancellation_first, cancellation_second)
    norm_first = MetricMap("norm-first", eye(2), ((F(2), F(0)), (F(0), F(1))), eye(2))
    norm_second = MetricMap("norm-second", norm_first.target_metric, eye(2), ((F(1), F(1)), (F(0), F(1))))
    norm_composite = compose(norm_first, norm_second)
    norm_additivity_counterexample = (
        frobenius_square(norm_composite.defect())
        != frobenius_square(norm_first.defect()) + frobenius_square(norm_second.defect())
    )
    collision_a = MetricMap("collision-a", ((F(1),),), ((F(2),),), ((F(1),),))
    collision_b = MetricMap("collision-b", ((F(4),),), ((F(5),),), ((F(1),),))
    strict_reject = False
    try:
        compose(
            MetricMap("bad-a", ((F(1),),), ((F(2),),), ((F(1),),)),
            MetricMap("bad-b", ((F(3),),), ((F(4),),), ((F(1),),)),
        )
    except ValueError:
        strict_reject = True
    checks = (
        len(fixtures) == 48,
        all(item.first.validates() and item.second.validates() and item.third.validates() for item in fixtures),
        all(cocycle), all(three_path), all(congruence), all(identities), all(psd_closure),
        embedding.defect() == ((F(0),),),
        rank(embedding.linear_map) == 1 < 2,
        cancellation_first.defect() == ((F(1),),),
        cancellation_second.defect() == ((F(-1),),),
        cancelled.defect() == ((F(0),),),
        norm_additivity_counterexample,
        collision_a.defect() == collision_b.defect() and collision_a.source_metric != collision_b.source_metric,
        strict_reject,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixture_digest=fixture_digest,
        fixtures=len(fixtures),
        typed_maps=3 * len(fixtures),
        cocycle_checks=len(cocycle),
        three_path_checks=len(three_path),
        congruence_checks=len(congruence),
        identity_checks=len(identities),
        positive_semidefinite_closure_checks=len(psd_closure),
        noninvertible_isometry_rank=rank(embedding.linear_map),
        noninvertible_isometry_source_dimension=1,
        cancellation_first_defect=cancellation_first.defect(),
        cancellation_second_defect=cancellation_second.defect(),
        cancellation_composite_defect=cancelled.defect(),
        norm_additivity_counterexample=norm_additivity_counterexample,
        defect_reconstruction_collision=collision_a.defect() == collision_b.defect(),
        strict_intermediate_gate_rejects=strict_reject,
        scalar_norm_called_cocycle=False,
        zero_defect_called_invertible=False,
        defect_called_conservative=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "the-complete-symmetric-distortion-form-is-a-transported-additive-"
            "cocycle-for-typed-metric-maps-while-scalar-norms-zero-defect-and-"
            "the-defect-alone-have-strictly-weaker-meanings"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "literal_fixtures_frozen": bool(report.fixture_digest),
        "all_typed": report.typed_maps == 144,
        "two_map_cocycle_exact": report.cocycle_checks == report.fixtures,
        "three_map_path_exact": report.three_path_checks == report.fixtures,
        "congruence_exact": report.congruence_checks == report.fixtures,
        "identity_exact": report.identity_checks == report.fixtures,
        "positive_defects_closed": report.positive_semidefinite_closure_checks == 32,
        "noninvertible_isometry_exists": report.noninvertible_isometry_rank == report.noninvertible_isometry_source_dimension,
        "defects_can_cancel": report.cancellation_composite_defect == ((F(0),),),
        "scalar_norm_not_cocycle": report.norm_additivity_counterexample and not report.scalar_norm_called_cocycle,
        "defect_not_conservative": report.defect_reconstruction_collision and not report.defect_called_conservative,
        "intermediate_metric_gate": report.strict_intermediate_gate_rejects,
        "zero_defect_not_called_invertible": not report.zero_defect_called_invertible,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    checks = (
        report.failures == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 688 distortion cocycle")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
