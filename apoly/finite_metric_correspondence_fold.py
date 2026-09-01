"""Work 673: conservative finite metric-correspondence folds.

A finite metric is reorganized over the fibres of a surjection.  The complete
labelled fibre-pair kernel is conservative but tautological.  Minimum
separation followed by shortest-path closure is a metric and makes the
release nonexpanding, but bounded controls show exactly which source and
witness information this scalar observer forgets.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
from itertools import combinations
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work673-finite-metric-correspondence-fold/v1"
ARCHIVE_PATH = "evidence/finite-metric-correspondence-fold-v1.json"
EXPECTED_REPORT_DIGEST = "accd9d12b24ed88fd737f3a1993f08108edd858fec32db2d4da8602aa6dbaa99"
SOURCE_PINS = (
    ("work-672.md", "e6b3a887275c8abb977b0d2ccc61ab258c8554c0db6e01d9bc54ae01c2da21a0"),
    ("apoly/effective_residual_metric_charter.py", "84ddb27eacd86a4b797d52bf8e0d9da9e11647e260848b3360af1440455629c0"),
    ("evidence/effective-residual-metric-charter-v1.json", "a77faa49a18faec84933dae14fd11ba8d8c40506fc2e9d7452dbac74feacf5d7"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def restricted_growth_strings(n: int):
    """Canonical labelled set partitions of ``range(n)``."""
    def extend(prefix):
        if len(prefix) == n:
            yield tuple(prefix)
            return
        for value in range(max(prefix) + 2):
            yield from extend((*prefix, value))

    if n:
        yield from extend((0,))


def upper(matrix):
    return tuple(matrix[i][j] for i in range(len(matrix)) for j in range(i + 1, len(matrix)))


def metric_axioms(matrix):
    n = len(matrix)
    checks = failures = 0
    for i in range(n):
        checks += 1
        failures += matrix[i][i] != 0
        for j in range(n):
            checks += 2
            failures += matrix[i][j] != matrix[j][i]
            failures += (matrix[i][j] == 0) != (i == j)
            for k in range(n):
                checks += 1
                failures += matrix[i][k] > matrix[i][j] + matrix[j][k]
    return checks, failures


def quotient_data(matrix, partition):
    block_count = max(partition) + 1
    fibres = tuple(tuple(i for i, block in enumerate(partition) if block == target)
                   for target in range(block_count))
    kernel = tuple(
        tuple(
            tuple((i, j, matrix[i][j]) for i in fibres[s] for j in fibres[t])
            for t in range(block_count)
        )
        for s in range(block_count)
    )
    raw = [[0] * block_count for _ in range(block_count)]
    minimizers = [[tuple() for _ in range(block_count)] for _ in range(block_count)]
    for s in range(block_count):
        for t in range(block_count):
            if s == t:
                raw[s][t] = 0
                minimizers[s][t] = tuple((i, i) for i in fibres[s])
            else:
                value = min(item[2] for item in kernel[s][t])
                raw[s][t] = value
                minimizers[s][t] = tuple((i, j) for i, j, distance in kernel[s][t] if distance == value)
    closure = [row[:] for row in raw]
    paths = [[(i,) if i == j else (i, j) for j in range(block_count)] for i in range(block_count)]
    for k in range(block_count):
        for i in range(block_count):
            for j in range(block_count):
                candidate = closure[i][k] + closure[k][j]
                candidate_path = paths[i][k][:-1] + paths[k][j]
                if candidate < closure[i][j] or (candidate == closure[i][j] and candidate_path < paths[i][j]):
                    closure[i][j] = candidate
                    paths[i][j] = candidate_path
    reconstruction = [[None] * len(matrix) for _ in matrix]
    for row in kernel:
        for entries in row:
            for i, j, distance in entries:
                reconstruction[i][j] = distance
    spreads = tuple(
        max(item[2] for item in kernel[s][t]) - min(item[2] for item in kernel[s][t])
        for s in range(block_count) for t in range(s, block_count)
    )
    raw_triangles = sum(
        raw[i][k] > raw[i][j] + raw[j][k]
        for i in range(block_count) for j in range(block_count) for k in range(block_count)
    )
    return {
        "fibres": fibres,
        "kernel": kernel,
        "raw": tuple(tuple(row) for row in raw),
        "minimizers": tuple(tuple(row) for row in minimizers),
        "closure": tuple(tuple(row) for row in closure),
        "paths": tuple(tuple(row) for row in paths),
        "reconstruction_exact": tuple(tuple(row) for row in reconstruction) == matrix,
        "spreads": spreads,
        "raw_triangle_failures": raw_triangles,
        "closure_shortened_pairs": sum(closure[i][j] < raw[i][j] for i in range(block_count) for j in range(block_count)),
    }


@dataclass(frozen=True, slots=True)
class Fixture:
    identifier: str
    positions: tuple[int, ...]
    partition: tuple[int, ...]
    metric: tuple[tuple[int, ...], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Collision:
    observer: str
    left_fixture: str
    right_fixture: str
    common_signature_digest: str
    left_metric: tuple[int, ...]
    right_metric: tuple[int, ...]
    differing_source_pairs: int
    quotient_identical: bool
    full_kernel_identical: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PhantomShortcut:
    fixture: str
    source_positions: tuple[int, ...]
    partition: tuple[int, ...]
    outer_blocks: tuple[int, int]
    direct_minimum: int
    effective_distance: int
    quotient_path: tuple[int, ...]
    shortening: int
    direct_minimizers: tuple[tuple[int, int], ...]
    consecutive_minimizers: tuple[tuple[tuple[int, int], ...], ...]
    no_single_source_path_asserted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixtures: int
    source_points: int
    source_pair_entries: int
    source_metric_axiom_checks: int
    source_metric_axiom_failures: int
    quotient_metric_axiom_checks: int
    quotient_metric_axiom_failures: int
    kernel_reconstruction_checks: int
    kernel_reconstruction_failures: int
    release_nonexpansion_checks: int
    release_nonexpansion_failures: int
    raw_minimum_triangle_failures: int
    fixtures_with_raw_triangle_failure: int
    closure_shortened_ordered_pairs: int
    nonzero_kernel_spreads: int
    scalar_quotient_collision_classes: int
    minimizer_collision_classes: int
    unlabelled_profile_collision_classes: int
    full_labelled_kernel_collision_classes: int
    selected_collisions: tuple[Collision, ...]
    phantom_shortcut: PhantomShortcut
    corpus_digest: str
    full_kernel_is_conservative: bool
    full_kernel_is_nontrivial_compression_claimed: bool
    quotient_metric_is_conservative_claimed: bool
    minimum_witnesses_are_conservative_claimed: bool
    failures: int
    conclusion: str
    digest: str


def fixture_corpus():
    rows = []
    for n, coordinate_max in ((4, 8), (5, 7)):
        for positions in combinations(range(coordinate_max + 1), n):
            matrix = tuple(tuple(abs(x - y) for y in positions) for x in positions)
            for partition in restricted_growth_strings(n):
                blocks = max(partition) + 1
                if 2 <= blocks <= min(4, n - 1):
                    identifier = f"line-{','.join(map(str, positions))}-q-{''.join(map(str, partition))}"
                    rows.append(seal(Fixture(identifier, positions, partition, matrix, "")))
    return tuple(rows)


def collision_groups(records, signature_name):
    groups = defaultdict(list)
    for fixture, data, signatures in records:
        groups[signatures[signature_name]].append((fixture, data, signatures))
    result = []
    for signature, members in sorted(groups.items(), key=lambda item: repr(item[0])):
        source_signatures = {upper(member[0].metric) for member in members}
        if len(source_signatures) > 1:
            result.append((signature, members))
    return result


def choose_collision(observer, groups):
    for signature, members in groups:
        first = members[0]
        second = next((member for member in members[1:] if member[0].metric != first[0].metric), None)
        if second is None:
            continue
        left, right = first[0], second[0]
        differing = sum(a != b for a, b in zip(upper(left.metric), upper(right.metric)))
        return seal(Collision(
            observer=observer,
            left_fixture=left.identifier,
            right_fixture=right.identifier,
            common_signature_digest=digest(signature),
            left_metric=upper(left.metric),
            right_metric=upper(right.metric),
            differing_source_pairs=differing,
            quotient_identical=first[2]["scalar"] == second[2]["scalar"],
            full_kernel_identical=first[2]["full"] == second[2]["full"],
            digest="",
        ))
    raise AssertionError(f"no {observer} collision")


def build_report() -> Report:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 673 source pin changed: {path}")
    fixtures = fixture_corpus()
    records = []
    source_axiom_checks = source_axiom_failures = 0
    quotient_axiom_checks = quotient_axiom_failures = 0
    reconstruction_failures = nonexpansion_checks = nonexpansion_failures = 0
    raw_failures = raw_bad_fixtures = shortenings = nonzero_spreads = pair_entries = 0
    phantom_candidates = []
    for fixture in fixtures:
        data = quotient_data(fixture.metric, fixture.partition)
        checks, failures = metric_axioms(fixture.metric)
        source_axiom_checks += checks
        source_axiom_failures += failures
        checks, failures = metric_axioms(data["closure"])
        quotient_axiom_checks += checks
        quotient_axiom_failures += failures
        reconstruction_failures += not data["reconstruction_exact"]
        pair_entries += len(fixture.metric) ** 2
        for i in range(len(fixture.metric)):
            for j in range(len(fixture.metric)):
                nonexpansion_checks += 1
                nonexpansion_failures += data["closure"][fixture.partition[i]][fixture.partition[j]] > fixture.metric[i][j]
        raw_failures += data["raw_triangle_failures"]
        raw_bad_fixtures += data["raw_triangle_failures"] > 0
        shortenings += data["closure_shortened_pairs"]
        nonzero_spreads += sum(value > 0 for value in data["spreads"])
        block_count = max(fixture.partition) + 1
        scalar = (fixture.partition, upper(data["closure"]))
        minima = (fixture.partition, upper(data["raw"]), tuple(
            data["minimizers"][s][t]
            for s in range(block_count) for t in range(s + 1, block_count)
        ))
        profile = (fixture.partition, tuple(
            tuple(sorted(item[2] for item in data["kernel"][s][t]))
            for s in range(block_count) for t in range(s, block_count)
        ))
        full = (fixture.partition, tuple(
            data["kernel"][s][t]
            for s in range(block_count) for t in range(block_count)
        ))
        signatures = {"scalar": scalar, "minima": minima, "profile": profile, "full": full}
        records.append((fixture, data, signatures))
        if data["closure_shortened_pairs"]:
            for i in range(block_count):
                for j in range(block_count):
                    if data["closure"][i][j] < data["raw"][i][j]:
                        path = data["paths"][i][j]
                        consecutive = tuple(data["minimizers"][a][b] for a, b in zip(path, path[1:]))
                        phantom_candidates.append((
                            data["raw"][i][j] - data["closure"][i][j],
                            fixture.identifier,
                            fixture,
                            data,
                            i,
                            j,
                            path,
                            consecutive,
                        ))
    scalar_groups = collision_groups(records, "scalar")
    minima_groups = collision_groups(records, "minima")
    profile_groups = collision_groups(records, "profile")
    full_groups = collision_groups(records, "full")
    scalar_collision = choose_collision("effective-quotient", scalar_groups)
    minima_collision = choose_collision("raw-minima-and-labelled-minimizers", minima_groups)
    profile_collision = choose_collision("unlabelled-fibre-pair-profiles", profile_groups)
    shortening, _, fixture, data, i, j, path, consecutive = max(phantom_candidates)
    phantom = seal(PhantomShortcut(
        fixture=fixture.identifier,
        source_positions=fixture.positions,
        partition=fixture.partition,
        outer_blocks=(i, j),
        direct_minimum=data["raw"][i][j],
        effective_distance=data["closure"][i][j],
        quotient_path=path,
        shortening=shortening,
        direct_minimizers=data["minimizers"][i][j],
        consecutive_minimizers=consecutive,
        no_single_source_path_asserted=True,
        digest="",
    ))
    corpus_digest = digest(tuple((row.identifier, row.positions, row.partition) for row in fixtures))
    checks = (
        source_axiom_failures == 0,
        quotient_axiom_failures == 0,
        reconstruction_failures == 0,
        nonexpansion_failures == 0,
        raw_failures > 0,
        shortenings > 0,
        len(scalar_groups) > 0,
        len(minima_groups) > 0,
        len(profile_groups) > 0,
        len(full_groups) == 0,
        not scalar_collision.full_kernel_identical,
        not minima_collision.full_kernel_identical,
        not profile_collision.full_kernel_identical,
        phantom.shortening > 0,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixtures=len(fixtures),
        source_points=sum(len(row.metric) for row in fixtures),
        source_pair_entries=pair_entries,
        source_metric_axiom_checks=source_axiom_checks,
        source_metric_axiom_failures=source_axiom_failures,
        quotient_metric_axiom_checks=quotient_axiom_checks,
        quotient_metric_axiom_failures=quotient_axiom_failures,
        kernel_reconstruction_checks=len(fixtures),
        kernel_reconstruction_failures=reconstruction_failures,
        release_nonexpansion_checks=nonexpansion_checks,
        release_nonexpansion_failures=nonexpansion_failures,
        raw_minimum_triangle_failures=raw_failures,
        fixtures_with_raw_triangle_failure=raw_bad_fixtures,
        closure_shortened_ordered_pairs=shortenings,
        nonzero_kernel_spreads=nonzero_spreads,
        scalar_quotient_collision_classes=len(scalar_groups),
        minimizer_collision_classes=len(minima_groups),
        unlabelled_profile_collision_classes=len(profile_groups),
        full_labelled_kernel_collision_classes=len(full_groups),
        selected_collisions=(scalar_collision, minima_collision, profile_collision),
        phantom_shortcut=phantom,
        corpus_digest=corpus_digest,
        full_kernel_is_conservative=True,
        full_kernel_is_nontrivial_compression_claimed=False,
        quotient_metric_is_conservative_claimed=False,
        minimum_witnesses_are_conservative_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "the-labelled-fibre-pair-kernel-is-a-conservative-reindexing-"
            "while-minimum-path-scalarization-is-a-nonexpanding-lossy-"
            "observer-whose-shortcuts-require-provenance"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "source_metrics_exact": report.source_metric_axiom_failures == 0,
        "quotient_metrics_exact": report.quotient_metric_axiom_failures == 0,
        "kernel_reconstruction_exact": report.kernel_reconstruction_failures == 0,
        "all_releases_nonexpanding": report.release_nonexpansion_failures == 0,
        "raw_minimum_failure_present": report.raw_minimum_triangle_failures > 0,
        "path_closure_shortening_present": report.closure_shortened_ordered_pairs > 0,
        "scalar_collisions_present": report.scalar_quotient_collision_classes > 0,
        "minimizer_collisions_present": report.minimizer_collision_classes > 0,
        "profile_collisions_present": report.unlabelled_profile_collision_classes > 0,
        "full_kernel_collision_absent": report.full_labelled_kernel_collision_classes == 0,
        "full_kernel_baseline_conservative": report.full_kernel_is_conservative,
        "full_kernel_not_called_compression": not report.full_kernel_is_nontrivial_compression_claimed,
        "scalar_not_called_conservative": not report.quotient_metric_is_conservative_claimed,
        "minimizers_not_called_conservative": not report.minimum_witnesses_are_conservative_claimed,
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
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.full_kernel_is_conservative,
        report.full_labelled_kernel_collision_classes == 0,
        report.scalar_quotient_collision_classes > 0,
        report.raw_minimum_triangle_failures > 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 673 finite metric correspondence fold")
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
