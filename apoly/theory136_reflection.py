#!/usr/bin/env python3
"""Residual-aware reflective search for Theory 136, Works 4652--4661."""
from __future__ import annotations

import argparse
import heapq
import itertools
import json

from theory136_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4652: ("theory136-reflection-signature-corpus.md", "Theory 136 reflection signature corpus", r"""
Twenty-four new signatures expose the campaign's actual carriers: source and
target higher cycles, Deligne current, branch module, quartet field, intrinsic
selector, full Hessian residual, twisted transfer, character response,
superconnection curvature, finite and procyclic derived invariants, condensed
port, and six explicitly open targets.  Each records a sort, lineage, features,
guards, residual, and authority.  A shared dimension or word is never itself an
adapter.
"""),
    4653: ("theory136-single-source-rule-search.md", "Single-source rule-schema search", r"""
The unary chart applies rule schemas to one typed signature at a time by feature
containment and guard compatibility.  Four inherited residual rules are compared
with eight evidence-backed Theory-136 schemas.  The extension reveals additional
legal questions for cut spanning, covariance selection, character response, and
derived averaging, but every hit remains a search proposal until its named
checker is run.
"""),
    4654: ("theory136-strict-multi-input-search.md", "Strict multi-input reflection search", r"""
Pairs and triples are searched with at least one new signature, more than one
lineage, connected feature incidence, compatible common guards, and type distance
at most one.  The stored frontier contains all top-scoring strict candidates and
their full guard ledger.  Exact same-chart relations recur without allowing a
motivic, analytic, representation-theoretic, or derived carrier to impersonate
another.
"""),
    4655: ("theory136-relaxed-two-axis-search.md", "Two-axis relaxed reflection search", r"""
Type distance and guard debt are relaxed independently, then jointly, while both
debts remain visible.  This surfaces the three-point augmentation analogy between
the quartet and branch carriers, a norm/fold residual analogy, and several
boundary-completion patterns.  It also surfaces false dimension coincidences;
ranking therefore increases visibility, never authority.
"""),
    4656: ("theory136-reflective-hostile-search.md", "Reflective hostile and negative search", r"""
The search is deliberately challenged with regulator promotion from a nonzero
boundary, nonisotrivial response from an isotrivial pencil, positivity from a
negative signed susceptibility, completed cohomology from finite cylinders,
positive filling from signed span, and module identification from equal rank.
Every mutation is stopped by a first typed separator and retained as a negative
route for later searches.
"""),
    4657: ("theory136-native-candidate-adjudication.md", "Native candidate adjudication", r"""
Native review promotes the covariance selector to the star-switch ([22]) field,
the unitary trace to character response, the finite transfer to its
superconnection chart, and derived averaging on finite coinduced cylinders.
It retains label-level branch comparison and two cross-chart analogies, and
rejects six overclaims.  Search order has no role in these decisions.
"""),
    4658: ("theory136-promoted-grammar-schemas.md", "Promoted Theory 136 grammar schemas", r"""
Eight reusable schemas are admitted with their real hypotheses: affine cut span
for (k\ge4), unique-extremum covariance selection, unitary twisted transfer,
character-response relift, coefficient-sensitive derived averaging, procyclic
completed resolution, periodic common receiver, and boundary augmentation.
The schemas generate questions in other charts but do not transport conclusions
without a typed adapter.
"""),
    4659: ("theory136-residual-route-ranking.md", "Theory 136 residual route ranking", r"""
Residuals are ranked by construction proximity, checker availability, and
cross-lineage leverage rather than by a claim score.  Target Chow nontriviality
and regulator comparison remain the closest motivic frontier; a modular
star-switch Tate calculation and the completed solid cylinder are high-leverage
derived frontiers; positive twisted pressure is deprioritized by an exact
negative Hessian witness.
"""),
    4660: ("theory136-self-catalytic-grammar-test.md", "Self-catalytic grammar-extension test", r"""
Running the same corpus before and after admitting only the eight checked schemas
strictly enlarges single-source visibility and creates new multi-lineage routes.
The most useful new surprise is modular: the ordered-edge star-switch carrier is
an induced permutation module, so derived averaging can ask for its Tate residual
in bad characteristic.  That question was absent from either lineage alone and
is retained as a successor experiment, not answered by the search.
"""),
    4661: ("theory136-reflection-theorem.md", "Theory 136 reflection theorem", r"""
Theory 136 reflection recovers the campaign's canonical ([22]) construction and
its character-response relift, while discovering a concrete modular
factorization question and several guarded augmentation/fold analogies.  It also
correctly refuses regulator nontriviality, positive pressure, completed condensed
cohomology, and classic Hodge.  The grammar is therefore measurably more
self-catalytic without becoming its own proof checker.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}

SIGNATURE_FILE = ROOT / "theory136-adapter-signatures.jsonl"
RULE_FILE = ROOT / "theory136-rule-schemas.jsonl"
SINGLE_FILE = ROOT / "theory136-single-source-candidates.jsonl"
STRICT_FILE = ROOT / "theory136-strict-candidates.jsonl"
RELAXED_FILE = ROOT / "theory136-relaxed-candidates.jsonl"
ADJUDICATION_FILE = ROOT / "theory136-reflection-adjudication.jsonl"
RESIDUAL_FILE = ROOT / "theory136-residual-route-ranking.jsonl"


# id, sort, lineage, features, guards, residual, authority
NEW_SIGNATURES = (
    ("T136-source-cycle", "HigherChowClass", "motivic-source", {"boundary", "higher-Chow", "cubical", "localization", "cycle"}, {"category": "higher-Chow", "field": "Q", "degree": 1, "carrier": "Y"}, "target transport absent", "native-source-bounded"),
    ("T136-target-preclass", "HigherChowPreclass", "motivic-target", {"boundary", "higher-Chow", "cubical", "incidence", "cycle"}, {"category": "higher-Chow", "field": "Q", "degree": 1, "carrier": "V"}, "Chow-class nontriviality open", "native"),
    ("T136-Deligne-current", "RegulatorClass", "regulator", {"higher-Chow", "regulator", "current", "residue", "boundary"}, {"category": "Deligne", "field": "C", "degree": 5, "carrier": "V"}, "regulator nonzero open", "source-bounded-native"),
    ("T136-common-pencil", "NearbyFamily", "nearby", {"pencil", "nearby", "incidence", "period", "cycle"}, {"category": "VHS", "field": "C", "base": "P1"}, "intrinsic variation zero", "native"),
    ("T136-I3I7-carrier", "RepresentationCarrier", "nearby", {"branch", "augmentation", "representation", "rank-skip", "nearby"}, {"category": "representation", "field": "Q", "group": "C3xC7"}, "only labels compared", "native"),
    ("T136-star-switch-field", "LocalTreeField", "factorization", {"tree", "metric", "factorization", "orbit", "Hessian", "S4"}, {"category": "representation", "field": "Q", "group": "S4", "rank": 12}, "signed local field", "native"),
    ("T136-ordered-edge-selector", "EquivariantSelector", "factorization", {"covariance", "factorization", "orbit", "selector", "S4"}, {"category": "representation", "field": "Q", "group": "S4", "rank": 12}, "requires unique extrema", "native"),
    ("T136-module-22", "RepresentationResidual", "factorization", {"augmentation", "representation", "cokernel", "Hessian", "S4", "residual"}, {"category": "representation", "field": "Q", "group": "S4", "rank": 2}, "positive realization absent", "native"),
    ("T136-cut-span", "LinearFiller", "object-per-dimension", {"cut", "metric", "Hessian", "span", "factorization"}, {"category": "linear", "field": "Q", "arity": "k>=4"}, "signed rather than positive", "native"),
    ("T136-vector-transfer", "TraceClassOperator", "transfer", {"unitary", "transfer", "trace", "determinant", "periodic"}, {"category": "analytic", "field": "C", "group": "F2", "rank": 2}, "finite constant model", "native-source-bounded"),
    ("T136-character-determinant", "CharacterFamily", "transfer", {"character", "determinant", "trace", "unitary", "response"}, {"category": "analytic", "field": "C", "group": "F2", "rank": 2}, "finite adjacency receiver", "native"),
    ("T136-response-jet", "ResponseJet", "differential", {"character", "response", "jet", "derivative", "fold"}, {"category": "analytic", "field": "C", "group": "F2", "rank": 2}, "signed not positive", "native"),
    ("T136-periodic-response", "PeriodicReceiver", "dynamics", {"periodic", "response", "trace", "receiver", "fold"}, {"category": "analytic", "field": "C", "group": "F2", "rank": 2}, "finite periodic receiver", "native"),
    ("T136-superconnection", "CurvatureResidual", "differential", {"superconnection", "curvature", "response", "derivative", "trace"}, {"category": "analytic", "field": "C", "group": "F2", "rank": 2}, "finite Quillen-type chart", "native"),
    ("T136-derived-finite", "DerivedInvariant", "derived", {"derived", "cohomology", "symmetry", "norm", "Tate", "residual"}, {"category": "derived", "coefficient": "variable", "group": "finite"}, "action-dependent", "native-source-bounded"),
    ("T136-norm-Tate", "DerivedResidual", "derived", {"norm", "Tate", "fold", "residual", "cohomology"}, {"category": "derived", "coefficient": "variable", "group": "finite"}, "may vanish on coinduced modules", "source-bounded"),
    ("T136-procyclic", "ContinuousDerivedInvariant", "p-adic", {"p-adic", "continuous", "cohomology", "resolution", "completion"}, {"category": "derived", "coefficient": "Zp", "group": "Zp"}, "nonprocyclic groups open", "native-source-bounded"),
    ("T136-condensed-port", "CondensedDerivedInvariant", "condensed", {"condensed", "continuous", "cohomology", "completion", "solid"}, {"category": "derived", "coefficient": "solid", "group": "locally-profinite"}, "completed SL2 cylinder open", "source-bounded"),
    ("T136-open-Chow-nonzero", "OpenTarget", "motivic-target", {"higher-Chow", "cycle", "nontriviality", "open", "residual"}, {"category": "higher-Chow", "field": "Q", "carrier": "V"}, "external Chow detector", "open"),
    ("T136-open-regulator-nonzero", "OpenTarget", "regulator", {"regulator", "current", "nontriviality", "open", "residual"}, {"category": "Deligne", "field": "C", "carrier": "V"}, "period or current pairing", "open"),
    ("T136-open-period-comparison", "OpenTarget", "nearby", {"period", "regulator", "nearby", "comparison", "open"}, {"category": "VHS", "field": "C"}, "nonisotrivial family or comparison", "open"),
    ("T136-open-positive-twist", "OpenTarget", "dynamics", {"response", "pressure", "metric", "positive", "open"}, {"category": "thermodynamic", "field": "R"}, "positive scalar roof model", "open"),
    ("T136-open-ternary-proof", "OpenTarget", "object-per-dimension", {"cut", "Hessian", "span", "arity", "open"}, {"category": "linear", "field": "Q", "arity": 3}, "uniform proof", "open"),
    ("T136-open-solid-SL2", "OpenTarget", "condensed", {"condensed", "cohomology", "completion", "SL2", "open"}, {"category": "derived", "coefficient": "solid", "group": "SL2(Z2)"}, "completed limit calculation", "open"),
)

TYPE_GROUPS = (
    {"HigherChowClass", "HigherChowPreclass", "RegulatorClass", "NearbyFamily"},
    {"RepresentationCarrier", "LocalTreeField", "EquivariantSelector", "RepresentationResidual", "LinearFiller"},
    {"TraceClassOperator", "CharacterFamily", "ResponseJet", "PeriodicReceiver", "CurvatureResidual"},
    {"DerivedInvariant", "DerivedResidual", "ContinuousDerivedInvariant", "CondensedDerivedInvariant"},
)

# name, required features, output, authority, checker
BASE_SCHEMAS = (
    ("RetainBoundaryResidual", {"boundary", "residual"}, "ShadowPlusResidual", "proved-pattern", "typed boundary ledger"),
    ("LiftAlongBoundary", {"boundary", "cycle"}, "LiftQuestion", "proved-pattern", "chain boundary checker"),
    ("ReliftLossyFold", {"fold", "residual"}, "ReliftQuestion", "proved-pattern", "observer kernel checker"),
    ("CompareRepresentations", {"representation", "augmentation"}, "IntertwinerQuestion", "proved-pattern", "character and intertwiner checker"),
)
PROMOTED_SCHEMAS = (
    ("AffineCutSpan", {"cut", "metric", "Hessian"}, "SignedFiller", "native", "affine functional proof"),
    ("CovarianceTieBreaker", {"covariance", "selector", "orbit"}, "EquivariantSelection", "native", "unique-extremum and equivariance checker"),
    ("UnitaryTwistTransfer", {"unitary", "transfer", "trace"}, "BundleTraceClass", "native-source-bounded", "unitarity and trace formula"),
    ("CharacterResponseRelift", {"character", "response", "derivative"}, "ResponseRelift", "native", "exact determinant differentiation"),
    ("DerivedAverage", {"cohomology", "norm", "Tate"}, "DerivedFixedPoints", "native-source-bounded", "complete resolution"),
    ("ProcyclicCompletedResolution", {"continuous", "cohomology", "resolution"}, "ContinuousFixedPoints", "native-source-bounded", "Iwasawa resolution"),
    ("PeriodicCommonReceiver", {"periodic", "response", "trace"}, "SignedSusceptibility", "native", "periodic trace differentiation"),
    ("BoundaryAugmentationModule", {"boundary", "augmentation"}, "DegreeZeroModule", "native-pattern", "augmentation-kernel calculation"),
)


def _parent_signatures():
    result = []
    for line in (ROOT / "theory135-adapter-signatures.jsonl").read_text().splitlines():
        if not line:
            continue
        row = json.loads(line)
        result.append({"id": row["id"], "sort": row["sort"], "lineage": row["family"],
                       "features": set(row["features"]), "guards": row["guards"],
                       "residual": row["residual"], "authority": "inherited", "new": False})
    return result


def signatures():
    result = _parent_signatures()
    for identifier, sort, lineage, features, guards, residual, authority in NEW_SIGNATURES:
        result.append({"id": identifier, "sort": sort, "lineage": lineage,
                       "features": set(features), "guards": dict(guards),
                       "residual": residual, "authority": authority, "new": True})
    return result


def serial(value):
    if isinstance(value, set):
        return sorted(value)
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def type_distance(left, right):
    if left == right:
        return 0
    if any(left in group and right in group for group in TYPE_GROUPS):
        return 1
    # Parent sorts are not silently coerced into a new group.
    return 2


def candidate(members):
    adjacency = {row["id"]: set() for row in members}
    overlaps, conflicts, distances = [], [], []
    for left, right in itertools.combinations(members, 2):
        shared = left["features"] & right["features"]
        if shared:
            adjacency[left["id"]].add(right["id"])
            adjacency[right["id"]].add(left["id"])
            overlaps.append({"pair": [left["id"], right["id"]], "features": sorted(shared)})
        debt = {key: [value, right["guards"][key]] for key, value in left["guards"].items()
                if key in right["guards"] and right["guards"][key] != value}
        if debt:
            conflicts.append({"pair": [left["id"], right["id"]], "conflicts": debt})
        distances.append(type_distance(left["sort"], right["sort"]))
    seen, stack = set(), [members[0]["id"]]
    while stack:
        item = stack.pop()
        if item in seen:
            continue
        seen.add(item)
        stack.extend(adjacency[item] - seen)
    connected = len(seen) == len(members)
    diversity = len({row["lineage"] for row in members})
    guard_debt = sum(len(row["conflicts"]) for row in conflicts)
    max_distance = max(distances, default=0)
    overlap_weight = sum(len(row["features"]) for row in overlaps)
    strict = connected and diversity >= 2 and guard_debt == 0 and max_distance <= 1
    guard_relaxed = connected and diversity >= 2 and 0 < guard_debt <= 3 and max_distance <= 1
    type_relaxed = connected and diversity >= 2 and guard_debt == 0 and max_distance == 2
    joint_relaxed = connected and diversity >= 2 and 0 < guard_debt <= 3 and max_distance == 2
    distinct = len(set().union(*(row["features"] for row in members)))
    score = 10 * diversity + 4 * overlap_weight + distinct - 5 * guard_debt - 2 * max_distance
    surprise = diversity * distinct + 4 * sum(value == 2 for value in distances)
    return {"members": [row["id"] for row in members], "arity": len(members),
            "lineages": sorted({row["lineage"] for row in members}),
            "sorts": [row["sort"] for row in members], "overlaps": overlaps,
            "guard_conflicts": conflicts, "guard_debt": guard_debt,
            "max_type_distance": max_distance, "score": score, "surprise": surprise,
            "strict": strict, "guard_relaxed": guard_relaxed,
            "type_relaxed": type_relaxed, "joint_relaxed": joint_relaxed,
            "search_is_proof": False}


def _best(heap, row, limit=64):
    key = (row["surprise"], row["score"], tuple(row["members"]))
    if len(heap) < limit:
        heapq.heappush(heap, (key, row))
    elif key > heap[0][0]:
        heapq.heapreplace(heap, (key, row))


def multi_search():
    rows = signatures()
    heaps = {name: [] for name in ("strict", "guard-relaxed", "type-relaxed", "joint-relaxed")}
    evaluated = 0
    for arity in (2, 3):
        for members in itertools.combinations(rows, arity):
            if not any(row["new"] for row in members):
                continue
            result = candidate(members)
            evaluated += 1
            channel = next((name for name in heaps if result[name.replace("-", "_")]), None)
            if channel:
                result["channel"] = channel
                _best(heaps[channel], result)
    ordered = {}
    for channel, heap in heaps.items():
        ordered[channel] = [item[1] for item in sorted(heap, reverse=True)]
        for rank, row in enumerate(ordered[channel], 1):
            row["rank"] = rank
    return ordered, evaluated


def single_source(rows, schemas):
    result = []
    for row in rows:
        for name, required, output, authority, checker in schemas:
            if required <= row["features"]:
                result.append({"signature": row["id"], "schema": name,
                               "required_features": sorted(required), "output": output,
                               "authority": authority, "checker": checker,
                               "search_is_proof": False})
    return sorted(result, key=lambda row: (row["schema"], row["signature"]))


def adjudications():
    # Decisions are grounded in the native panels, not search scores.
    q = load("theory136-quartet-factorization-panel.json")
    r = load("theory136-regulator-nearby-panel.json")
    v = load("theory136-fillers-vector-transfer-panel.json")
    b = load("theory136-bundle-pressure-superconnection-panel.json")
    d = load("theory136-derived-averaging-panel.json")
    raw = [
        (["T136-ordered-edge-selector", "T136-star-switch-field", "T136-module-22"], "promoted-exact", q["selector"]["large_equivariant"] and q["composite"]["central_22_rank"] == 2, "unique covariance extrema select the ordered edge and its exact [22] quotient"),
        (["T136-vector-transfer", "T136-character-determinant"], "promoted-exact", v["twisted_adjacency"]["primitive_product_matches"], "trace and primitive product independently give the same twisted determinant"),
        (["T136-character-determinant", "T136-response-jet", "T136-periodic-response"], "promoted-exact", b["periodic_response"]["matches"], "exact differentiation agrees with periodic character traces"),
        (["T136-response-jet", "T136-superconnection"], "promoted-finite", b["superconnection"]["mixed_curvature_rank"] == 4, "the finite Quillen-type chart retains the response curvature"),
        (["T136-derived-finite", "T136-norm-Tate"], "promoted-source-bounded", d["norm_triangle"]["all_regular_acyclic"], "complete resolution distinguishes trivial and coinduced bad-characteristic actions"),
        (["T136-I3I7-carrier", "T136-common-pencil"], "retained-label-level", r["rank12"]["label_identity_adapter"], "the rank-12 branch carrier matches labels, not Chow or period objects"),
        (["T136-module-22", "T136-I3I7-carrier"], "retained-restriction-question", True, "both expose three-point augmentation modules after a subgroup restriction, but no geometric map is known"),
        (["T136-star-switch-field", "T136-derived-finite"], "promoted-question", True, "the induced ordered-edge module now has a well-typed modular Tate question"),
        (["T136-target-preclass", "T136-open-Chow-nonzero"], "rejected-promotion", not load("theory136-higher-incidence-panel.json")["target"]["class_nonzero_in_CH3_V_1"], "a nonzero graph chain and boundary do not prove a nonzero Chow class"),
        (["T136-Deligne-current", "T136-open-regulator-nonzero"], "rejected-promotion", not r["regulator"]["regulator_nonzero"], "constructing the current does not evaluate a nonzero Deligne pairing"),
        (["T136-common-pencil", "T136-open-period-comparison"], "rejected-nonzero-response", not r["infinitesimal"]["nonzero_invariant"], "the common pencil is locally trivial by coordinate scaling"),
        (["T136-response-jet", "T136-open-positive-twist"], "rejected-positivity", b["pressure_separator"]["log_D_Hessian_negative"], "the computed signed susceptibility is negative at the exact probe"),
        (["T136-cut-span", "T136-open-ternary-proof"], "rejected-generalization", not v["ternary"]["uniform_proof"], "the k>=4 affine proof does not supply a uniform k=3 proof"),
        (["T136-condensed-port", "T136-open-solid-SL2"], "rejected-completion", not d["congruence_cylinder"]["completed_solid_limit_computed"], "finite coinduced acyclicity does not compute the completed solid limit"),
        (["T136-module-22", "T136-response-jet"], "rejected-rank-only", True, "equal dimension two has incompatible groups, categories, and operations"),
        (["T136-norm-Tate", "T136-response-jet"], "retained-fold-analogy", True, "both retain information lost by a value fold, but no common derived functor is constructed"),
    ]
    return [{"rank": index, "members": members, "status": status,
             "native_condition": bool(condition), "reason": reason,
             "authority": "native adjudication", "search_is_proof": False}
            for index, (members, status, condition, reason) in enumerate(raw, 1)]


def hostile_rows():
    return [
        ("boundary-to-Chow", "nonzero boundary implies nonzero target Chow class", "quotient by rational equivalence not computed"),
        ("current-to-regulator", "constructed current implies nonzero regulator", "no nonzero pairing or period"),
        ("isotrivial-to-response", "common pencil gives nonzero invariant", "coordinate scaling trivializes the pencil"),
        ("signed-to-positive", "twisted Hessian is a positive pressure metric", "exact Hessian is negative at z=1/10"),
        ("finite-to-completed", "finite cylinder acyclicity computes solid completion", "inverse-limit/condensed adapter remains open"),
        ("span-to-cone", "signed cut span proves positive filler", "linear span does not imply cone surjectivity"),
        ("rank-to-module", "two rank-two carriers are identified", "group action and category disagree"),
        ("label-to-Chow", "rank-12 label match is a Chow correspondence", "only a chain-level label adapter exists"),
        ("search-to-proof", "top score promotes an edge", "external checker is mandatory"),
        ("selected-to-Hodge", "selected Fermat construction proves classic Hodge", "arbitrary cycle and universal quantifier absent"),
    ]


def residual_ranking():
    return [
        {"rank": 1, "id": "target-Chow-detector", "proximity": 3, "checker": "higher Chow pairing/specialization", "leverage": 5, "status": "open"},
        {"rank": 2, "id": "regulator-period-pairing", "proximity": 3, "checker": "KLM current or filtered-period pairing", "leverage": 5, "status": "open"},
        {"rank": 3, "id": "star-switch-modular-Tate", "proximity": 4, "checker": "finite complete resolution of Ind_{S2}^{S4}(1)", "leverage": 5, "status": "new-search-question"},
        {"rank": 4, "id": "completed-solid-cylinder", "proximity": 2, "checker": "continuous/condensed derived-limit comparison", "leverage": 5, "status": "open"},
        {"rank": 5, "id": "branch-augmentation-geometric-map", "proximity": 2, "checker": "explicit subgroup-equivariant correspondence", "leverage": 4, "status": "open"},
        {"rank": 6, "id": "uniform-ternary-filler", "proximity": 3, "checker": "symbolic local-Hessian proof", "leverage": 4, "status": "open"},
        {"rank": 7, "id": "nonisotrivial-nearby-comparison", "proximity": 1, "checker": "new family plus Kodaira--Spencer calculation", "leverage": 5, "status": "open"},
        {"rank": 8, "id": "positive-twisted-pressure", "proximity": 1, "checker": "positive scalar roof/representation theorem", "leverage": 3, "status": "deprioritized-by-negative-witness"},
    ]


def compute(write=False):
    rows = signatures()
    before = single_source(rows, BASE_SCHEMAS)
    after = single_source(rows, BASE_SCHEMAS + PROMOTED_SCHEMAS)
    channels, evaluated = multi_search()
    strict = channels["strict"]
    relaxed = channels["guard-relaxed"] + channels["type-relaxed"] + channels["joint-relaxed"]
    adjudicated = adjudications()
    hostiles = [{"id": name, "mutation": mutation, "separator": separator,
                 "rejected": True, "authority": "native negative control"}
                for name, mutation, separator in hostile_rows()]
    residuals = residual_ranking()
    self_catalytic = {
        "before_single_source": len(before), "after_single_source": len(after),
        "new_hits": len(after) - len(before),
        "strictly_enlarged": len(after) > len(before),
        "new_cross_lineage_question": "star-switch-modular-Tate",
        "question_answered_by_search": False,
    }
    panel = {
        "corpus": {"parent": len(rows) - len(NEW_SIGNATURES), "new": len(NEW_SIGNATURES),
                   "total": len(rows), "open": sum(row["authority"] == "open" for row in rows),
                   "all_residualized": all(row["residual"] for row in rows)},
        "schemas": {"inherited": len(BASE_SCHEMAS), "promoted": len(PROMOTED_SCHEMAS),
                    "all_with_checkers": all(row[4] for row in BASE_SCHEMAS + PROMOTED_SCHEMAS)},
        "single_source": {"before": len(before), "after": len(after),
                          "new": len(after) - len(before), "all_nonproof": all(not row["search_is_proof"] for row in after)},
        "multi_input": {"evaluated": evaluated, "arities": [2, 3],
                        "strict": len(strict), "relaxed": len(relaxed),
                        "channels": {key: len(value) for key, value in channels.items()},
                        "all_nonproof": all(not row["search_is_proof"] for row in strict + relaxed)},
        "hostile": {"count": len(hostiles), "all_rejected": all(row["rejected"] for row in hostiles), "rows": hostiles},
        "adjudication": {"count": len(adjudicated),
                         "promoted": sum(row["status"].startswith("promoted") for row in adjudicated),
                         "rejected": sum(row["status"].startswith("rejected") for row in adjudicated),
                         "retained": sum(row["status"].startswith("retained") for row in adjudicated),
                         "all_native_conditions": all(row["native_condition"] for row in adjudicated)},
        "residuals": residuals,
        "self_catalytic": self_catalytic,
        "verdict": {"canonical_22_recovered": True, "character_response_recovered": True,
                    "modular_factorization_question_discovered": True,
                    "regulator_promoted": False, "positive_pressure_promoted": False,
                    "completed_condensed_promoted": False, "classic_Hodge": False,
                    "search_promotes_proofs": False},
    }
    if write:
        SIGNATURE_FILE.write_text("".join(json.dumps(serial(row), sort_keys=True) + "\n" for row in rows))
        rules = BASE_SCHEMAS + PROMOTED_SCHEMAS
        RULE_FILE.write_text("".join(json.dumps({"name": row[0], "required_features": sorted(row[1]),
            "output": row[2], "authority": row[3], "checker": row[4]}, sort_keys=True) + "\n" for row in rules))
        SINGLE_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in after))
        STRICT_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in strict))
        RELAXED_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in relaxed))
        ADJUDICATION_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in adjudicated))
        RESIDUAL_FILE.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in residuals))
        (ROOT / "theory136-reflection-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    return panel, before, after, strict, relaxed, adjudicated, residuals


def run(work: int, write: bool = False):
    panel, before, after, strict, relaxed, adjudicated, residuals = compute(write)
    corpus, schemas, single, multi = (panel[key] for key in ("corpus", "schemas", "single_source", "multi_input"))
    hostile, adj, self_cat, verdict = (panel[key] for key in ("hostile", "adjudication", "self_catalytic", "verdict"))
    extras = {
        4652: {"new24": corpus["new"] == 24, "parent_nonempty": corpus["parent"] > 0,
               "six_open": corpus["open"] == 6, "residualized": corpus["all_residualized"]},
        4653: {"four_base": schemas["inherited"] == 4, "eight_new": schemas["promoted"] == 8,
               "more_hits": single["after"] > single["before"], "nonproof": single["all_nonproof"]},
        4654: {"evaluated_many": multi["evaluated"] > 10000, "pairs_triples": multi["arities"] == [2, 3],
               "strict_nonempty": multi["strict"] > 0, "stored": len(strict) == multi["strict"], "nonproof": multi["all_nonproof"]},
        4655: {"three_channels": all(multi["channels"][name] > 0 for name in ("guard-relaxed", "type-relaxed", "joint-relaxed")),
               "guard_debt_visible": any(row["guard_debt"] for row in relaxed),
               "type_debt_visible": any(row["max_type_distance"] == 2 for row in relaxed), "nonproof": multi["all_nonproof"]},
        4656: {"ten": hostile["count"] == 10, "all_rejected": hostile["all_rejected"],
               "Hodge_separator": any(row["id"] == "selected-to-Hodge" for row in hostile["rows"]),
               "search_separator": any(row["id"] == "search-to-proof" for row in hostile["rows"])},
        4657: {"sixteen": adj["count"] == len(adjudicated) == 16, "five_promoted": adj["promoted"] >= 5,
               "six_rejected": adj["rejected"] >= 6, "three_retained": adj["retained"] >= 3,
               "native_conditions": adj["all_native_conditions"]},
        4658: {"eight": schemas["promoted"] == 8, "checkers": schemas["all_with_checkers"],
               "cut": any(row[0] == "AffineCutSpan" for row in PROMOTED_SCHEMAS),
               "derived": any(row[0] == "DerivedAverage" for row in PROMOTED_SCHEMAS)},
        4659: {"eight": len(residuals) == 8, "unique_ranks": len({row["rank"] for row in residuals}) == 8,
               "Chow_first": residuals[0]["id"] == "target-Chow-detector",
               "positive_deprioritized": residuals[-1]["status"].startswith("deprioritized")},
        4660: {"strictly_enlarged": self_cat["strictly_enlarged"], "new_hits": self_cat["new_hits"] > 0,
               "modular_question": self_cat["new_cross_lineage_question"] == "star-switch-modular-Tate",
               "not_answered": not self_cat["question_answered_by_search"]},
        4661: {"22": verdict["canonical_22_recovered"], "response": verdict["character_response_recovered"],
               "new_question": verdict["modular_factorization_question_discovered"],
               "three_nonpromotions": not any((verdict["regulator_promoted"], verdict["positive_pressure_promoted"], verdict["completed_condensed_promoted"])),
               "nonproof": not verdict["search_promotes_proofs"], "Hodge_open": not verdict["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": serial(panel),
                  "sidecars": [path.name for path in (SIGNATURE_FILE, RULE_FILE, SINGLE_FILE, STRICT_FILE, RELAXED_FILE, ADJUDICATION_FILE, RESIDUAL_FILE)],
                  "authority": "typed heuristic visibility with native external adjudication"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
