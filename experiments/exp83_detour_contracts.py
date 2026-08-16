"""Experiment 83 -- Detour-1 object/source dictionary and ledger gate.

Run in the pinned ``apoly`` environment.  Sage is required only for the exact
GKZ replay in section C; all dictionary contracts themselves are pure Python.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import itertools
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import detour_dictionary as dd  # noqa: E402
from apoly import realization_scheme as rs  # noqa: E402
from apoly.polytope_invariants import build_secondary_polytope  # noqa: E402
from apoly.secondary import flip_graph, triangulations_convex_ngon  # noqa: E402


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASSED
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def strict_json(path: Path) -> dict:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result

    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(value, dict):
        raise TypeError("ledger must contain one JSON object")
    return value


def parity_rows(path: Path) -> tuple[tuple[str, str, str], ...]:
    text = path.read_text(encoding="utf-8")
    block = text.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    rows = []
    for line in block.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if len(cells) == 4:
            rows.append((cells[0].strip("`"), cells[1].strip("`"),
                         cells[2].strip("`")))
    return tuple(rows)


def cross(first: tuple[int, int], second: tuple[int, int]) -> bool:
    if set(first) & set(second):
        return False
    a, b = sorted(first)
    c, d = sorted(second)
    return (a < c < b) != (a < d < b)


print("Experiment 83 -- Detour-1 source/object contract gate")

section("A. Deeply immutable typed dictionary")

report = dd.audit_dictionary()
check("A1 the canonical dictionary independently replays", report.verify())
check("A2 the canonical manifest has the frozen cardinalities",
      (report.object_count, report.relation_count, report.source_count,
       report.source_obligation_count, report.stage_count)
      == (23, 17, 16, 0, 11), report)
check("A3 the canonical digest is load-bearing",
      report.digest == "c31054d014f8a67e6dd809d59804b78933aa1afed03bb32347d866a7c9a36e9b",
      report.digest)
check("A4 all source pins carry versioned primary locators",
      all(source.url.startswith(("https://arxiv.org/", "https://doi.org/"))
          and source.locator and source.explicit_nonclaim
          for source in dd.source_manifest()))
check("A5 every imported relation cites a resolved source pin",
      all(relation.source_ids
          for relation in dd.relation_manifest()
          if relation.evidence_kind in {
              dd.EvidenceKind.IMPORTED_PRIMARY_THEOREM,
              dd.EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED,
          }))
check("A6 the Work-76/77 source pins resolve the final obligation",
      not dd.source_obligations()
      and {
          "rsw-rank2-modular-v4",
          "proudfoot-speyer-broken-circuit-v2",
          "ahk-hodge-combinatorial-geometries-v2",
      } <= {source.identifier for source in dd.source_manifest()})
check("A7 mutable source containers fail closed",
      rejects(lambda: replace(dd.source_manifest()[0], authors=["mutable"]),
              TypeError, "tuple"))
check("A8 Boolean dimensions fail closed",
      rejects(lambda: dd.DimensionSpec(intrinsic=True), TypeError,
              "nonnegative integer"))
check("A9 floating face counts fail closed",
      rejects(lambda: dd.FaceCountSpec(("vertices",), (14.0,)), TypeError,
              "nonnegative integers"))
check("A10 malformed count orders fail closed",
      rejects(lambda: dd.FaceCountSpec(("vertices", "edges"), (14,)),
              ValueError, "equal length"))
check("A11 missing source locators fail closed",
      rejects(lambda: replace(dd.source_manifest()[0], locator=""), TypeError,
              "nonempty"))

stage_manifest = dd.detour_stage_manifest()
check("A12 Work 68--78 are one contiguous manifest",
      tuple(item.work for item in stage_manifest) == tuple(range(68, 79)))
check("A13 experiment numbers are exactly exp83--exp93",
      tuple(int(Path(item.experiment).stem[3:5]) for item in stage_manifest)
      == tuple(range(83, 94)))
check("A14 every stage has one distinct stable identifier",
      len({item.claim_id for item in stage_manifest}) == 11)
check("A15 reintroducing an unresolved source obligation fails closed",
      not dd.audit_dictionary(obligations=(dd.SourceObligation(
          "forged-unresolved-source", 77, "already resolved in Work 77"
      ),)).valid)
check("A16 unversioned arXiv locators are rejected",
      rejects(lambda: replace(
          dd.source_manifest()[1],
          url="https://arxiv.org/abs/math/0208229",
      ), ValueError, "version-qualified"))

section("B. Primal, dual, fan, and moduli contracts")

objects = {item.identifier: item for item in dd.object_manifest()}
relations = {item.identifier: item for item in dd.relation_manifest()}


def face_counts(identifier: str, order: tuple[str, ...]) -> tuple[int, ...]:
    return next(spec.values for spec in objects[identifier].face_counts
                if spec.order == order)


check("B1 the primal Work-55 f-vector is ordered vertices/edges/facets",
      face_counts("hexagon-gkz-associahedron",
                  ("vertices", "edges", "facets")) == (14, 21, 9))
check("B2 the reversed tuple belongs to the dual cluster boundary",
      face_counts("a3-cluster-complex",
                  ("vertices", "edges", "triangles")) == (9, 21, 14))
check("B3 the primal facet split retains six pentagons and three squares",
      face_counts("hexagon-gkz-associahedron",
                  ("pentagonal_facets", "square_facets")) == (6, 3))
check("B4 cluster/primal comparison is anti-isomorphism, not equality",
      relations["cluster-polar-duality"].kind
      is dd.RelationKind.FACE_POSET_ANTI_ISOMORPHISM)
check("B5 positive/GKZ fans are only combinatorially equivalent",
      relations["positive-to-secondary-combinatorics"].kind
      is dd.RelationKind.COMBINATORIAL_EQUIVALENCE)
check("B6 positive and full tropical fans have 14 versus 105 maximal cones",
      objects["positive-trop-gr26"].maximal_cones == 14
      and objects["full-trop-gr26"].maximal_cones == 105)
check("B7 the full tropical link is retained separately",
      face_counts("full-trop-gr26",
                  ("link_vertices", "link_edges", "link_triangles"))
      == (25, 105, 105))
check("B8 tropical dimensions separate ambient, lineality and quotient fan",
      objects["full-trop-gr26"].dimensions
      == dd.DimensionSpec(15, 6, 9, 3, 2,
                          "Pluecker weight space modulo w_ij=a_i+a_j"))
check("B9 the full Groebner fan is a nine-dimensional quotient ambient fan",
      objects["plucker-gr26-grobner-fan"].dimensions.intrinsic == 9
      and objects["plucker-gr26-grobner-fan"].maximal_cones is None)
check("B10 positive and full tropical fans are strict dictionary objects",
      relations["positive-versus-full-tropical"].kind
      is dd.RelationKind.STRICT_DISTINCTION)
check("B10b the positive fan is also retained as a strict subfan",
      relations["positive-in-full-tropical"].kind is dd.RelationKind.SUBFAN)
check("B11 the whole real Mbar spaces retain 60 and 12 chambers",
      objects["mbar06-real"].chamber_count == 60
      and objects["mbar05-real"].chamber_count == 12)
check("B12 Devadoss K5/K4 conventions stay attached to their chambers",
      objects["mbar06-real-chamber"].convention
      == "K5 in Devadoss's convention"
      and objects["mbar05-real-chamber"].convention
      == "K4 in Devadoss's convention")
check("B13 Kapranov preserves six and targets the complex compactification",
      (relations["kapranov-index-six"].source,
       relations["kapranov-index-six"].target)
      == ("chow-gr26-torus", "mbar06-complex"))
check("B14 complex open and compact four-point moduli are distinct IDs",
      objects["m04-complex"].notes.startswith("P1(C) minus")
      and objects["mbar04-complex"].notes.startswith("P1(C),"))
check("B15 M_(0,4) and fixed-surface X-moduli are rejected as equal",
      relations["m04-versus-surface-x-moduli"].kind
      is dd.RelationKind.STRICT_DISTINCTION
      and objects["m04-complex"].dimensions.intrinsic == 1
      and objects["four-punctured-pgl2-x-moduli"].dimensions.intrinsic == 6)
check("B16 the Work-65 fiber explicitly retains rank-two integral H1",
      objects["work65-legendre-h1-slopes"].kind
      is dd.ObjectKind.LOCAL_SYSTEM
      and "rank-two" in objects["work65-legendre-h1-slopes"].notes)
check("B17 open and compact forgetful comparisons are planned separately",
      (relations["forget-six-to-four-open"].source,
       relations["forget-six-to-four-open"].target,
       relations["forget-six-to-four-compact"].source,
       relations["forget-six-to-four-compact"].target)
      == ("m06-complex", "m04-complex", "mbar06-complex",
          "mbar04-complex"))
check("B18 no relation feeds a GKZ vector directly to a cross-ratio object",
      not any(item.source == "hexagon-gkz-associahedron"
              and item.target in {"m04-complex", "work65-u24-quotient"}
              for item in relations.values()))
check("B19 no relation claims monodromy from one real chamber",
      not any(item.source == "mbar06-real-chamber"
              and "monodromy" in item.statement.lower()
              for item in relations.values()))
check("B20 projected targets are typed as vertices, graphs, and face posets",
      relations["triangulations-to-gkz-vertices"].target_aspect
      is dd.ObjectAspect.VERTEX_SET
      and relations["flips-to-gkz-one-skeleton"].target_aspect
      is dd.ObjectAspect.ONE_SKELETON
      and relations["cluster-polar-duality"].target_aspect
      is dd.ObjectAspect.BOUNDARY_FACE_POSET)
check("B21 project-specific imported comparisons include replay evidence",
      all(relations[item].evidence_kind
          is dd.EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED
          and relations[item].source_ids and relations[item].project_artifacts
          for item in {
              "cluster-polar-duality",
              "positive-to-secondary-combinatorics",
              "mbar06-chamber-associahedron",
          }))

section("C. Independent finite and exact project replays")

graph = flip_graph(6)
check("C1 the exhaustive enumerator returns 14 hexagon triangulations",
      len(triangulations_convex_ngon(6)) == 14)
check("C2 its complete flip graph has 14 vertices and 21 edges",
      len(graph["triangulations"]) == 14 and len(graph["edges"]) == 21)
check("C3 every hexagon triangulation has flip degree three",
      Counter(map(len, graph["adj"].values())) == Counter({3: 14}))

diagonals = tuple(
    (left, right)
    for left, right in itertools.combinations(range(6), 2)
    if right != left + 1 and (left, right) != (0, 5)
)
compatible_pairs = tuple(
    pair for pair in itertools.combinations(diagonals, 2)
    if not cross(*pair)
)
clusters = tuple(
    candidate for candidate in itertools.combinations(diagonals, 3)
    if all(not cross(*pair) for pair in itertools.combinations(candidate, 2))
)
check("C4 independent diagonal enumeration gives nine mutable variables",
      len(diagonals) == 9)
check("C5 independent compatibility enumeration gives 21 cluster edges",
      len(compatible_pairs) == 21)
check("C6 independent maximal compatibility gives 14 clusters of size three",
      len(clusters) == 14 and all(len(item) == 3 for item in clusters))

secondary = build_secondary_polytope()
check("C7 exact GKZ construction has dimension three",
      secondary.polyhedron.dimension() == 3)
check("C8 exact GKZ f-vector is the augmented primal vector",
      tuple(secondary.polyhedron.f_vector()) == (1, 14, 21, 9, 1))
check("C9 exact facet sizes are six pentagons and three squares",
      Counter(map(len, secondary.facet_vertices)) == Counter({5: 6, 4: 3}))
check("C10 exact GKZ one-skeleton equals the complete flip graph",
      len(secondary.edges) == 21
      and secondary.edges == tuple(sorted((a, b) for a, b, _ in graph["edges"])))

moduli = rs.moduli_quotient_certificate()
check("C11 the Work-65 ordered cross-ratio certificate replays", moduli.verifies())
check("C12 the complex ordered base retains exactly 0,1,infinity",
      moduli.punctures == ((0, 1), (1, 1), (1, 0))
      and moduli.ordered_pi1.generators
      == ("gamma_0", "gamma_1", "gamma_infinity"))

section("D. Adversarial conflation controls")

object_tuple = dd.object_manifest()
relation_tuple = dd.relation_manifest()


def replace_object(identifier: str, **changes) -> tuple[dd.ObjectRecord, ...]:
    return tuple(replace(item, **changes) if item.identifier == identifier else item
                 for item in object_tuple)


def replace_relation(identifier: str, **changes) \
        -> tuple[dd.DictionaryRelation, ...]:
    return tuple(replace(item, **changes) if item.identifier == identifier else item
                 for item in relation_tuple)


bad_primal = replace_object(
    "hexagon-gkz-associahedron",
    face_counts=(dd.FaceCountSpec(("vertices", "edges", "facets"),
                                  (9, 21, 14)),),
)
check("D1 reversed f-vector is rejected on the primal object",
      not dd.audit_dictionary(objects=bad_primal).valid)
bad_dual = replace_object(
    "a3-cluster-complex",
    face_counts=(dd.FaceCountSpec(("vertices", "edges", "triangles"),
                                  (14, 21, 9)),),
)
check("D2 primal f-vector is rejected on the dual cluster object",
      not dd.audit_dictionary(objects=bad_dual).valid)
check("D3 six total facets are rejected",
      not dd.audit_dictionary(objects=replace_object(
          "hexagon-gkz-associahedron",
          face_counts=(dd.FaceCountSpec(("vertices", "edges", "facets"),
                                        (14, 21, 6)),),
      )).valid)
check("D4 positive fan cannot be relabelled as all 105 tropical cones",
      not dd.audit_dictionary(objects=replace_object(
          "positive-trop-gr26", maximal_cones=105
      )).valid)
check("D5 full tropical fan cannot be collapsed to 14 cones",
      not dd.audit_dictionary(objects=replace_object(
          "full-trop-gr26", maximal_cones=14
      )).valid)
check("D6 the whole Mbar_(0,6)(R) cannot be one chamber",
      not dd.audit_dictionary(objects=replace_object(
          "mbar06-real", chamber_count=1
      )).valid)
check("D7 a rank-one Work-65 payload is rejected",
      not dd.audit_dictionary(objects=replace_object(
          "work65-legendre-h1-slopes", notes="rank-one local system"
      )).valid)
check("D8 positive/GKZ fan equality cannot replace combinatorial equivalence",
      not dd.audit_dictionary(relations=replace_relation(
          "positive-to-secondary-combinatorics",
          kind=dd.RelationKind.GRAPH_ISOMORPHISM,
      )).valid)
check("D9 Kapranov's index-six target cannot be changed to M_(0,4)",
      not dd.audit_dictionary(relations=replace_relation(
          "kapranov-index-six", target="m04-complex"
      )).valid)
check("D10 M_(0,4) cannot be promoted to the fixed surface",
      not dd.audit_dictionary(relations=replace_relation(
          "m04-versus-surface-x-moduli",
          kind=dd.RelationKind.COMBINATORIAL_EQUIVALENCE,
          evidence_kind=dd.EvidenceKind.IMPORTED_PRIMARY_THEOREM,
      )).valid)
check("D11 an unresolved source obligation cannot support a theorem relation",
      not dd.audit_dictionary(relations=replace_relation(
          "cluster-polar-duality",
          source_ids=("work77-primary-matroid-hodge",),
      )).valid)
check("D12 count coincidence cannot create a relation with unknown endpoints",
      not dd.audit_dictionary(relations=relation_tuple + (
          dd.DictionaryRelation(
              "coincidence", "unknown-fourteen", "hexagon-triangulations",
              dd.RelationKind.BIJECTION, dd.EvidenceKind.PLANNED_MAP,
              "both were said to have fourteen items",
              explicit_nonclaim="no map has been constructed",
          ),
      )).valid)
check("D13 duplicate object IDs are rejected",
      not dd.audit_dictionary(objects=object_tuple + (object_tuple[0],)).valid)
check("D14 a forged noncontiguous stage manifest is rejected",
      not dd.audit_dictionary(stages=stage_manifest[:-1]).valid)
check("D15 removing a required object is rejected",
      not dd.audit_dictionary(objects=object_tuple[:-1]).valid)
check("D16 removing a required comparison edge is rejected",
      not dd.audit_dictionary(relations=relation_tuple[:-1]).valid)
check("D17 redundant count fields cannot contradict the primal f-vector",
      not dd.audit_dictionary(objects=replace_object(
          "hexagon-gkz-associahedron", vertex_count=999
      )).valid)
check("D18 the Mbar_(0,5) pentagon cannot be relabelled as a 3D K5",
      not dd.audit_dictionary(objects=replace_object(
          "mbar05-real-chamber",
          dimensions=dd.DimensionSpec(
              intrinsic=3, convention="real manifold-with-corners dimension"
          ),
          face_counts=(dd.FaceCountSpec(
              ("vertices", "edges", "facets"), (14, 21, 9)
          ),),
          index_n=6,
          convention="K5 in Devadoss's convention",
      )).valid)
check("D19 a known-endpoint relation with the wrong view signature is rejected",
      not dd.audit_dictionary(relations=relation_tuple + (
          dd.DictionaryRelation(
              "wrong-view-graph", "m04-complex",
              "four-punctured-pgl2-x-moduli",
              dd.RelationKind.GRAPH_ISOMORPHISM,
              dd.EvidenceKind.REJECTED_IDENTIFICATION,
              "a deliberately ill-typed graph comparison",
          ),
      )).valid)

section("E. Historical Audit-3 snapshot and cumulative Detour ledger")

ledger = strict_json(ROOT / "theorem-ledger.json")
record_list = ledger["records"]
records = {record["id"]: record for record in record_list}
artifact_index = ledger["artifact_index"]
artifact_items = tuple(artifact_index.items())
audit3_rows = parity_rows(ROOT / "audit-3-coverage.md")
detour_rows = parity_rows(ROOT / "detour-1-coverage.md")
audit3_ids = {item for item, _status, _disposition in audit3_rows}
live_ids = {item for item, _status, _disposition in detour_rows}
detour_ids = {stage.claim_id for stage in stage_manifest}
dispositions = ledger["markdown_disposition_mapping"]

check("E1 Audit 3 remains an exact 70-record historical snapshot",
      len(audit3_rows) == len(audit3_ids) == 70)
historical_payload = {
    "records": {item: records[item] for item in sorted(audit3_ids)},
    "artifact_index": {
        item: artifact_index[item] for item in sorted(audit3_ids)
    },
    "coverage_rows": audit3_rows,
}
historical_digest = hashlib.sha256(json.dumps(
    historical_payload, sort_keys=True, separators=(",", ":")
).encode()).hexdigest()
check("E1b all 70 historical records, artifacts, and rows have the frozen digest",
      historical_digest
      == "cfa9c8650028f46e52a8db96ac9ccf0edb52c4df060a27bd43e75af00efc427b",
      historical_digest)
check("E2 Detour 1 adds exactly eleven disjoint stable identifiers",
      len(detour_ids) == 11 and audit3_ids.isdisjoint(detour_ids))
detour_order = tuple(item for item, _status, _disposition in detour_rows)
check("E3 the cumulative ledger retains the exact 81-record Detour prefix",
      len(detour_rows) == len(live_ids) == 81
      and len(record_list) == len(records) == len(artifact_index)
      and set(records) == set(artifact_index)
      and tuple(record["id"] for record in record_list[:81]) == detour_order
      and tuple(item for item, _paths in artifact_items[:81]) == detour_order
      and live_ids == audit3_ids | detour_ids)
check("E4 historical completion, Detour start, and live update remain separate",
      ledger.get("audit3_completed_after_work") == 67
      and ledger.get("detour1_started_after_work") == 68
      and ledger.get("updated_after_work", 0) >= 68)
check("E5 the frozen Work-68 record remains a definition",
      records["detour.object-source-dictionary"]["status"] == "definition")
check("E6 cumulative Markdown rows match every machine status/disposition",
      all((status, disposition)
          == (records[item]["status"],
              dispositions[records[item]["status"]])
          for item, status, disposition in detour_rows))
check("E7 every indexed live artifact exists and is cited as evidence",
      all((ROOT / path).is_file()
          and path in " ".join(records[item]["evidence"])
          for item, paths in artifact_index.items() for path in paths))
check("E8 the Work-68 dictionary artifact is indexed exactly",
      set(artifact_index["detour.object-source-dictionary"])
      == {"apoly/detour_dictionary.py", "experiments/exp83_detour_contracts.py",
          "work-68.md", "detour-1-coverage.md"})
check("E9 every later stage remains visible with a declared live disposition",
      {item for item, _status, _disposition in detour_rows if item in detour_ids}
      == detour_ids
      and all(status in ledger["status_vocabulary"]
              and disposition == dispositions[status]
              for item, status, disposition in detour_rows
              if item in detour_ids))
work68_record = records["detour.object-source-dictionary"]
check("E10 Work-68 ledger quantifiers match the canonical manifest",
      work68_record["quantifiers"]
      == ("all 23 named dictionary objects, 17 typed relations with endpoint "
          "aspects, sixteen resolved primary-source pins, no unresolved "
          "source obligations, and all eleven Work-68--78 stage contracts")
      and any("sixteen primary-source statements" in item
              for item in work68_record["hypotheses"]))

print(f"\nAll {PASSED} Detour-1 contract checks passed.")
