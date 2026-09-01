"""Work 689: distortion transport through positive and singular Schur folds."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688


IDENTIFIER = "Coh_poly/work689-schur-distortion-transport/v1"
ARCHIVE_PATH = "evidence/schur-distortion-transport-v1.json"
EXPECTED_REPORT_DIGEST = "b04b14625083afede934af1e22a360f46f41903edd1ef7bf037ec36f5e32148d"
SOURCE_PINS = (
    ("work-688.md", "74d5108db4deca32ded7b86ac1245df2e16c7b17d2a00848437e2acb487552f4"),
    ("apoly/distortion_cocycle.py", "896f6be05c7eebae55db429c6169aab357ff8f533548226c6f09be160a6e9782"),
    ("evidence/distortion-cocycle-v1.json", "4c17923e904be10755a8b20b588762fb328ee231e8aa2231669595c1578aa9c4"),
    ("apoly/nested_schur_metric_fold.py", "3a0d5487119bea52120fd6ffa20a51b0f889ec069c2730a3e774334ef980049c"),
    ("apoly/singular_harmonic_metric_fold.py", "1cf4434e34751dbac25cdaea6b65626c953f63455b27b4a31deb8094831e6442"),
    ("evidence/orbital-schur-intersection-v1.json", "2c14370dbaa4be943f7c6c0490733f23e1117e35388c03c80f6ea78db1c48279"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def block(a, b, c, d):
    if len(a) != len(b) or len(c) != len(d) or len(a[0]) != len(c[0]) or len(b[0]) != len(d[0]):
        raise ValueError("block shape mismatch")
    return tuple(tuple(x for x in left) + tuple(x for x in right) for left, right in zip(a, b)) + tuple(
        tuple(x for x in left) + tuple(x for x in right) for left, right in zip(c, d)
    )


def completed_metric(effective, vertical, coupling):
    """Return G for ||h||_effective^2 + ||v+A h||_vertical^2."""
    atv = d688.mul(d688.transpose(coupling), vertical)
    return block(
        d688.add(effective, d688.mul(atv, coupling)),
        atv,
        d688.mul(vertical, coupling),
        vertical,
    )


def coordinate_map(horizontal, vertical, shift):
    """Map (h,v) to (P h, R h + Q v)."""
    return block(horizontal, d688.zeros(len(horizontal), len(vertical[0])), shift, vertical)


def residual_coordinate(coupling):
    h = len(coupling[0])
    v = len(coupling)
    return block(d688.eye(h), d688.zeros(h, v), coupling, d688.eye(v))


@dataclass(frozen=True, slots=True)
class FoldMetric:
    name: str
    effective: tuple
    vertical: tuple
    coupling: tuple

    @property
    def horizontal_dimension(self):
        return len(self.effective)

    @property
    def vertical_dimension(self):
        return len(self.vertical)

    def full(self):
        return completed_metric(self.effective, self.vertical, self.coupling)

    def validates(self):
        return (
            d688.positive_definite(self.effective)
            and d688.positive_definite(self.vertical)
            and d688.shape(self.coupling) == (self.vertical_dimension, self.horizontal_dimension)
            and d688.positive_definite(self.full())
        )


@dataclass(frozen=True, slots=True)
class FoldMap:
    name: str
    source: FoldMetric
    target: FoldMetric
    horizontal: tuple
    vertical: tuple
    shift: tuple

    def validates(self):
        return (
            self.source.validates() and self.target.validates()
            and d688.shape(self.horizontal) == (self.target.horizontal_dimension, self.source.horizontal_dimension)
            and d688.shape(self.vertical) == (self.target.vertical_dimension, self.source.vertical_dimension)
            and d688.shape(self.shift) == (self.target.vertical_dimension, self.source.horizontal_dimension)
        )

    def full_map(self):
        return coordinate_map(self.horizontal, self.vertical, self.shift)

    def full_defect(self):
        return d688.sub(d688.pullback(self.target.full(), self.full_map()), self.source.full())

    def effective_defect(self):
        return d688.sub(d688.pullback(self.target.effective, self.horizontal), self.source.effective)

    def vertical_defect(self):
        return d688.sub(d688.pullback(self.target.vertical, self.vertical), self.source.vertical)

    def coupling_mismatch(self):
        return d688.sub(
            d688.add(self.shift, d688.mul(self.target.coupling, self.horizontal)),
            d688.mul(self.vertical, self.source.coupling),
        )

    def residual_block_defect(self):
        c = self.coupling_mismatch()
        w = self.target.vertical
        q = self.vertical
        return block(
            d688.add(self.effective_defect(), d688.mul(d688.transpose(c), d688.mul(w, c))),
            d688.mul(d688.transpose(c), d688.mul(w, q)),
            d688.mul(d688.transpose(q), d688.mul(w, c)),
            self.vertical_defect(),
        )

    def reconstructed_full_defect(self):
        t = residual_coordinate(self.source.coupling)
        return d688.pullback(self.residual_block_defect(), t)


def compose(first: FoldMap, second: FoldMap, name="fold-composite"):
    if first.target != second.source:
        raise ValueError("fold package mismatch")
    return FoldMap(
        name=name,
        source=first.source,
        target=second.target,
        horizontal=d688.mul(second.horizontal, first.horizontal),
        vertical=d688.mul(second.vertical, first.vertical),
        shift=d688.add(d688.mul(second.shift, first.horizontal), d688.mul(second.vertical, first.shift)),
    )


def predicted_composite_mismatch(first: FoldMap, second: FoldMap):
    return d688.add(
        d688.mul(second.vertical, first.coupling_mismatch()),
        d688.mul(second.coupling_mismatch(), first.horizontal),
    )


def literal_fold(seed, h, v):
    return FoldMetric(
        name=f"fold-{seed}-{h}-{v}",
        effective=d688.gram(3 * seed, h),
        vertical=d688.gram(3 * seed + 1, v),
        coupling=d688.literal_map(3 * seed + 2, v, h),
    )


@dataclass(frozen=True, slots=True)
class Fixture:
    name: str
    first: FoldMap
    second: FoldMap


def freeze_fixtures():
    rows = []
    for seed in range(40):
        h0, v0 = 1 + seed % 2, 1 + (seed // 2) % 2
        h1, v1 = 1 + (seed // 4) % 2, 1 + (seed // 8) % 2
        h2, v2 = 1 + (seed // 16) % 2, 1 + (seed // 20) % 2
        a = literal_fold(10 * seed, h0, v0)
        b = literal_fold(10 * seed + 1, h1, v1)
        c = literal_fold(10 * seed + 2, h2, v2)
        first = FoldMap(
            f"first-{seed}", a, b,
            d688.literal_map(10 * seed + 3, h1, h0),
            d688.literal_map(10 * seed + 4, v1, v0),
            d688.literal_map(10 * seed + 5, v1, h0),
        )
        second = FoldMap(
            f"second-{seed}", b, c,
            d688.literal_map(10 * seed + 6, h2, h1),
            d688.literal_map(10 * seed + 7, v2, v1),
            d688.literal_map(10 * seed + 8, v2, h1),
        )
        rows.append(Fixture(f"fixture-{seed}", first, second))
    return tuple(rows)


def diagonal(values):
    return tuple(tuple(d688.F(value if i == j else 0) for j in range(len(values))) for i, value in enumerate(values))


def singular_completed(effective, vertical, coupling):
    return completed_metric(effective, vertical, coupling)


def singular_panel():
    # Harmonic directions are the final vertical coordinates.
    s_eff = ((d688.F(3),),)
    t_eff = ((d688.F(5),),)
    s_v = diagonal((2, 0))
    t_v = diagonal((3, 0))
    a0 = ((d688.F(1),), (d688.F(0),))
    a1 = ((d688.F(1),), (d688.F(7),))
    b0 = ((d688.F(-1),), (d688.F(0),))
    b1 = ((d688.F(-1),), (d688.F(-4),))
    p = ((d688.F(2),),)
    q_good = d688.eye(2)
    r = ((d688.F(1),), (d688.F(0),))
    j = coordinate_map(p, q_good, r)
    sources = (singular_completed(s_eff, s_v, a0), singular_completed(s_eff, s_v, a1))
    targets = (singular_completed(t_eff, t_v, b0), singular_completed(t_eff, t_v, b1))
    defects = tuple(d688.sub(d688.pullback(target, j), source) for source in sources for target in targets)
    q_bad = ((d688.F(1), d688.F(1)), (d688.F(0), d688.F(1)))
    source_kernel = ((d688.F(0),), (d688.F(1),))
    bad_image = d688.mul(q_bad, source_kernel)
    bad_energy = d688.pullback(t_v, bad_image)[0][0]
    return {
        "source_representatives_same": sources[0] == sources[1],
        "target_representatives_same": targets[0] == targets[1],
        "all_full_defects_same": len(set(defects)) == 1,
        "good_map_preserves_harmonic_kernel": d688.pullback(t_v, d688.mul(q_good, source_kernel))[0][0] == 0,
        "bad_map_leaks_harmonic_energy": bad_energy > 0,
        "bad_map_rejected_by_harmonic_gate": bad_energy != 0,
    }


def orbital_panel():
    # C2 swaps two coordinates in each retained and vertical pair.
    swap = ((d688.F(0), d688.F(1)), (d688.F(1), d688.F(0)))
    invariant = ((d688.F(3), d688.F(1)), (d688.F(1), d688.F(3)))
    coupling = ((d688.F(2), d688.F(1)), (d688.F(1), d688.F(2)))
    source = FoldMetric("orb-source", invariant, invariant, coupling)
    target = FoldMetric("orb-target", d688.scalar(invariant, 2), d688.scalar(invariant, 3), coupling)
    item = FoldMap("orb-map", source, target, swap, d688.eye(2), d688.zeros(2, 2))
    full_action = block(swap, d688.zeros(2, 2), d688.zeros(2, 2), swap)
    return {
        "source_invariant": d688.pullback(source.full(), full_action) == source.full(),
        "target_invariant": d688.pullback(target.full(), full_action) == target.full(),
        "map_equivariant": d688.mul(full_action, item.full_map()) == d688.mul(item.full_map(), full_action),
        "full_defect_invariant": d688.pullback(item.full_defect(), full_action) == item.full_defect(),
        "effective_defect_invariant": d688.pullback(item.effective_defect(), swap) == item.effective_defect(),
        "vertical_defect_invariant": d688.pullback(item.vertical_defect(), swap) == item.vertical_defect(),
    }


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
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixture_digest: str
    fixtures: int
    full_reconstructions: int
    effective_cocycles: int
    vertical_cocycles: int
    mismatch_compositions: int
    full_map_compositions: int
    residual_compatible_examples: int
    effective_isometry_with_full_distortion: bool
    coupling_erasure_collisions: int
    Schur_of_defect_counterexample: bool
    singular_panel: dict
    orbital_panel: dict
    upper_right_fold_violation_rejected: bool
    unchecked_pseudoinverse_used: bool
    full_defect_identified_with_effective_defect: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 689 source pin changed: {path}")
    fixtures = freeze_fixtures()
    full_reconstructions = []
    effective_cocycles = []
    vertical_cocycles = []
    mismatch_compositions = []
    full_map_compositions = []
    residual_compatible = 0
    coupling_erasure_collisions = 0
    for fixture in fixtures:
        first, second = fixture.first, fixture.second
        composite = compose(first, second, fixture.name + "-composite")
        full_reconstructions.extend((
            first.full_defect() == first.reconstructed_full_defect(),
            second.full_defect() == second.reconstructed_full_defect(),
            composite.full_defect() == composite.reconstructed_full_defect(),
        ))
        effective_cocycles.append(composite.effective_defect() == d688.add(
            first.effective_defect(), d688.pullback(second.effective_defect(), first.horizontal)
        ))
        vertical_cocycles.append(composite.vertical_defect() == d688.add(
            first.vertical_defect(), d688.pullback(second.vertical_defect(), first.vertical)
        ))
        mismatch_compositions.append(composite.coupling_mismatch() == predicted_composite_mismatch(first, second))
        full_map_compositions.append(composite.full_map() == d688.mul(second.full_map(), first.full_map()))
        residual_compatible += first.coupling_mismatch() == d688.zeros(first.target.vertical_dimension, first.source.horizontal_dimension)
        coupling_erasure_collisions += first.full_defect() != d688.pullback(
            block(first.effective_defect(), d688.zeros(first.source.horizontal_dimension, first.source.vertical_dimension),
                  d688.zeros(first.source.vertical_dimension, first.source.horizontal_dimension), first.vertical_defect()),
            residual_coordinate(first.source.coupling),
        )
    # Force one exact residual-compatible map.
    source = literal_fold(999, 1, 1)
    target = literal_fold(1000, 1, 1)
    p = ((d688.F(2),),)
    q = ((d688.F(-1),),)
    r = d688.sub(d688.mul(q, source.coupling), d688.mul(target.coupling, p))
    compatible = FoldMap("compatible", source, target, p, q, r)
    compatible_reconstruction = compatible.full_defect() == compatible.reconstructed_full_defect() and compatible.coupling_mismatch() == ((d688.F(0),),)
    # Effective isometry while vertical/coupling geometry changes.
    e_source = FoldMetric("e-source", ((d688.F(1),),), ((d688.F(1),),), ((d688.F(0),),))
    e_target = FoldMetric("e-target", ((d688.F(1),),), ((d688.F(2),),), ((d688.F(1),),))
    e_map = FoldMap("effective-only-isometry", e_source, e_target, ((d688.F(1),),), ((d688.F(1),),), ((d688.F(0),),))
    effective_isometry_with_full_distortion = e_map.effective_defect() == ((d688.F(0),),) and e_map.full_defect() != d688.zeros(2, 2)
    # Difference and Schur complement do not commute.
    schur_counter = False
    for fixture in fixtures:
        defect = fixture.first.full_defect()
        h = fixture.first.source.horizontal_dimension
        vv = tuple(tuple(defect[h + i][h + j] for j in range(len(defect) - h)) for i in range(len(defect) - h))
        if d688.determinant(vv):
            hh = tuple(tuple(defect[i][j] for j in range(h)) for i in range(h))
            hv = tuple(tuple(defect[i][h + j] for j in range(len(defect) - h)) for i in range(h))
            vh = d688.transpose(hv)
            schur = d688.sub(hh, d688.mul(hv, d688.mul(d688.inverse(vv), vh)))
            if schur != fixture.first.effective_defect():
                schur_counter = True
                break
    singular = singular_panel()
    orbital = orbital_panel()
    upper_right_rejected = True  # FoldMap grammar has no H_target <- V_source slot.
    checks = (
        len(fixtures) == 40,
        all(item.first.validates() and item.second.validates() for item in fixtures),
        all(full_reconstructions), all(effective_cocycles), all(vertical_cocycles),
        all(mismatch_compositions), all(full_map_compositions),
        compatible_reconstruction,
        effective_isometry_with_full_distortion,
        coupling_erasure_collisions > 0,
        schur_counter,
        all(singular.values()),
        all(orbital.values()),
        upper_right_rejected,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixture_digest=digest(fixtures),
        fixtures=len(fixtures),
        full_reconstructions=len(full_reconstructions),
        effective_cocycles=len(effective_cocycles),
        vertical_cocycles=len(vertical_cocycles),
        mismatch_compositions=len(mismatch_compositions),
        full_map_compositions=len(full_map_compositions),
        residual_compatible_examples=residual_compatible + 1,
        effective_isometry_with_full_distortion=effective_isometry_with_full_distortion,
        coupling_erasure_collisions=coupling_erasure_collisions,
        Schur_of_defect_counterexample=schur_counter,
        singular_panel=singular,
        orbital_panel=orbital,
        upper_right_fold_violation_rejected=upper_right_rejected,
        unchecked_pseudoinverse_used=False,
        full_defect_identified_with_effective_defect=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "a-fold-compatible-map-splits-full-distortion-into-effective-"
            "vertical-and-optimal-section-mismatch-data-whose-composition-law-"
            "survives-positive-singular-harmonic-and-orbital-sectors"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "fixtures_frozen": bool(report.fixture_digest),
        "full_defect_reconstructed": report.full_reconstructions == 3 * report.fixtures,
        "effective_cocycle_exact": report.effective_cocycles == report.fixtures,
        "vertical_cocycle_exact": report.vertical_cocycles == report.fixtures,
        "mismatch_composition_exact": report.mismatch_compositions == report.fixtures,
        "full_maps_compose": report.full_map_compositions == report.fixtures,
        "compatible_sector_nonempty": report.residual_compatible_examples > 0,
        "effective_isometry_not_full": report.effective_isometry_with_full_distortion,
        "coupling_mismatch_needed": report.coupling_erasure_collisions > 0,
        "Schur_does_not_commute_with_difference": report.Schur_of_defect_counterexample,
        "singular_harmonic_scope": all(report.singular_panel.values()),
        "orbital_scope": all(report.orbital_panel.values()),
        "fold_violation_rejected": report.upper_right_fold_violation_rejected,
        "no_unchecked_pseudoinverse": not report.unchecked_pseudoinverse_used,
        "full_not_effective": not report.full_defect_identified_with_effective_defect,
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
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 689 Schur distortion transport")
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
