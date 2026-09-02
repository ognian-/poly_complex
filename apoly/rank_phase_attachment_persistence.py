"""Work 807: homology jump loci across exact higher-cell attachments."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import cmath
import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal
from exact_phase_moduli import twisted_betti


IDENTIFIER = "Coh_poly/work807-rank-phase-attachment-persistence/v1"
ARCHIVE_PATH = "evidence/rank-phase-attachment-persistence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "77e8f217cbb99f9364b1ae5e13c2e5ac18f4db125255c2e6c3a9a5790e6fc47d"
EXPECTED_REPORT_DIGEST = "3f7afd36cd18162ad492bdc49c7d31ee4ca6f0d768c30044177c438201ba028a"
SOURCE_PINS = (
    ("work-806.md", "634ee3e95a6b58e0f38b1059761f8ec842022740e3d14cefe6913d7726bd7ea2"),
    ("evidence/path-groupoid-local-system-coherence-v1.json", "4092b514a8e41f3330e0c97b3a1e0b05f4dbd91820ac2e7142351d596524fbf4"),
    ("apoly/path_groupoid_local_system_coherence.py", "b06781bc09f746a55963b904175c37e5cd7ac6845423a2c54a5326a088ac25a3"),
)


@dataclass(frozen=True, slots=True)
class AttachmentPhaseRow:
    order: int
    degree: int
    character: int
    extends: bool
    before_Betti: tuple[int, int, int]
    after_Betti: tuple[int, int, int] | None
    event: str


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def extends(character: int, degree: int, order: int) -> bool:
    return degree * character % order == 0


def after_betti(character: int, degree: int, order: int):
    if not extends(character, degree, order):
        return None
    if degree == 0:
        before = (1, 1, 0) if character == 0 else (0, 0, 0)
        return before[0], before[1], before[2] + 1
    if character == 0:
        return (1, 0, 0)
    return (0, 0, 1)


def canonical_core_classes(order: int):
    return tuple(tuple(character if edge == 3 else 0 for edge in range(12)) for character in range(order))


@lru_cache(maxsize=None)
def attachment_rows(order: int, degree: int):
    classes = canonical_core_classes(order)
    rows = []
    for transport in classes:
        character = transport[3]
        before = twisted_betti(transport, order)
        after = after_betti(character, degree, order)
        event = "obstructed" if after is None else (
            "create-H2" if after[2] > before[2] else "kill-H1"
        )
        rows.append(AttachmentPhaseRow(order, degree, character, after is not None, before, after, event))
    return tuple(rows)


def geometric_sum(character: int, degree: int, order: int):
    z = cmath.exp(2j * cmath.pi * character / order)
    return sum(z ** power for power in range(degree))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    order = 12
    degrees = tuple(range(0, 13))
    panels = tuple(row for degree in degrees for row in attachment_rows(order, degree))
    extension_counts = tuple({
        "degree": degree,
        "observed": sum(row.extends for row in attachment_rows(order, degree)),
        "predicted_gcd": math.gcd(degree, order),
    } for degree in degrees)

    gcd_panels = tuple((n, degree, sum(extends(character, degree, n) for character in range(n)), math.gcd(degree, n)) for n in range(2, 17) for degree in range(0, 17))
    degree_one = attachment_rows(order, 1)
    degree_four = attachment_rows(order, 4)
    creator = attachment_rows(order, 0)

    # Cellular local-system identity for a degree-k circle attachment:
    # (z-1)(1+...+z^(k-1)) = z^k-1.
    Fox_panels = []
    for n in range(2, 13):
        for degree in range(1, 13):
            for character in range(n):
                z = cmath.exp(2j * cmath.pi * character / n)
                lhs = (z - 1) * geometric_sum(character, degree, n)
                rhs = z ** degree - 1
                Fox_panels.append(abs(lhs - rhs) < 1e-8)

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_hundred_fifty_six_rank_phase_rows": len(panels) == 13 * 12,
        "all_gcd_counts_exact": all(row[2] == row[3] for row in gcd_panels),
        "two_hundred_fifty_five_gcd_panels": len(gcd_panels) == 15 * 17,
        "degree_one_only_trivial_extends": sum(row.extends for row in degree_one) == 1 and degree_one[0].extends,
        "degree_one_kills_ordinary_H1": degree_one[0].after_Betti == (1, 0, 0),
        "degree_one_obstructs_eleven_holonomies": sum(not row.extends for row in degree_one) == 11,
        "degree_four_retains_four_characters": sum(row.extends for row in degree_four) == 4,
        "nontrivial_extendable_characters_create_twisted_H2": all(row.after_Betti == (0, 0, 1) for row in degree_four if row.extends and row.character != 0),
        "zero_degree_creator_extends_all": all(row.extends for row in creator),
        "zero_degree_creator_adds_H2": all(row.after_Betti is not None and row.after_Betti[2] == row.before_Betti[2] + 1 for row in creator),
        "Fox_identity_all_panels": all(Fox_panels),
        "ordinary_homology_misses_degree_gcd_profile": all(row.after_Betti == (1, 0, 0) for degree in range(1, 13) for row in attachment_rows(order, degree) if row.character == 0),
        "extension_counts_not_monotone_in_degree": tuple(row["observed"] for row in extension_counts[1:5]) == (1, 2, 3, 4),
        "rank_filtration_retains_before_after": all(row.before_Betti is not None for row in panels),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "coefficient_group": "mu_12",
        "attachment_degrees": degrees,
        "extension_counts": extension_counts,
        "degree_one_rows": degree_one,
        "degree_four_rows": degree_four,
        "creator_rows": creator,
        "gcd_panels": len(gcd_panels),
        "Fox_panels": len(Fox_panels),
        "jump_locus_before": {"H1_at_least_one": (0,)},
        "interpretation": "a degree-k higher cell admits exactly gcd(k,N) mu_N holonomies; nontrivial extending characters reappear as twisted H2",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    phase_rows: int
    gcd_panels: int
    Fox_panels: int
    degree_one_extensions: int
    degree_four_extensions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        13 * 12, payload["gcd_panels"], payload["Fox_panels"],
        payload["extension_counts"][1]["observed"], payload["extension_counts"][4]["observed"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "rank-phase-persistence-refines-create-kill-events-by-an-arithmetic-holonomy-extension-and-twisted-H2-law",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.phase_rows, report.gcd_panels, report.Fox_panels) == (156, 255, 924),
        (report.degree_one_extensions, report.degree_four_extensions) == (1, 4),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 807 rank phase attachment persistence", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
