"""Work 346: Work2/surface-Fox as the Swan-zero specialization.

For wild rows the Swan term is recorded only as a class in K_0 of finite
coefficient spaces, with Euler value -Swan.  No differential or new chain
complex is inferred from that numerical class.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import wild_gos_euler as gos
from . import surface_hurwitz_fox as fox
from . import finite_constructible_pushforward as finite_sheaf


IDENTIFIER = "Coh_poly/work346-tame-fox-conductor-specialization/v1"
EXPECTED_REPORT_DIGEST = "9c018cd45ebbbdb5a781c20220280e4d6b28ef5f80b43682c2002be540a01c8e"
SOURCE_PINS = (
    ("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda", gos.IDENTIFIER, gos.EXPECTED_REPORT_DIGEST),
    ("apoly/surface_hurwitz_fox.py", "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302", fox.IDENTIFIER, fox.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FoxSpecialization:
    name: str
    degree: int
    target_genus: int
    branch_count: int
    homology: tuple[int, int, int]
    fox_euler: int
    punctured_local_system_euler: int
    branch_invariant_correction: int
    reconstructed_source_euler: int
    declared_source_euler: int
    swan: int
    exact_swan_zero_face: bool


def _fox_rows(report):
    rows = []
    for panel in report.panels:
        branch_permutations = panel.generator_permutations[2 * panel.target_genus:]
        branch_orbits = sum(len(finite_sheaf.cycles_of(permutation))
                            for permutation in branch_permutations)
        fox_euler = panel.homology[0] - panel.homology[1] + panel.homology[2]
        punctured = panel.degree * (2 - 2 * panel.target_genus - panel.branch_count)
        source = 2 - 2 * panel.source_genus
        rows.append(FoxSpecialization(
            panel.name, panel.degree, panel.target_genus, panel.branch_count,
            panel.homology, fox_euler, punctured, branch_orbits,
            fox_euler + branch_orbits, source, 0,
            fox_euler == punctured and fox_euler + branch_orbits == source,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class K0SwanCorrection:
    name: str
    degree: int
    break_or_profile: str
    topological_punctured_euler: int
    even_rank: int
    odd_rank: int
    k0_euler: int
    gos_lisse_euler: int
    branch_invariant_correction: int
    corrected_total: int
    source_euler: int
    exact: bool
    literal_chain_complex_supplied: bool
    topological_surface_model_claimed: bool


def _wild_rows(covers):
    rows = []
    for cover in covers:
        if not cover.total_swan:
            continue
        topological = cover.degree * cover.etale_locus_euler
        correction = -cover.total_swan
        rows.append(K0SwanCorrection(
            cover.name, cover.degree, cover.equation, topological,
            0, cover.total_swan, correction, cover.lisse_compact_euler,
            cover.branch_stalk_euler,
            topological + correction + cover.branch_stalk_euler,
            cover.source_euler,
            topological + correction == cover.lisse_compact_euler and
            topological + correction + cover.branch_stalk_euler == cover.source_euler,
            False, False,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ShadowTwin:
    left: str
    right: str
    same_topological_shadow: bool
    same_branch_correction: bool
    different_k0_correction: bool
    different_total: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    fox_rows: tuple[FoxSpecialization, ...]
    wild_rows: tuple[K0SwanCorrection, ...]
    twins: tuple[ShadowTwin, ...]
    attacks: tuple[Attack, ...]
    exact_fox_rows: int
    exact_wild_k0_rows: int
    new_chain_complexes_claimed: int
    wild_surface_models_claimed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    gos_report, fox_report = gos.self_check(), fox.self_check()
    tame_rows = _fox_rows(fox_report)
    wild_rows = _wild_rows(gos_report.covers)
    by_name = {row.name: row for row in wild_rows}
    pairs = (("AS-p2-m1", "AS-p2-m3"), ("AS-p3-m1", "AS-p3-m4"),
             ("AS-p5-m1", "AS-p5-m4"))
    twins = tuple(ShadowTwin(
        left, right,
        by_name[left].topological_punctured_euler == by_name[right].topological_punctured_euler,
        by_name[left].branch_invariant_correction == by_name[right].branch_invariant_correction,
        by_name[left].k0_euler != by_name[right].k0_euler,
        by_name[left].source_euler != by_name[right].source_euler,
    ) for left, right in pairs)
    attacks = (
        Attack("fox-sees-swan", "reuse an ordinary surface Fox matrix in the wild row",
               all(not row.topological_surface_model_claimed for row in wild_rows),
               "wild correction is retained only as a K0 class"),
        Attack("k0-class-is-chain", "turn an Euler correction into a zero-differential complex",
               all(not row.literal_chain_complex_supplied for row in wild_rows),
               "no differential or cohomology groups are supplied"),
        Attack("work2-not-recovered", "treat the new theorem as unrelated to Work2",
               all(row.exact_swan_zero_face for row in tame_rows),
               "all eight literal surface-Fox panels are exact Swan-zero rows"),
        Attack("topology-separates-wild-twins", "classify wild covers by punctured surface and stalk rank",
               all(row.same_topological_shadow and row.same_branch_correction and
                   row.different_k0_correction and row.different_total for row in twins),
               "three twin pairs share the ordinary shadow but not Swan"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        gos_report.digest == SOURCE_PINS[0][3], fox_report.digest == SOURCE_PINS[1][3],
        len(tame_rows) == 8, len(wild_rows) == 9,
        all(row.exact_swan_zero_face for row in tame_rows),
        all(row.exact for row in wild_rows), len(twins) == 3,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1] and checks[2],
        tame_rows, wild_rows, twins, attacks,
        sum(row.exact_swan_zero_face for row in tame_rows),
        sum(row.exact for row in wild_rows),
        sum(row.literal_chain_complex_supplied for row in wild_rows),
        sum(row.topological_surface_model_claimed for row in wild_rows),
        sum(not check for check in checks),
        "the Work2/surface-Fox carrier is exactly the Swan-zero face; wild covers require an additional conductor class that is not promoted to a chain complex without a differential",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.fox_rows) == report.exact_fox_rows == 8
        and len(report.wild_rows) == report.exact_wild_k0_rows == 9
        and len(report.twins) == 3 and len(report.attacks) == 4
        and report.new_chain_complexes_claimed == 0
        and report.wild_surface_models_claimed == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 346 tame Fox conductor specialization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
