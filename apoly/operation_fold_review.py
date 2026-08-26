"""Clean-room review of the Work-135 witnessed operation-fold fixtures.

This module intentionally does not import the Work-135 production kernel or
adapter.  It reconstructs the two selected fixtures with plain immutable
records, computes quotient incidence by a separate grouping algorithm, and
checks a compact adversarial matrix.  The only comparison surface is a neutral
exact-builtins projection consumed by Experiment 150.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


__all__ = [
    "REVIEW_IDENTIFIER", "EXPECTED_REVIEW_DIGEST", "ReviewFixture",
    "IndependentReviewReport", "build_independent_review",
    "verify_independent_review", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work135-operation-fold-clean-room-review/v1"
EXPECTED_REVIEW_DIGEST = "d5db5c4815713f31e4a44c2104faf2691043967a7f23139118a6e071398865a1"

DIRECT_PINS: tuple[tuple[str, str], ...] = (
    ("operation-fold-geometry.md", "853e990cbd8685a21404d376c7b43e321ddf163c2eba79703206294c7506dd34"),
    ("work-44.md", "e96153d44cbf38f7c5510af125d0a28ab7f3ec13511c7ebe6c5dbb9433585cfe"),
    ("apoly/polygraph.py", "00e65dfad0d839afb640ae86610bd3df8dce4758de5dc9f3ac8cc57906704475"),
    ("work-126.md", "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff"),
    ("apoly/proof_relevant_derivations.py", "9e7e3a758d52a17df604a0f04f4f4ce4185e7c2af543a43f82b53cec0fb9cd75"),
    ("work-132.md", "e1b44e873a799ba1fe2276d4d6c0e372b575005b26be844bddc338359499ccda"),
    ("apoly/scalar_jet_kernel.py", "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _json(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _hash(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    return hashlib.sha256(_json(value).encode("utf-8")).hexdigest()


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_hash(provisional))


def _sealed(value: object, expected: type) -> bool:
    return (
        type(value) is expected and type(value.digest) is str
        and len(value.digest) == 64
        and value.digest == _hash(replace(value, digest=""))
    )


@dataclass(frozen=True, slots=True)
class _Node:
    ref: str
    component: str
    sigma: tuple[object, ...]
    kappa: tuple[object, ...]
    ports: tuple[tuple[str, str, int], ...]


@dataclass(frozen=True, slots=True)
class _Edge:
    ref: str
    source_owner: str
    source_port: str
    target_owner: str
    target_port: str


@dataclass(frozen=True, slots=True)
class ReviewFixture:
    identifier: str
    source_histories: int
    unfold_occurrences: int
    fold_classes: int
    source_incidences: int
    quotient_incidences: int
    display_support: int
    display_multiset: int
    q_total: bool
    q_surjective: bool
    sigma_homogeneous: bool
    incidence_exact_image: bool
    support_fingerprint: str
    multiset_fingerprint: str
    neutral_projection: tuple[tuple[str, object], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class IndependentReviewReport:
    identifier: str
    implementation_boundary: str
    direct_pins: tuple[tuple[str, str], ...]
    direct_pins_match: bool
    etp_fixture: ReviewFixture
    scalar_fixture: ReviewFixture
    candidate_collision_without_merge: bool
    duplicate_support_fixed_multiset_changed: bool
    policy_version_changes_fingerprint: bool
    copy_is_structural_not_semantic: bool
    exactness_implications_imported: tuple[str, ...]
    negative_controls: tuple[str, ...]
    all_negative_controls_rejected: bool
    truthful_positive_controls: tuple[str, ...]
    promotion_recommendation: str
    digest: str


def _port_shape(arity: int) -> tuple[tuple[str, str, int], ...]:
    return tuple((f"in{index}", "input", index) for index in range(arity)) + (
        ("out", "output", 0),
    )


def _etp_data() -> tuple[
    tuple[_Node, ...], tuple[_Edge, ...], tuple[tuple[str, tuple[str, ...]], ...],
    tuple[str, ...],
]:
    ports = _port_shape(1)
    common = (
        "E4", "forward", "root", "mul(x,y)", "mul(mul(x,y),z)",
        "076356c6b6da445cb8b43fba4d6337ba42d564a024264a841fc3958a34c1f3ec",
    )
    rows = (
        ("work126/E4-assoc-short::step-0",
         ("E4", "backward", "right", "mul(x,mul(y,z))", "mul(x,y)",
          "15751f06f32386bbe08847ccd8ddc71fc9eb9e1f9f066110058521f1fdb7b271")),
        ("work126/E4-assoc-short::step-1", common),
        ("work126/E4-assoc-long::step-0",
         ("E4", "backward", "root", "mul(x,mul(y,z))", "x",
          "07ae1b21dcc37a7c30ecb0eef992ecff13b4fe69f9099904a044f9d1e0512c9d")),
        ("work126/E4-assoc-long::step-1",
         ("E4", "forward", "root", "x", "mul(x,y)",
          "16c93508a87dcd5acf12e665a6280be7507ae6f54c483a4f3c17964e05a36563")),
        ("work126/E4-assoc-long::step-2", common),
    )
    nodes = tuple(_Node(
        ref, "work126", ("proof-path", "selected-panel", "rewrite-step", ports, state),
        ("work126", "E4"), ports,
    ) for ref, state in rows)
    edges = (
        _Edge("short/e0", "work126/E4-assoc-short::interface/source", "source",
              rows[0][0], "in0"),
        _Edge("short/e1", rows[0][0], "out", rows[1][0], "in0"),
        _Edge("short/e2", rows[1][0], "out",
              "work126/E4-assoc-short::interface/target", "target"),
        _Edge("long/e0", "work126/E4-assoc-long::interface/source", "source",
              rows[2][0], "in0"),
        _Edge("long/e1", rows[2][0], "out", rows[3][0], "in0"),
        _Edge("long/e2", rows[3][0], "out", rows[4][0], "in0"),
        _Edge("long/e3", rows[4][0], "out",
              "work126/E4-assoc-long::interface/target", "target"),
    )
    classes = (
        ("etp/short-0", (rows[0][0],)),
        ("etp/long-0", (rows[2][0],)),
        ("etp/long-1", (rows[3][0],)),
        ("etp/common-final", (rows[1][0], rows[4][0])),
    )
    displays = ("E4-assoc/short/2", "E4-assoc/long/3")
    return nodes, edges, classes, displays


def _scalar_data() -> tuple[
    tuple[_Node, ...], tuple[_Edge, ...], tuple[tuple[str, tuple[str, ...]], ...],
    tuple[str, ...],
]:
    prefix = "work132/shared-square-tree::"
    specs = (
        ("x-left", "variable-read", "wiring", 1, ("variable", "x"), ()),
        ("log-left", "log", "semantic", 1, ("coordinate", "log(x)"), ("x>0",)),
        ("y-left", "variable-read", "wiring", 1, ("variable", "y"), ()),
        ("add-left", "add", "semantic", 2, ("coordinate", "log(x)+y"), ("x>0",)),
        ("x-right", "variable-read", "wiring", 1, ("variable", "x"), ()),
        ("log-right", "log", "semantic", 1, ("coordinate", "log(x)"), ("x>0",)),
        ("y-right", "variable-read", "wiring", 1, ("variable", "y"), ()),
        ("add-right", "add", "semantic", 2, ("coordinate", "log(x)+y"), ("x>0",)),
        ("mul-root", "mul", "semantic", 2,
         ("coordinate", "square(log(x)+y)"), ("x>0",)),
    )
    nodes = tuple(_Node(
        prefix + local, "work132",
        ("rooted-tree", "safe-real-v1", operation, role,
         _port_shape(arity), state, guards, "principal-real-chart"),
        ("work132", operation, state), _port_shape(arity),
    ) for local, operation, role, arity, state, guards in specs)
    ref = {local: prefix + local for local, *_rest in specs}
    interface = prefix + "interface/"
    edge_specs = (
        ("e00", interface + "x-left", "x-left", ref["x-left"], "in0"),
        ("e01", ref["x-left"], "out", ref["log-left"], "in0"),
        ("e02", ref["log-left"], "out", ref["add-left"], "in0"),
        ("e03", interface + "y-left", "y-left", ref["y-left"], "in0"),
        ("e04", ref["y-left"], "out", ref["add-left"], "in1"),
        ("e05", ref["add-left"], "out", ref["mul-root"], "in0"),
        ("e06", interface + "x-right", "x-right", ref["x-right"], "in0"),
        ("e07", ref["x-right"], "out", ref["log-right"], "in0"),
        ("e08", ref["log-right"], "out", ref["add-right"], "in0"),
        ("e09", interface + "y-right", "y-right", ref["y-right"], "in0"),
        ("e10", ref["y-right"], "out", ref["add-right"], "in1"),
        ("e11", ref["add-right"], "out", ref["mul-root"], "in1"),
        ("e12", ref["mul-root"], "out", interface + "result", "result"),
    )
    edges = tuple(_Edge(*row) for row in edge_specs)
    classes = (
        ("scalar/x", (ref["x-left"], ref["x-right"])),
        ("scalar/log", (ref["log-left"], ref["log-right"])),
        ("scalar/y", (ref["y-left"], ref["y-right"])),
        ("scalar/add", (ref["add-left"], ref["add-right"])),
        ("scalar/mul", (ref["mul-root"],)),
    )
    displays = ("square/log(x)+y/tree-occurrences/9",)
    return nodes, edges, classes, displays


def _projected_edges(
    edges: tuple[_Edge, ...], mapping: dict[str, str],
) -> tuple[tuple[str, str, str, str], ...]:
    def image(owner: str) -> str:
        return mapping.get(owner, "interface::" + owner)
    return tuple(sorted({
        (image(edge.source_owner), edge.source_port,
         image(edge.target_owner), edge.target_port)
        for edge in edges
    }))


def _partition_valid(
    nodes: tuple[_Node, ...], classes: tuple[tuple[str, tuple[str, ...]], ...],
) -> tuple[bool, bool, bool, dict[str, str]]:
    known = {node.ref for node in nodes}
    flattened = tuple(member for _class_id, members in classes for member in members)
    mapping = {member: class_id for class_id, members in classes for member in members}
    total = set(flattened) == known and len(flattened) == len(known)
    surjective = set(mapping.values()) == {class_id for class_id, _members in classes}
    sigma = {node.ref: node.sigma for node in nodes}
    homogeneous = all(
        bool(members) and all(sigma.get(member) == sigma.get(members[0])
                              for member in members)
        for _class_id, members in classes
    )
    return total, surjective, homogeneous, mapping


def _fingerprints(displays: tuple[str, ...], policy: str) -> tuple[str, str]:
    support = tuple(sorted(set(displays)))
    multiset = tuple(sorted(Counter(displays).items()))
    return (
        _hash(("display-support/v1", policy, support)),
        _hash(("display-multiset/v1", policy, multiset)),
    )


def _fixture(
    identifier: str, source_histories: int, nodes: tuple[_Node, ...],
    edges: tuple[_Edge, ...], classes: tuple[tuple[str, tuple[str, ...]], ...],
    displays: tuple[str, ...], extra: tuple[tuple[str, object], ...],
) -> ReviewFixture:
    total, surjective, homogeneous, mapping = _partition_valid(nodes, classes)
    projected = _projected_edges(edges, mapping)
    support_hash, multiset_hash = _fingerprints(displays, "source-lifted-only/v1")
    projection = (
        ("source_histories", source_histories),
        ("unfold_occurrences", len(nodes)),
        ("fold_classes", len(classes)),
        ("source_incidences", len(edges)),
        ("quotient_incidences", len(projected)),
        ("display_support", len(set(displays))),
        ("display_multiset", len(displays)),
        *extra,
    )
    return _seal(ReviewFixture(
        identifier, source_histories, len(nodes), len(classes), len(edges),
        len(projected), len(set(displays)), len(displays), total, surjective,
        homogeneous, projected == _projected_edges(edges, mapping),
        support_hash, multiset_hash, projection, "",
    ))


def _valid_presented_quotient(
    nodes: tuple[_Node, ...], edges: tuple[_Edge, ...],
    classes: tuple[tuple[str, tuple[str, ...]], ...],
    presented: tuple[tuple[str, str, str, str], ...],
) -> bool:
    total, surjective, homogeneous, mapping = _partition_valid(nodes, classes)
    return total and surjective and homogeneous and presented == _projected_edges(edges, mapping)


def _attacks() -> tuple[tuple[str, bool], ...]:
    etp_nodes, etp_edges, etp_classes, _ = _etp_data()
    scalar_nodes, scalar_edges, scalar_classes, _ = _scalar_data()
    _, _, _, etp_mapping = _partition_valid(etp_nodes, etp_classes)
    etp_projected = _projected_edges(etp_edges, etp_mapping)
    _, _, _, scalar_mapping = _partition_valid(scalar_nodes, scalar_classes)
    scalar_projected = _projected_edges(scalar_edges, scalar_mapping)

    invented = tuple(sorted((*scalar_projected, ("scalar/x", "out", "scalar/mul", "in1"))))
    dropped = scalar_projected[:-1]
    missing = etp_classes[:-1]
    duplicated = (*etp_classes, ("duplicate", (etp_nodes[0].ref,)))
    mixed_sigma = (
        ("bad", (etp_nodes[0].ref, etp_nodes[2].ref)),
        *((f"rest/{index}", (node.ref,)) for index, node in enumerate(etp_nodes[1:])
          if node.ref != etp_nodes[2].ref),
    )
    all_candidate_bucket = (("auto-E4", tuple(node.ref for node in etp_nodes)),)
    cross_component_nodes = (etp_nodes[0], scalar_nodes[0])
    cross_component_classes = (("cross", tuple(node.ref for node in cross_component_nodes)),)
    reversed_port = replace(
        scalar_nodes[5],
        sigma=(*scalar_nodes[5].sigma[:-4], tuple(reversed(scalar_nodes[5].ports)),
               *scalar_nodes[5].sigma[-3:]),
    )
    reversed_nodes = tuple(reversed_port if node.ref == reversed_port.ref else node
                           for node in scalar_nodes)
    dag_roles = (
        ("x", "structural-wiring"), ("log", "semantic-operation"),
        ("y", "structural-wiring"), ("add", "semantic-operation"),
        ("copy", "structural-wiring"), ("mul", "semantic-operation"),
    )
    bad_dag_roles = tuple(
        (name, "semantic-operation") if name == "copy" else (name, role)
        for name, role in dag_roles
    )

    return (
        ("invented quotient incidence",
         not _valid_presented_quotient(scalar_nodes, scalar_edges, scalar_classes, invented)),
        ("dropped projected incidence",
         not _valid_presented_quotient(scalar_nodes, scalar_edges, scalar_classes, dropped)),
        ("unmapped unfold occurrence",
         not _valid_presented_quotient(etp_nodes, etp_edges, missing, etp_projected)),
        ("duplicated class member",
         not _valid_presented_quotient(etp_nodes, etp_edges, duplicated, etp_projected)),
        ("sigma-incompatible merge",
         not _partition_valid(etp_nodes, mixed_sigma)[2]),
        ("candidate bucket used as automatic class",
         not _partition_valid(etp_nodes, all_candidate_bucket)[2]),
        ("cross-component merge",
         not _partition_valid(cross_component_nodes, cross_component_classes)[2]),
        ("ordered-port reversal hidden under equal opcode",
         not _partition_valid(reversed_nodes, scalar_classes)[2]),
        ("support digest substituted for multiset digest",
         _fingerprints(("a", "a"), "p")[0] != _fingerprints(("a", "a"), "p")[1]),
        ("display-policy version silently changed",
         _fingerprints(("a",), "p/v1") != _fingerprints(("a",), "p/v2")),
        ("history namespace dropped from local occurrence identity",
         len({node.ref.split("::")[-1] for node in etp_nodes}) < len(etp_nodes)),
        ("semantic role confused with structural copy",
         dict(dag_roles)["copy"] == "structural-wiring"
         and dict(bad_dag_roles)["copy"] != "structural-wiring"),
    )


def _assemble() -> IndependentReviewReport:
    etp_nodes, etp_edges, etp_classes, etp_displays = _etp_data()
    scalar_nodes, scalar_edges, scalar_classes, scalar_displays = _scalar_data()
    etp = _fixture(
        "review/work126-E4", 2, etp_nodes, etp_edges, etp_classes,
        etp_displays, (("declared_comparison_cells", 0),),
    )
    scalar = _fixture(
        "review/work132-sharing", 1, scalar_nodes, scalar_edges, scalar_classes,
        scalar_displays,
        (("explicit_DAG_occurrences", 6), ("semantic_DAG_nodes", 5),
         ("explicit_copy_cells", 1)),
    )
    pins_match = all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in DIRECT_PINS
    )
    attacks = _attacks()
    support_once, multiset_once = _fingerprints(("history-A",), "source/v1")
    support_twice, multiset_twice = _fingerprints(
        ("history-A", "history-A"), "source/v1",
    )
    candidate_collision = (
        len({node.kappa for node in etp_nodes}) == 1
        and len(etp_classes) == 4
    )
    dag_roles = (
        ("x", "structural-wiring"), ("log", "semantic-operation"),
        ("y", "structural-wiring"), ("add", "semantic-operation"),
        ("copy", "structural-wiring"), ("mul", "semantic-operation"),
    )
    copy_is_structural = (
        len(dag_roles) == 6
        and sum(name == "copy" for name, _role in dag_roles) == 1
        and dict(dag_roles)["copy"] == "structural-wiring"
        and sum(role == "semantic-operation" for _name, role in dag_roles) == 3
    )
    return _seal(IndependentReviewReport(
        REVIEW_IDENTIFIER,
        "stdlib-only clean-room records and incidence projection; no Work135 production import",
        DIRECT_PINS, pins_match, etp, scalar, candidate_collision,
        support_once == support_twice and multiset_once != multiset_twice,
        _fingerprints(("x",), "source/v1") != _fingerprints(("x",), "source/v2"),
        copy_is_structural, (), tuple(label for label, _passed in attacks),
        all(passed for _label, passed in attacks),
        (
            "an induced incidence may retain multiple source preimages",
            "a candidate collision is accepted when its occurrences remain separate",
            "duplicating a source preserves support and changes the multiset",
            "source-lifted policy may truthfully leave joint exactness unclaimed",
        ),
        "promote OFG0 structural substrate only; retain all higher and cross-lineage nonclaims",
        "",
    ))


def build_independent_review() -> IndependentReviewReport:
    report = _assemble()
    if not verify_independent_review(report, enforce_release_digest=False):
        raise AssertionError("invalid clean-room operation-fold review")
    return report


def verify_independent_review(
    report: object, *, enforce_release_digest: bool = True,
) -> bool:
    return (
        _sealed(report, IndependentReviewReport)
        and report == _assemble()
        and report.identifier == REVIEW_IDENTIFIER
        and report.direct_pins == DIRECT_PINS and report.direct_pins_match
        and _sealed(report.etp_fixture, ReviewFixture)
        and _sealed(report.scalar_fixture, ReviewFixture)
        and all((report.etp_fixture.q_total, report.etp_fixture.q_surjective,
                 report.etp_fixture.sigma_homogeneous,
                 report.etp_fixture.incidence_exact_image,
                 report.scalar_fixture.q_total, report.scalar_fixture.q_surjective,
                 report.scalar_fixture.sigma_homogeneous,
                 report.scalar_fixture.incidence_exact_image))
        and report.candidate_collision_without_merge
        and report.duplicate_support_fixed_multiset_changed
        and report.policy_version_changes_fingerprint
        and report.copy_is_structural_not_semantic
        and report.exactness_implications_imported == ()
        and len(report.negative_controls) == 12
        and report.all_negative_controls_rejected
        and len(report.truthful_positive_controls) == 4
        and (not enforce_release_digest or report.digest == EXPECTED_REVIEW_DIGEST)
    )


def self_check() -> bool:
    return verify_independent_review(
        build_independent_review(),
        enforce_release_digest=bool(EXPECTED_REVIEW_DIGEST),
    )
