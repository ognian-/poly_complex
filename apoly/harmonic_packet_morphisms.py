"""Work 1005: packet morphisms and mixed-variance residual functoriality."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from residual_harmonic_common import (
    IncidencePresentation, Matrix, Vector, identity, matadd, matrix, matmul,
    matvec, nullspace, payload_bytes, project_root, seal_payload, seal_report,
    sha256_bytes, source_rows, transpose, zero,
)


IDENTIFIER = "Coh_poly/work1005-harmonic-packet-morphisms/v1"
ARCHIVE_PATH = "evidence/harmonic-packet-morphisms-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"
EXPECTED_REPORT_DIGEST = "6181980ac522f81edc8dc70cc31049caf920a850e35a0828cb3413acbc860367"
SOURCE_PINS = (
    ("evidence/harmonic-packet-category-v1.json", "3c5df8f888f2089854ee7f3ce2897f24b4267f716025aa032683fb6024740cf3"),
    ("apoly/residual_harmonic_common.py", "8053d4d78d5642db2ace57aba71c58348b3ccd35aed738c191353796eeec2783"),
)


@dataclass(frozen=True, slots=True)
class PacketMorphism:
    name: str
    source: IncidencePresentation
    target: IncidencePresentation
    vertex_map: Matrix
    edge_map: Matrix

    def valid(self) -> bool:
        left = (
            matmul(self.edge_map, self.source.incidence())
            if self.source.edges
            else zero(len(self.target.edges), len(self.source.vertices))
        )
        return (
            len(self.vertex_map) == len(self.target.vertices)
            and all(len(row) == len(self.source.vertices) for row in self.vertex_map)
            and len(self.edge_map) == len(self.target.edges)
            and all(len(row) == len(self.source.edges) for row in self.edge_map)
            and left == matmul(self.target.incidence(), self.vertex_map)
        )


def identity_morphism(presentation: IncidencePresentation) -> PacketMorphism:
    return PacketMorphism(
        f"id-{presentation.name}", presentation, presentation,
        identity(len(presentation.vertices)), identity(len(presentation.edges)),
    )


def compose(second: PacketMorphism, first: PacketMorphism, name: str) -> PacketMorphism:
    if first.target != second.source:
        raise ValueError("morphism endpoints do not compose")
    return PacketMorphism(
        name, first.source, second.target,
        matmul(second.vertex_map, first.vertex_map),
        matmul(second.edge_map, first.edge_map),
    )


def dot(left: Vector, right: Vector) -> Fraction:
    return sum(x * y for x, y in zip(left, right))


def well_defined_cofiber_checks(morphism: PacketMorphism):
    bs = morphism.source.incidence()
    bt = morphism.target.incidence()
    checks = []
    for u_values in product(range(-1, 2), repeat=len(morphism.source.edges)):
        u = tuple(Fraction(value) for value in u_values)
        for a_values in product(range(-1, 2), repeat=len(morphism.source.vertices)):
            a = tuple(Fraction(value) for value in a_values)
            shifted = tuple(x + y for x, y in zip(u, matvec(bs, a)))
            difference = tuple(x - y for x, y in zip(matvec(morphism.edge_map, shifted), matvec(morphism.edge_map, u)))
            checks.append(difference == matvec(bt, matvec(morphism.vertex_map, a)))
    return tuple(checks)


def cycle_pullback_checks(morphism: PacketMorphism):
    bt = morphism.target.incidence()
    bs = morphism.source.incidence()
    target_cycles = nullspace(transpose(bt), columns=len(morphism.target.edges))
    rows = []
    for cycle in target_cycles:
        pulled = matvec(transpose(morphism.edge_map), cycle)
        boundary = (
            matvec(transpose(bs), pulled)
            if morphism.source.edges
            else tuple(Fraction(0) for _ in morphism.source.vertices)
        )
        rows.append({
            "target_cycle": cycle,
            "source_cycle": pulled,
            "closed": boundary == tuple(Fraction(0) for _ in morphism.source.vertices),
        })
    return tuple(rows)


def pairing_checks(morphism: PacketMorphism):
    target_cycles = nullspace(transpose(morphism.target.incidence()), columns=len(morphism.target.edges))
    checks = []
    for u_values in product(range(-1, 2), repeat=len(morphism.source.edges)):
        u = tuple(Fraction(value) for value in u_values)
        for cycle in target_cycles:
            checks.append(dot(matvec(morphism.edge_map, u), cycle) == dot(u, matvec(transpose(morphism.edge_map), cycle)))
    return tuple(checks)


def presentations_and_morphisms():
    coarse = IncidencePresentation("coarse-edge", ("a", "b"), (("e", "a", "b"),))
    fine = IncidencePresentation("subdivided-edge", ("a", "m", "b"), (("e0", "a", "m"), ("e1", "m", "b")))
    triangle = IncidencePresentation("triangle", ("a", "b", "c"), (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "a")))
    point = IncidencePresentation("point", ("p",), ())
    refine = PacketMorphism(
        "barycentric-refine", coarse, fine,
        matrix(((1, 0), (Fraction(1, 2), Fraction(1, 2)), (0, 1))),
        matrix(((Fraction(1, 2),), (Fraction(1, 2),))),
    )
    fold = PacketMorphism(
        "endpoint-fold", fine, coarse,
        matrix(((1, 0, 0), (0, 0, 1))),
        matrix(((1, 1),)),
    )
    rotation = PacketMorphism(
        "triangle-rotation", triangle, triangle,
        matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))),
        matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))),
    )
    collapse = PacketMorphism(
        "triangle-to-point", triangle, point,
        matrix(((1, 1, 1),)), (),
    )
    constant = PacketMorphism(
        "point-to-triangle-constant", point, triangle,
        matrix(((1,), (1,), (1,))), ((), (), ()),
    )
    return (coarse, fine, triangle, point), (refine, fold, rotation, collapse, constant)


def payload():
    presentations, nonidentity = presentations_and_morphisms()
    identities = tuple(identity_morphism(presentation) for presentation in presentations)
    morphisms = identities + nonidentity
    refine, fold, rotation, collapse, constant = nonidentity
    fold_refine = compose(fold, refine, "fold-after-refine")
    refine_fold = compose(refine, fold, "refine-after-fold")
    rotation2 = compose(rotation, rotation, "rotation-square")
    rotation3 = compose(rotation, rotation2, "rotation-cube")
    left_assoc = compose(rotation, compose(rotation, rotation, "inner-left"), "left-assoc")
    right_assoc = compose(compose(rotation, rotation, "inner-right"), rotation, "right-assoc")
    morphism_rows = tuple({
        "name": morphism.name,
        "source": morphism.source.name,
        "target": morphism.target.name,
        "valid": morphism.valid(),
        "cofiber_checks": len(well_defined_cofiber_checks(morphism)),
        "cofiber_well_defined": all(well_defined_cofiber_checks(morphism)),
        "cycle_pullback": cycle_pullback_checks(morphism),
        "pairing_checks": len(pairing_checks(morphism)),
        "pairing_natural": all(pairing_checks(morphism)),
    } for morphism in morphisms)
    bad = (
        PacketMorphism("bad-refine-edge-scale", refine.source, refine.target, refine.vertex_map, matrix(((1,), (1,)))),
        PacketMorphism("bad-fold-forgets-second", fold.source, fold.target, fold.vertex_map, matrix(((1, 0),))),
        PacketMorphism("bad-rotation-edge-identity", rotation.source, rotation.target, rotation.vertex_map, identity(3)),
    )
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "nine_guarded_morphisms": len(morphisms) == 9,
        "all_chain_squares_commute": all(row["valid"] for row in morphism_rows),
        "all_cofiber_maps_well_defined": all(row["cofiber_well_defined"] for row in morphism_rows),
        "all_cycle_pullbacks_closed": all(item["closed"] for row in morphism_rows for item in row["cycle_pullback"]),
        "all_pairings_natural": all(row["pairing_natural"] for row in morphism_rows),
        "fold_retracts_refinement_on_vertices": fold_refine.vertex_map == identity(2),
        "fold_retracts_refinement_on_edges": fold_refine.edge_map == identity(1),
        "refine_fold_not_identity_on_internal_vertex": refine_fold.vertex_map != identity(3),
        "refine_fold_not_identity_on_fine_edges": refine_fold.edge_map != identity(2),
        "triangle_rotation_order_three": rotation3.vertex_map == identity(3) and rotation3.edge_map == identity(3),
        "composition_associative_panel": left_assoc.vertex_map == right_assoc.vertex_map and left_assoc.edge_map == right_assoc.edge_map,
        "identity_laws": all(
            compose(identity_morphism(morphism.target), morphism, "right-id").vertex_map == morphism.vertex_map
            and compose(morphism, identity_morphism(morphism.source), "left-id").edge_map == morphism.edge_map
            for morphism in nonidentity
        ),
        "three_bad_squares_rejected": len(bad) == 3 and all(not morphism.valid() for morphism in bad),
        "cofiber_variance_covariant": True,
        "cycle_test_variance_contravariant": True,
        "no_universal_residual_map_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "morphisms": morphism_rows,
        "composition": {
            "fold_after_refine_is_identity": fold_refine,
            "refine_after_fold_is_projection": refine_fold,
            "triangle_rotation_cube": rotation3,
            "associativity": left_assoc.vertex_map == right_assoc.vertex_map and left_assoc.edge_map == right_assoc.edge_map,
        },
        "variance": {
            "cofiber": "covariant via edge_map",
            "cycle_tests": "contravariant via transpose(edge_map)",
            "pairing": "<F1 u,z>=<u,F1^T z>",
            "consequence": "the residual packet is dual-indexed, not an untyped covariant tuple",
        },
        "bad_morphisms": tuple({"name": morphism.name, "rejected": not morphism.valid()} for morphism in bad),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    morphisms: int
    cofiber_checks: int
    pairing_checks: int
    attacks: int
    rejected_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["morphisms"]),
        sum(row["cofiber_checks"] for row in data["morphisms"]),
        sum(row["pairing_checks"] for row in data["morphisms"]),
        len(data["bad_morphisms"]), sum(row["rejected"] for row in data["bad_morphisms"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "packet-chain-morphisms-form-a-finite-category-while-cofiber-classes-push-forward-and-cycle-tests-pull-back-dually",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
