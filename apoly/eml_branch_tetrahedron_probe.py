"""Work 263 EML/log-branch tetrahedron probe.

Ordinary logarithm branches form a Z-torsor local system.  On a contractible
tetrahedral chart panel, transition integers derived from branch potentials
are strict Cech 1-cocycles, so their face and volume defects vanish.  A
nonzero winding is instead an obstruction to a logarithm lift.  This gives a
useful bounded no-go: the ordinary branch local system does not intrinsically
produce the nonzero H/K requested by the campaign.  Gerbe/2-local-system or
path-homotopy enrichment remains an explicit reopening path.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK263_IDENTIFIER = "Coh_poly/work263-eml-branch-tetrahedron-probe/v1"
EXPECTED_REPORT_DIGEST = "11f79b9ac5830983e5963937259f6cd0f1e0d68139e2cd09a700e682db3b0b9a"
SOURCE_PINS = (
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/three_carrier_higher_descent.py",
     "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe"),
    ("apoly/tetrahedral_coherence_charter.py",
     "b2a495507af3b71dce4c0b16086e4b8936c5b93f5e11ac4f14795f1a010e71c9"),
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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _coboundaries():
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, (
        (-1, -1, -1, 0, 0, 0),
        (1, 0, 0, -1, -1, 0),
        (0, 1, 0, 1, 0, -1),
        (0, 0, 1, 0, 1, 1),
    ))
    d2 = matrix(ZZ, (
        (1, 1, 0, 0), (-1, 0, 1, 0), (0, -1, -1, 0),
        (1, 0, 0, 1), (0, 1, 0, -1), (0, 0, 1, 1),
    ))
    d3 = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    return d1.transpose(), d2.transpose(), d3.transpose()


@dataclass(frozen=True, slots=True)
class LogarithmCover:
    base: str
    cover: str
    deck_group: str
    deck_action: str
    eml_operator: str
    logarithm_input_domain: str
    branch_locus: str
    principal_jump: str
    circle_chain_h0: str
    circle_chain_h1: str
    circle_chain_h2: str
    winding_classifies_loop_lifts: bool
    zero_winding_bounds_avoiding_disk: bool
    nonzero_winding_bounds_avoiding_disk: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FlatBranchPanel:
    chart_names: tuple[str, ...]
    branch_potentials: tuple[int, int, int, int]
    edge_order: tuple[str, ...]
    transition_integers: tuple[int, ...]
    face_order: tuple[str, ...]
    face_cocycle_values: tuple[int, int, int, int]
    volume_cocycle_value: int
    delta1_delta0_zero: bool
    delta2_delta1_zero: bool
    all_faces_flat: bool
    volume_strictly_flat: bool
    honest_log_local_system: bool
    native_zero_winding_face_lift: bool
    nonzero_native_h: bool
    nonzero_native_k: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MonodromyAttack:
    edge_cochain: tuple[int, ...]
    face_defect: tuple[int, int, int, int]
    tetrahedral_defect: int
    winding_on_face012: int
    face012_log_lift_exists: bool
    nonflat_transition_called_branch_atlas: bool
    face_defect_is_closed: bool
    face_defect_is_filler: bool
    precise_obstruction: str
    digest: str


@dataclass(frozen=True, slots=True)
class HigherDefectAttack:
    injected_face_data: tuple[int, int, int, int]
    alternating_volume_defect: int
    closed_face_shell: bool
    ordinary_log_volume_filler_exists: bool
    formal_rank_skip_would_fill: bool
    rank_skip_is_native_branch_geometry: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CandidateDisposition:
    positive_result: str
    negative_result: str
    ordinary_log_face_status: str
    ordinary_log_volume_status: str
    previous_rank_skipped_h_retained: bool
    previous_rank_skipped_h_promoted_to_native: bool
    reopening_paths: tuple[str, ...]
    generic_eml_no_go_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    principal_branch_called_global: bool
    y_zero_admitted: bool
    winding_called_filler: bool
    strict_zero_cocycle_called_nonzero_h: bool
    rank_skip_called_intrinsic: bool
    formal_face_called_branch_homotopy: bool
    ordinary_local_system_called_gerbe: bool
    all_eml_enrichments_ruled_out: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work263Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    cover: LogarithmCover
    flat_panel: FlatBranchPanel
    monodromy: MonodromyAttack
    higher_defect: HigherDefectAttack
    disposition: CandidateDisposition
    controls: Controls
    conclusion: str
    digest: str


def _cover():
    return _seal(LogarithmCover(
        "C^x", "C", "Z", "L -> L + 2*pi*i*n",
        "E(x,y)=exp(x)-Log(y)", "y != 0", "0",
        "Log(-1 above)-Log(-1 below)=2*pi*i",
        "Z", "Z", "0", True, True, False, "",
    ))


def _flat_panel():
    from sage.all import ZZ, matrix
    delta0, delta1, delta2 = _coboundaries()
    potentials = matrix(ZZ, ((0,), (1,), (-1,), (2,)))
    edges = delta0 * potentials
    faces = delta1 * edges
    volume = delta2 * faces
    return _seal(FlatBranchPanel(
        ("B0", "B1", "B2", "B3"), (0, 1, -1, 2),
        ("n01", "n02", "n03", "n12", "n13", "n23"),
        tuple(int(v) for v in edges.column(0)),
        ("h012", "h013", "h023", "h123"),
        tuple(int(v) for v in faces.column(0)), int(volume[0, 0]),
        delta1 * delta0 == 0, delta2 * delta1 == 0,
        faces == 0, volume == 0, faces == 0, True, False, False, "",
    ))


def _monodromy():
    from sage.all import ZZ, matrix
    _delta0, delta1, delta2 = _coboundaries()
    edge = matrix(ZZ, ((1,), (0,), (0,), (0,), (0,), (0,)))
    face = delta1 * edge
    volume = delta2 * face
    return _seal(MonodromyAttack(
        tuple(int(v) for v in edge.column(0)),
        tuple(int(v) for v in face.column(0)), int(volume[0, 0]),
        int(face[0, 0]), False, False, volume == 0, False,
        "winding one in pi1(C^x)=Z obstructs a single-valued logarithm lift on the face",
        "",
    ))


def _higher_defect():
    from sage.all import ZZ, matrix
    _delta0, _delta1, delta2 = _coboundaries()
    face = matrix(ZZ, ((1,), (0,), (0,), (0,)))
    defect = delta2 * face
    return _seal(HigherDefectAttack(
        (1, 0, 0, 0), int(defect[0, 0]), defect == 0, False, True, False, "",
    ))


def build_work263_report() -> Work263Report:
    return _seal(Work263Report(
        WORK263_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        _cover(), _flat_panel(), _monodromy(), _higher_defect(),
        _seal(CandidateDisposition(
            "zero-winding branch data admits literal local lifts on the contractible tetrahedral panel",
            "honest ordinary logarithm transitions are strict cocycles; nonzero winding obstructs rather than supplies H or K",
            "native but algebraically zero on honest branch potentials",
            "strictly zero in the ordinary Z-local-system sector",
            True, False,
            ("enrich branches by explicit path-homotopy 2-cells",
             "use a gerbe or 2-local-system with admitted face transitions",
             "retain the rank-skipped analytic realization as an auxiliary carrier"),
            False, "")),
        _seal(Controls(False, False, False, False, False, False, False, False, False, "")),
        "ordinary logarithm local systems provide a precise monodromy obstruction and zero-winding lifts, but no intrinsic nonzero H/K; higher branch cells require explicit semantic enrichment",
        "",
    ))


def verify_work263_report(report: Work263Report) -> bool:
    c, f, m, h, d = (report.cover, report.flat_panel, report.monodromy,
                     report.higher_defect, report.disposition)
    return (
        report.identifier == WORK263_IDENTIFIER and len(report.source_pins) == 3
        and report.source_pins_ok
        and c.base == "C^x" and c.deck_group == "Z" and c.logarithm_input_domain == "y != 0"
        and c.circle_chain_h1 == "Z" and c.circle_chain_h2 == "0"
        and c.winding_classifies_loop_lifts and c.zero_winding_bounds_avoiding_disk
        and not c.nonzero_winding_bounds_avoiding_disk
        and f.branch_potentials == (0, 1, -1, 2)
        and f.transition_integers == (1, -1, 2, -2, 1, 3)
        and f.face_cocycle_values == (0, 0, 0, 0) and f.volume_cocycle_value == 0
        and f.delta1_delta0_zero and f.delta2_delta1_zero
        and f.all_faces_flat and f.volume_strictly_flat and f.honest_log_local_system
        and f.native_zero_winding_face_lift and not f.nonzero_native_h
        and not f.nonzero_native_k
        and m.edge_cochain == (1, 0, 0, 0, 0, 0)
        and m.face_defect == (1, 1, 0, 0) and m.tetrahedral_defect == 0
        and m.winding_on_face012 == 1 and not m.face012_log_lift_exists
        and not m.nonflat_transition_called_branch_atlas
        and m.face_defect_is_closed and not m.face_defect_is_filler
        and h.injected_face_data == (1, 0, 0, 0)
        and h.alternating_volume_defect == -1 and not h.closed_face_shell
        and not h.ordinary_log_volume_filler_exists and h.formal_rank_skip_would_fill
        and not h.rank_skip_is_native_branch_geometry
        and d.previous_rank_skipped_h_retained
        and not d.previous_rank_skipped_h_promoted_to_native
        and len(d.reopening_paths) == 3 and not d.generic_eml_no_go_claimed
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work263Report:
    report = build_work263_report()
    if not verify_work263_report(report):
        raise AssertionError("Work-263 EML branch tetrahedron probe failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
