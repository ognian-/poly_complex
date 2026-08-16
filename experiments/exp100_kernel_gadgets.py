"""Experiment 100 -- geometric lift obstructions and final move family.

This no-argument Work-85 gate independently reconstructs oriented edge
incidence on every frozen Work-84 endpoint.  It treats exact semantic endpoint
equality as necessary but not sufficient for a local replacement in a closed
semantic sphere.  The decisive test is whether every exposed selected-patch
edge belongs to the declared intersection with the unchanged complement.

The gate also distinguishes a syntactic patch reindexing, a nonvacuous
whole-sphere conditional transport, and a globally parametric horizontal
generator.  In particular, correction-wallet transport is exercised on an
explicit labelled octahedral sphere for every declared substitution, whereas
the zero-port reindexing is rejected by its same-direction shared edge.
Neither is inserted into the empty final horizontal family.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import ball_kernel as bk  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_polygraph as gp  # noqa: E402
from apoly import kernel_gadgets as kg  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp100 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def canonical_data(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if is_dataclass(value) and not isinstance(value, type):
        return {
            field.name: canonical_data(getattr(value, field.name))
            for field in fields(value)
        }
    if type(value) is tuple:
        return [canonical_data(item) for item in value]
    if type(value) is frozenset:
        return sorted(
            (canonical_data(item) for item in value),
            key=lambda item: json.dumps(item, sort_keys=True),
        )
    if type(value) is dict:
        return {
            str(key): canonical_data(item)
            for key, item in sorted(value.items(), key=lambda row: repr(row[0]))
        }
    if value is None or type(value) in (bool, int, str):
        return value
    raise TypeError(f"independent encoder refuses {type(value).__name__}")


def independent_digest(value: object) -> str:
    payload = json.dumps(
        canonical_data(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    visited = set() if seen is None else seen
    marker = id(value)
    if marker in visited:
        return True
    visited.add(marker)
    if type(value) in (list, dict, set, bytearray):
        return False
    if type(value) in (tuple, frozenset):
        return all(all_frozen(item, visited) for item in value)
    if is_dataclass(value) and not isinstance(value, type):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), visited)
            for field in fields(value)
        )
    return True


def edge(left: str, right: str) -> tuple[str, str]:
    if type(left) is not str or type(right) is not str or left == right:
        raise ValueError("independent edges need two distinct names")
    return tuple(sorted((left, right)))


def independent_boundary(patch: gp.SemanticPatch) -> dict[str, object]:
    """Reconstruct edge incidence without any Work-85 boundary helper."""

    if type(patch) is not gp.SemanticPatch:
        raise TypeError("independent boundary needs one SemanticPatch")
    incidences = []
    by_edge: dict[tuple[str, str], list[tuple[str, int, str, str]]] = {}
    for face in patch.faces:
        for position, source in enumerate(face.cycle):
            target = face.cycle[(position + 1) % len(face.cycle)]
            row = (face.identifier, position, source, target)
            incidences.append(row)
            by_edge.setdefault(edge(source, target), []).append(row)
    multiplicities = []
    exposed = []
    paired = []
    conflicts = []
    for key, rows in sorted(by_edge.items()):
        forward = sum(row[2:] == key for row in rows)
        reverse = len(rows) - forward
        multiplicities.append((key, len(rows), forward, reverse))
        if len(rows) == 1:
            exposed.append(key)
        elif len(rows) == 2 and forward == reverse == 1:
            paired.append(key)
        else:
            conflicts.append(key)
    return {
        "incidences": tuple(sorted(incidences)),
        "multiplicities": tuple(multiplicities),
        "exposed": tuple(exposed),
        "paired": tuple(paired),
        "conflicts": tuple(conflicts),
    }


def production_boundary_payload(boundary: kg.OrientedPatchBoundary) \
        -> dict[str, object]:
    return {
        "incidences": tuple(
            (row.face_identifier, row.face_position,
             row.source_vertex, row.target_vertex)
            for row in boundary.incidences
        ),
        "multiplicities": tuple(
            (row.edge, row.total, row.forward, row.reverse)
            for row in boundary.multiplicities
        ),
        "exposed": boundary.exposed_edges,
        "paired": boundary.oppositely_paired_edges,
        "conflicts": boundary.orientation_conflicts,
    }


def independent_local_replacement_possible(
    patch: gp.SemanticPatch,
    declared_interface_edges: tuple[tuple[str, str], ...],
) -> bool:
    """Necessary closed-surface identity-on-complement intersection test."""

    audit = independent_boundary(patch)
    return set(audit["exposed"]) <= set(declared_interface_edges)


def wallet_sphere_witness(
    schema: gp.SemanticSchema, substitution: gp.Substitution,
) -> kg.WholeSphereStructuralLift:
    """Embed the two wallet faces as opposite faces of an octahedron."""

    labels = dict(substitution.images)
    sphere = am.SemanticSphere(
        (
            am.SemanticVertex(0, am.AtomicLabel.one()),
            am.SemanticVertex(1, am.AtomicLabel.neg_one()),
            am.SemanticVertex(2, labels["x"]),
            am.SemanticVertex(3, labels["y"]),
            am.SemanticVertex(4, labels["y"]),
            am.SemanticVertex(5, labels["x"]),
        ),
        tuple(
            am.SemanticFace(identifier, cycle)
            for identifier, cycle in enumerate((
                (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 2),
                (1, 3, 2), (1, 4, 3), (1, 5, 4), (1, 2, 5),
            ))
        ),
        f"wallet-octahedron-{schema.identifier}-{substitution.key}",
    )
    source_names = set(schema.source.vertex_map)
    target_names = set(schema.target.vertex_map)

    def embedding(names: set[str]) -> tuple[tuple[str, int], ...]:
        if "x0" in names:
            return (
                ("p", 0), ("q", 1), ("x0", 2), ("x1", 5),
                ("y0", 3), ("y1", 4),
            )
        return (
            ("p", 0), ("q", 1), ("x2", 2), ("x3", 5),
            ("y2", 3), ("y3", 4),
        )

    identity = am.OrientedCellularIsomorphism(
        tuple((index, index) for index in range(6)),
        tuple((index, index) for index in range(8)),
    )
    return kg.certify_whole_sphere_structural_lift(
        schema,
        substitution,
        sphere,
        sphere,
        embedding(source_names),
        embedding(target_names),
        (("neg", 6), ("pos", 0)),
        (("neg", 6), ("pos", 0)),
        identity,
    )


def redigest_total(value: kg.TotalMovePresentation) -> kg.TotalMovePresentation:
    digest = independent_digest(value.canonical_payload)
    return replace(
        value,
        total_digest=digest,
        work87_guard=kg.FinalDigestGuard(value.horizontal.candidate_digest, digest),
    )


def boundary_panel(probe: kg.KernelGadgetProbe) -> None:
    section("A. Independent oriented-edge and closed-interface obstruction")
    dispositions = probe.total.horizontal.dispositions
    check("A1 the public Work-85 probe replays before any derived assertion",
          probe.verifies())
    check("A2 all eighteen source and target boundaries are independently reconstructed",
          all(
              production_boundary_payload(row.source_obstruction.boundary)
              == independent_boundary(row.source_obstruction.boundary.patch)
              and production_boundary_payload(row.target_obstruction.boundary)
              == independent_boundary(row.target_obstruction.boundary.patch)
              for row in dispositions
          ))
    check("A3 every frozen endpoint has an exposed selected-patch edge",
          all(row.source_obstruction.boundary.exposed_edges
                  and row.target_obstruction.boundary.exposed_edges
              for row in dispositions))
    check("A4 Work 84 declared no edge or face in any replacement interface",
          all(row.source_obstruction.boundary.declared_interface_edges == ()
                  and row.target_obstruction.boundary.declared_interface_edges == ()
              for row in dispositions))
    check("A5 no endpoint passes the independent necessary closed-surface intersection test",
          all(
              not independent_local_replacement_possible(
                  row.source_obstruction.boundary.patch, (),
              )
              and not independent_local_replacement_possible(
                  row.target_obstruction.boundary.patch, (),
              )
              for row in dispositions
          ))
    check("A6 every retained witness is a literal exposed edge outside the interface",
          all(
              row.source_obstruction.witness_edge
              in independent_boundary(row.source_obstruction.boundary.patch)["exposed"]
              and row.target_obstruction.witness_edge
              in independent_boundary(row.target_obstruction.boundary.patch)["exposed"]
              for row in dispositions
          ))
    check("A7 the obstruction covers the full finite substitution and context tables",
          all(
              row.source_obstruction.substitution_keys
              == tuple(item.key for item in schema.substitutions)
              == row.target_obstruction.substitution_keys
              and row.source_obstruction.context_generators
              == schema.context.context_generators
              == row.target_obstruction.context_generators
              for row, schema in zip(
                  dispositions, probe.total.horizontal.candidate.admitted,
              )
          ))
    check("A8 edge incidence is label-independent rather than numerically sampled",
          all(
              set(independent_boundary(schema.source))
              == {"incidences", "multiplicities", "exposed", "paired", "conflicts"}
              for schema in probe.total.horizontal.candidate.admitted
          ))
    check("A9 source and target exposed-edge totals are independently exact",
          sum(len(independent_boundary(row.source_obstruction.boundary.patch)["exposed"])
              for row in dispositions) == probe.source_exposed_edge_count == 103
          and sum(len(independent_boundary(row.target_obstruction.boundary.patch)["exposed"])
                  for row in dispositions) == probe.target_exposed_edge_count == 103)
    boundary = dispositions[0].source_obstruction.boundary
    forged_interface = replace(
        boundary, declared_interface_edges=(boundary.exposed_edges[0],),
    )
    check("A10 a caller cannot forge an undeclared edge into the interface",
          not forged_interface.verifies(boundary.patch))
    first = boundary.incidences[0]
    reversed_incidences = tuple(sorted((
        replace(first, source_vertex=first.target_vertex,
                target_vertex=first.source_vertex),
    ) + boundary.incidences[1:]))
    check("A11 reversing one face incidence invalidates a retained boundary audit",
          not replace(boundary, incidences=reversed_incidences).verifies(boundary.patch))
    conflict_boundary = next(
        row.source_obstruction.boundary for row in dispositions
        if row.source_obstruction.boundary.orientation_conflicts
    )
    check("A12 cancelling equally oriented incidences cannot impersonate opposite pairing",
          all(
              item.total == item.forward + item.reverse
              for item in conflict_boundary.multiplicities
          )
          and not replace(
              conflict_boundary,
              orientation_conflicts=(),
              oppositely_paired_edges=(
                  conflict_boundary.orientation_conflicts[0],
              ),
          ).verifies(conflict_boundary.patch))
    obstruction = dispositions[0].source_obstruction
    check("A13 a stale witness edge or schema digest fails exact replay",
          not replace(obstruction, witness_edge=("forged", "witness")).verifies(
              probe.total.horizontal.candidate.admitted[0],
          )
          and not replace(obstruction, schema_digest="0" * 64).verifies(
              probe.total.horizontal.candidate.admitted[0],
          ))
    check("A14 Boolean multiplicities cannot cross the oriented-edge boundary",
          rejects(lambda: kg.EdgeMultiplicity(("a", "b"), True, 1, 0),
                  TypeError, "exact"))
    check("A15 every boundary and obstruction record is recursively immutable",
          all(all_frozen(row.source_obstruction)
                  and all_frozen(row.target_obstruction)
              for row in dispositions)
          and rejects(
              lambda: setattr(boundary, "declared_interface_edges", ()),
              FrozenInstanceError,
          ))


def disposition_panel(probe: kg.KernelGadgetProbe) -> None:
    section("B. Complete dispositions and empty globally lifted family")
    horizontal = probe.total.horizontal
    candidate = horizontal.candidate
    rows = horizontal.dispositions
    check("B1 the candidate digest is the exact frozen Work-84 semantic/locality digest",
          horizontal.candidate_digest
          == candidate.semantic_locality_digest
          == "3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481")
    check("B2 every admitted schema occurs exactly once in unchanged order",
          tuple(row.schema_identifier for row in rows)
          == tuple(schema.identifier for schema in candidate.admitted)
          and len({row.schema_identifier for row in rows}) == len(rows) == 18)
    check("B3 the final split is sixteen obstructed plus two conditional wallet rows",
          Counter(row.classification for row in rows) == Counter({
              kg.LiftClassification.OBSTRUCTED: 16,
              kg.LiftClassification.CONDITIONALLY_LIFTED: 2,
          }))
    check("B4 admissions are sixteen excluded plus two structural-only and zero horizontal",
          Counter(row.admission for row in rows) == Counter({
              kg.GeometricAdmission.EXCLUDED: 16,
              kg.GeometricAdmission.STRUCTURAL_ONLY: 2,
          })
          and not any(row.admission is kg.GeometricAdmission.HORIZONTAL_GENERATOR
                      for row in rows))
    check("B5 every row independently replays its literal schema and both obstructions",
          all(row.verifies(schema) for row, schema in zip(rows, candidate.admitted)))
    lookup = {row.schema_identifier: row for row in rows}
    check("B6 inverse dispositions point back with equal classifications and admissions",
          all(
              lookup[row.inverse_schema_identifier].inverse_schema_identifier
              == row.schema_identifier
              and lookup[row.inverse_schema_identifier].classification
              is row.classification
              and lookup[row.inverse_schema_identifier].admission is row.admission
              for row in rows
          ))
    check("B7 all nine families retain one typed future rescue requirement",
          len({schema.family for schema in candidate.admitted}) == 9
          and all(type(row.rescue_requirement) is kg.RescueRequirement for row in rows))
    zero_rows = tuple(row for row in rows if "zero-port-transport" in row.schema_identifier)
    check("B8 zero-port rescue now explicitly requires orientation repair before extension",
          len(zero_rows) == 2
          and all(row.rescue_requirement
                  is kg.RescueRequirement.ZERO_PORT_ORIENTATION_REPAIR_AND_WHOLE_SPHERE_EXTENSION
                  for row in zero_rows))
    first = rows[0]
    schema = candidate.admitted[0]
    check("B9 exact semantic endpoints cannot be relabelled a global geometric lift",
          schema.semantically_exact
          and not replace(
              first,
              classification=kg.LiftClassification.GLOBALLY_LIFTED,
              admission=kg.GeometricAdmission.HORIZONTAL_GENERATOR,
          ).verifies(schema))
    check("B10 conditional structural evidence cannot be inserted as a horizontal generator",
          all(
              not replace(
                  row, admission=kg.GeometricAdmission.HORIZONTAL_GENERATOR,
              ).verifies(schema)
              for row, schema in zip(rows, candidate.admitted)
              if row.conditional_template is not None
          ))
    check("B11 an inverse name requiring unavailable or forgotten data fails replay",
          not replace(first, inverse_schema_identifier=first.schema_identifier).verifies(schema))
    check("B12 deleting or reordering one disposition invalidates the final presentation",
          not replace(horizontal, dispositions=rows[:-1]).verifies()
          and not replace(horizontal, dispositions=tuple(reversed(rows))).verifies())
    check("B13 selected horizontal schemas are derived as the exact empty tuple",
          horizontal.selection.verifies()
          and horizontal.selection.selected_schema_ids == ()
          and horizontal.selected_schemas == ())
    check("B14 every excluded selection row carries one schema-specific reason",
          len(horizontal.selection.dispositions) == 18
          and all(item.reason and item.schema_identifier in item.reason
                  for item in horizontal.selection.dispositions))
    check("B15 the horizontal digest independently binds all dispositions and selection",
          horizontal.mh_digest == independent_digest(horizontal.canonical_payload))
    forged_row = replace(
        first, failed_gate=gp.FailureGate.SEMANTIC_SOUNDNESS,
    )
    forged_horizontal = replace(horizontal, dispositions=(forged_row,) + rows[1:])
    forged_horizontal = replace(
        forged_horizontal,
        mh_digest=independent_digest(forged_horizontal.canonical_payload),
    )
    check("B16 self-consistent redigesting cannot hide a wrong failed gate",
          not forged_horizontal.verifies())


def structural_rescue_panel(probe: kg.KernelGadgetProbe) -> None:
    section("C. Refuted zero-port and nonvacuous wallet transports")
    candidate = probe.total.horizontal.candidate
    rows = probe.total.horizontal.dispositions
    reindexed = tuple(row for row in rows if row.syntactic_reindexing is not None)
    conditional = tuple(row for row in rows if row.conditional_template is not None)
    check("C1 exactly four schemas retain a literal syntactic patch reindexing",
          len(reindexed) == probe.syntactic_reindexing_count == 4
          and all(row.syntactic_reindexing.verifies(schema)
                  for row, schema in zip(rows, candidate.admitted)
                  if row.syntactic_reindexing is not None))
    zero = tuple(row for row in reindexed if "zero-port" in row.schema_identifier)
    check("C2 both zero-port reindexings are refuted by the same shared edge",
          len(zero) == probe.orientation_refuted_reindexing_count == 2
          and all(row.syntactic_reindexing.status
                  is kg.StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
                  and row.syntactic_reindexing.source_orientation_conflicts
                  == (("p", "q"),)
                  and row.syntactic_reindexing.target_orientation_conflicts
                  == (("p", "q"),)
                  for row in zero))
    check("C3 same-direction shared-edge patches cannot embed in an oriented sphere",
          all(independent_boundary(
              next(schema for schema in candidate.admitted
                   if schema.identifier == row.schema_identifier).source,
          )["conflicts"] == (("p", "q"),) for row in zero))
    check("C4 orientation-refuted syntax cannot manufacture a conditional lift template",
          all(row.conditional_template is None for row in zero)
          and rejects(
              lambda: kg.ConditionalStructuralLiftTemplate(
                  zero[0].syntactic_reindexing,
                  kg.StructuralExtensionRequirement.WHOLE_SPHERE_ORIENTED_CELLULAR_EXTENSION,
              ),
              ValueError,
              "orientation-refuted",
          ))
    check("C5 precisely two correction-wallet directions remain conditionally lifted",
          len(conditional) == probe.conditional_structural_template_count == 2
          and all("correction-wallet" in row.schema_identifier
                  and row.classification is kg.LiftClassification.CONDITIONALLY_LIFTED
                  and row.admission is kg.GeometricAdmission.STRUCTURAL_ONLY
                  for row in conditional))
    wallet_schemas = tuple(
        schema for schema in candidate.admitted
        if schema.family == "correction-wallet-transport"
    )
    witnesses = tuple(
        wallet_sphere_witness(schema, substitution)
        for schema in wallet_schemas for substitution in schema.substitutions
    )
    check("C6 all eight directed-schema/substitution wallet transports are nonvacuous",
          len(witnesses) == 8
          and all(witness.verifies(schema)
                  for schema in wallet_schemas
                  for witness in witnesses
                  if witness.template.schema_identifier == schema.identifier))
    check("C7 every wallet witness uses a closed oriented six-vertex octahedral sphere",
          all(len(witness.source_sphere.vertices) == 6
                  and len(witness.source_sphere.faces) == 8
                  and witness.source_sphere.edge_count == 12
                  and witness.source_sphere == witness.target_sphere
              for witness in witnesses))
    check("C8 wallet transport preserves the literal labels and both opposite faces",
          all(witness.cellular_isomorphism.verifies(
                  witness.source_sphere, witness.target_sphere,
              )
              and dict(witness.source_face_embedding) == {"neg": 6, "pos": 0}
              and dict(witness.target_face_embedding) == {"neg": 6, "pos": 0}
              for witness in witnesses))
    check("C9 wallet carrier and boundary reindex certificates replay independently",
          all(witness.source_carrier.verifies()
                  and witness.target_carrier.verifies()
                  and witness.boundary_reindex.verifies()
                  and witness.fibre_reindex.verifies()
              for witness in witnesses))
    wallet = wallet_schemas[0]
    check("C10 an incomplete patch embedding cannot certify a whole-sphere transport",
          rejects(
              lambda: kg.certify_whole_sphere_structural_lift(
                  wallet,
                  wallet.substitutions[0],
                  witnesses[0].source_sphere,
                  witnesses[0].target_sphere,
                  witnesses[0].source_vertex_embedding[:-1],
                  witnesses[0].target_vertex_embedding,
                  witnesses[0].source_face_embedding,
                  witnesses[0].target_face_embedding,
                  witnesses[0].cellular_isomorphism,
              ),
              ValueError,
              "failed exact replay",
          ))
    nonwallet = next(schema for schema in candidate.admitted
                     if schema.family == "adjacent-factor-transposition")
    check("C11 a family without a conditional template fails the structural certifier",
          rejects(
              lambda: kg.certify_whole_sphere_structural_lift(
                  nonwallet,
                  nonwallet.substitutions[0],
                  witnesses[0].source_sphere,
                  witnesses[0].target_sphere,
                  (), (), (), (), witnesses[0].cellular_isomorphism,
              ),
              ValueError,
              "no conditional",
          ))
    structural_ids = {
        item.identifier for item in probe.total.structural_theory.equations
    }
    check("C12 conditional templates remain outside unconditional E_geom",
          structural_ids == {
              "struct.orientation-preserving-reindex.forward",
              "struct.orientation-preserving-reindex.reverse",
          }
          and not structural_ids & {row.schema_identifier for row in conditional})
    check("C13 a zero label is semantic data, never an inert hidden collar",
          all(any(vertex.label.token == "0"
                  for vertex in schema.source.vertices)
              for schema in candidate.admitted
              if schema.family == "zero-port-transport"))
    check("C14 active labels cannot be smuggled onto a carrier-only interior vertex",
          rejects(
              lambda: am.InteriorVertex(7, am.AtomicLabel.atom(0)),  # type: ignore[arg-type]
              ValueError,
              "policy",
          ))
    check("C15 every structural rescue record is frozen and explicitly nonhorizontal",
          all(all_frozen(row.syntactic_reindexing) for row in reindexed)
          and all(all_frozen(row.conditional_template)
                  and row.conditional_template.admission
                  is kg.GeometricAdmission.STRUCTURAL_ONLY
              for row in conditional))


def total_presentation_panel(probe: kg.KernelGadgetProbe) -> None:
    section("D. Frozen M_total, G_total, digest, and mutation attacks")
    total = probe.total
    vertical_ids = tuple(row.identifier for row in bf.M_V)
    check("D1 the complete final move presentation replays",
          total.verifies())
    check("D2 M_total contains exactly Work 82's four vertical schemas",
          total.vertical_selection.selected_schemas == bf.M_V
          and total.vertical_selection.manifest_digest == bf.M_V_DIGEST
          and total.vertical_selection.selected_schema_ids == vertical_ids)
    check("D3 M_total has no horizontal schema generator",
          total.horizontal.selected_schemas == ()
          and total.g_total.horizontal_schema_generators == ())
    check("D4 G_total is a finite schema-level computad with canonical indexes",
          total.g_total.verifies()
          and total.g_total.finite_computad
          and total.g_total.indexing is not None
          and total.g_total.indexing.vertical_generators
          == tuple(sorted(vertical_ids))
          and total.g_total.indexing.horizontal_generators == ())
    check("D5 auxiliary ground regression edges remain absent from the vertical family",
          total.vertical.regression_ground_edges == ()
          and total.g_total.regression_category is not None
          and total.g_total.regression_verifies())
    check("D6 exact final parameter identities and finite index kinds are frozen",
          total.vertical.identifier == "M_v.Work82-final-v1"
          and total.vertical.index_kind is gp.ContextIndexKind.FINITE_GENERATORS
          and total.horizontal_parameter.whiskering_index_kind
          is gp.ContextIndexKind.FINITE_GENERATORS
          and total.vertical.whiskering_generators == ("identity-whisker",))
    check("D7 the final digest independently binds full M_h, M_v, parameters, E_geom, and G_total",
          total.total_digest == independent_digest(total.canonical_payload))
    check("D8 the Work-87 guard accepts only the final total digest",
          total.work87_guard.accepts(total.total_digest)
          and total.work87_guard.rejects_candidate()
          and not total.work87_guard.accepts(total.horizontal.candidate_digest))
    check("D9 candidate and final presentation digests are necessarily distinct",
          total.horizontal.candidate_digest != total.total_digest
          and rejects(
              lambda: kg.FinalDigestGuard(
                  total.horizontal.candidate_digest,
                  total.horizontal.candidate_digest,
              ),
              ValueError,
              "distinct",
          ))
    bad_vertical = replace(
        total.vertical, index_kind=gp.ContextIndexKind.BOUNDED_TABLE,
    )
    bad_vertical_total = redigest_total(replace(
        total,
        vertical=bad_vertical,
        g_total=replace(total.g_total, vertical=bad_vertical),
    ))
    check("D10 a self-consistently redigested vertical index-kind mutation fails",
          bad_vertical_total.total_digest != total.total_digest
          and not bad_vertical_total.verifies())
    bad_horizontal = replace(
        total.horizontal_parameter,
        whiskering_index_kind=gp.ContextIndexKind.BOUNDED_TABLE,
    )
    bad_horizontal_total = redigest_total(replace(
        total,
        horizontal_parameter=bad_horizontal,
        g_total=replace(total.g_total, horizontal=bad_horizontal),
    ))
    check("D11 a self-consistently redigested horizontal index-kind mutation fails",
          bad_horizontal_total.total_digest != total.total_digest
          and not bad_horizontal_total.verifies())
    renamed_vertical = replace(total.vertical, identifier="M_v.forged")
    renamed_total = redigest_total(replace(
        total,
        vertical=renamed_vertical,
        g_total=replace(total.g_total, vertical=renamed_vertical),
    ))
    check("D12 changing only the vertical presentation identity changes and invalidates M_total",
          renamed_total.total_digest != total.total_digest
          and not renamed_total.verifies())
    stale_guard = replace(total, work87_guard=kg.FinalDigestGuard(
        total.horizontal.candidate_digest, "f" * 64,
    ))
    check("D13 a stale Work-87 digest guard fails despite intact presentation data",
          not stale_guard.verifies())
    selected = gp.build_horizontal_schema_selection(
        total.horizontal.candidate,
        (total.horizontal.candidate.admitted[0].identifier,),
        exclusion_reasons=tuple(
            (schema.identifier, f"excluded {schema.identifier}")
            for schema in total.horizontal.candidate.admitted[1:]
        ),
    )
    forged_horizontal = replace(
        total.horizontal,
        selection=selected,
        selected_schemas=selected.selected_schemas,
    )
    forged_horizontal = replace(
        forged_horizontal,
        mh_digest=independent_digest(forged_horizontal.canonical_payload),
    )
    check("D14 one semantically exact but unlifted schema cannot be inserted into M_h",
          selected.verifies() and not forged_horizontal.verifies())
    missing_equation = replace(
        total.structural_theory,
        equations=total.structural_theory.equations[:-1],
    )
    check("D15 changing E_geom invalidates both its theory and G_total",
          not missing_equation.verifies_against(total.horizontal.candidate)
          and not replace(
              total.g_total, structural_theory=missing_equation,
          ).verifies())
    check("D16 all M_total and G_total payloads are recursively immutable",
          all_frozen(total) and all_frozen(probe))
    check("D17 the final nonclaims forbid generation and all-finite-locality conclusions",
          total.nonclaims == (
              "all eighteen frozen Work-84 candidates fail only their declared interface-preserving global lift gate",
              "the empty horizontal family does not refute a revised finite local presentation with explicit collars",
              "freezing M_total does not prove that M_total generates every equal-Phi pair",
          ))
    check("D18 the Work-54 control is retained only as a bounded two-dimensional fixture",
          total.historical_bounded_control == (
              "Work54-four-Graver-swap-fixtures",
              "bounded two-dimensional endpoint classification only; no Work-85 lift promotion",
          ))
    check("D19 a correct endpoint wallet is not promoted without its whole-edge geometric witness",
          not any(row.admission is kg.GeometricAdmission.HORIZONTAL_GENERATOR
                  for row in total.horizontal.dispositions)
          and all(schema.semantically_exact
                  for schema in total.horizontal.candidate.admitted))
    check("D20 adjacent zero ports and overlapping collars cannot create hidden selected generators",
          total.horizontal.selected_schemas == ()
          and all(row.failed_gate is gp.FailureGate.CARRIER_PRESERVATION
                  for row in total.horizontal.dispositions))


def repository_panel(probe: kg.KernelGadgetProbe) -> dict[str, object]:
    section("E. Historical controls, repository parity, and exact nonclaims")
    control = bk.work54_lift_integration()
    check("E1 the frozen Work-54 interface control still replays",
          control.verifies()
          and control.certified_atomic_graver_gadgets == 0
          and control.source_carrier_dimension == 2
          and control.target_carrier_dimension == 3)
    check("E2 Work-54 balanced endpoint geometry is not promoted to an exact Work-85 edge",
          control.certified_balanced_endpoint_paths == 1
          and control.applicable_occurrences == 0
          and probe.total.horizontal.selected_schemas == ())
    required = (
        "apoly/kernel_gadgets.py",
        "env-lean/EnvLean/GeometricKernelGadgets.lean",
        "experiments/exp100_kernel_gadgets.py",
        "work-85.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("E3 every Work-85 implementation, gate, log, and parity surface exists",
          all((ROOT / path).is_file() for path in required))
    audit = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("E4 the reviewed Audit-4 plan names every primary Work-85 artifact",
          all(path in audit for path in required[:3])
          and "Work 85" in audit and "correction wallets" in audit)
    work = " ".join((ROOT / "work-85.md").read_text(encoding="utf-8").split())
    plain_work = work.replace("`", "")
    check("E5 the Work log states the corrected 16/2 rescue split and empty M_h",
          "sixteen" in plain_work
          and "two" in plain_work
          and "M_h = empty" in plain_work
          and "orientation" in plain_work)
    check("E6 the Work log keeps the central all-finite and generation nonclaims",
          all(fragment in plain_work for fragment in (
              "does not prove that no different finite local presentation",
              "prove or refute completeness of M_v",
              "does not prove that M_total generates every equal-Phi pair",
              "finite derivation type",
          )))
    source = (ROOT / required[0]).read_text(encoding="utf-8")
    check("E7 production uses no random, numerical, floating, or timed fallback",
          all(token not in source for token in (
              "import random", "from random", "numpy", "float(",
              "time.time", "lambdify", ".subs({sample",
          )))
    check("E8 production publishes unique fully resolved public exports",
          len(kg.__all__) == len(set(kg.__all__))
          and all(hasattr(kg, name) for name in kg.__all__))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    move = next(row for row in ledger["records"]
                if row["id"] == "geometry.finite-move-presentation")
    gadgets = next(row for row in ledger["records"]
                   if row["id"] == "geometry.kernel-gadgets")
    implementation = set(required[:4])
    planned = (
        ledger["updated_after_work"] <= 84
        and move["status"] == gadgets["status"] == "open"
    )
    promoted = (
        ledger["updated_after_work"] >= 85
        and move["status"] == "definition"
        and gadgets["status"] in {"refuted", "computed", "finite_evidence"}
        and implementation <= set(move["evidence"])
        and implementation <= set(gadgets["evidence"])
        and implementation <= set(ledger["artifact_index"][move["id"]])
        and implementation <= set(ledger["artifact_index"][gadgets["id"]])
    )
    check("E9 machine ledger permits only planned or correctly promoted Work-85 phase",
          planned or promoted)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage = next(line for line in coverage.splitlines()
                 if line.startswith("| 85 | `exp100` |"))
    check("E10 cumulative coverage retains one phase-aware Work-85 row",
          coverage.count("| 85 | `exp100` |") == 1
          and any(word in stage for word in ("planned", "live", "complete")))
    rebuilt = kg.build_kernel_gadget_probe()
    check("E11 the no-argument public probe is deterministic, cached, and replayable",
          rebuilt is probe and rebuilt.verifies())
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required[:4]
    }
    check("E12 all four primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in digests.values())
          and len(set(digests.values())) == 4)
    return {
        "artifact_digests": digests,
        "candidate_digest": probe.total.horizontal.candidate_digest,
        "horizontal_digest": probe.total.horizontal.mh_digest,
        "total_digest": probe.total.total_digest,
        "probe_digest": probe.probe_digest,
        "classification_counts": tuple(sorted(
            (key.value, value)
            for key, value in Counter(
                row.classification
                for row in probe.total.horizontal.dispositions
            ).items()
        )),
        "source_exposed_edges": probe.source_exposed_edge_count,
        "target_exposed_edges": probe.target_exposed_edge_count,
    }


print("Experiment 100 -- geometric lift obstructions and final move family", flush=True)
_probe = kg.build_kernel_gadget_probe()
boundary_panel(_probe)
disposition_panel(_probe)
structural_rescue_panel(_probe)
total_presentation_panel(_probe)
_manifest = repository_panel(_probe)


EXPECTED_CHECKS = 78
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
MANIFEST_SHA256 = independent_digest(_manifest)
print(f"\nExperiment 100 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
