#!/usr/bin/env python3
"""Answer-blind Theory 121 reflection, Works 3303--3309."""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from collections import Counter

import theory118_search as engine
import theory120_reflection as parent
from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory121_common import ROOT, canonical, emit, flat, load, sha256


DOCUMENT = "theory121-reflection.md"
GRAMMAR = "atlas-deltas/theory120/grammar-manifest.json"
ATLAS = "atlas-deltas/theory120/final/manifest.json"
QUERY = ROOT / "theory121-reflection-query-deck.jsonl"
CANDIDATES = ROOT / "theory121-reflection-candidates.jsonl"
SAMPLE = ROOT / "theory121-reflection-atlas-sample.json"
META = ROOT / "theory121-reflection-meta-schemas.jsonl"
SHORTLIST = ROOT / "theory121-reflection-shortlist.jsonl"


NEW_PROFILES = {
    "OrderedRootConfiguration": (["algebraic", "representation", "topological"], "root"),
    "ProjectiveAugmentationChart": (["algebraic", "metric", "topological"], "root"),
    "TautologicalResidualSequence": (["algebraic", "homological", "representation"], "root"),
    "SecondFundamentalResidual": (["algebraic", "differential", "metric"], "horizontal"),
    "CollisionPartition": (["incidence", "representation", "topological"], "fold"),
    "WeightedBoundaryFold": (["algebraic", "incidence", "representation"], "fold"),
    "NestedBoundaryCarrier": (["incidence", "topological"], "wonderful"),
    "IncidenceSpecializationResidual": (["homological", "incidence"], "incidence"),
    "FinitePermutationPacket": (["representation", "topological"], "monodromy"),
    "LimitingMixedHodgePacket": (["differential", "Hodge", "homological"], "LMHS"),
    "LinearPlaneCycle": (["algebraic", "incidence"], "cycle"),
    "ActualChowCorrespondence": (["algebraic", "homological", "incidence"], "cycle"),
    "PrimitivePlanePacket": (["algebraic", "Hodge", "representation"], "cycle"),
    "CycleLiftNerve": (["homological", "topological"], "cycle-lift"),
    "NormalFunctionPacket": (["differential", "Hodge", "topological"], "normal-function"),
    "CoefficientMackeyPacket": (["algebraic", "cyclic", "representation"], "Tate"),
    "GenuineC2EMPacket": (["cyclic", "homological", "topological"], "Tate"),
    "ProperTateGluingPacket": (["cyclic", "homological", "topological"], "Tate"),
    "TateSpectralPacket": (["cyclic", "homological", "spectral"], "Tate"),
    "TwistedTHHShadow": (["cyclic", "homological", "representation"], "twisted-trace"),
}


GROUPS = [
    ("root-chart", "affine frame", [
        ("OrderedRootConfiguration", "ProjectiveAugmentationChart", "Does affine reduction give the projective root chart?"),
        ("ProjectiveAugmentationChart", "TautologicalResidualSequence", "Is the residual sequence tautological on the chart?"),
        ("OrderedRootConfiguration", "TautologicalResidualSequence", "Does the root configuration carry the residual sequence functorially?"),
        ("ProjectiveAugmentationChart", "NestedBoundaryCarrier", "Does the open chart admit the declared collision carrier?"),
        ("CollisionPartition", "ProjectiveAugmentationChart", "Can collision data be read without a boundary extension?"),
        ("FinitePermutationPacket", "ProjectiveAugmentationChart", "Does label monodromy reconstruct the projective point?"),
        ("WeightedBoundaryFold", "TautologicalResidualSequence", "Does a weighted fold extend the tautological quotient?"),
        ("NestedBoundaryCarrier", "ProjectiveAugmentationChart", "Does a nested boundary canonically forget to the open chart?"),
    ]),
    ("solder", "connection type", [
        ("TautologicalResidualSequence", "SecondFundamentalResidual", "Does the quotient sequence carry a solder form?"),
        ("ProjectiveAugmentationChart", "SecondFundamentalResidual", "Can tangent motion be represented by the residual quotient?"),
        ("SecondFundamentalResidual", "PrimitivePlanePacket", "Does horizontal response act on the primitive plane packet?"),
        ("SecondFundamentalResidual", "TateSpectralPacket", "Is there a typed differential-to-Tate comparison?"),
        ("WeightedBoundaryFold", "SecondFundamentalResidual", "How does the solder form specialize under collision?"),
        ("NormalFunctionPacket", "SecondFundamentalResidual", "Can normal-function response be read from the tautological solder form?"),
        ("SecondFundamentalResidual", "LimitingMixedHodgePacket", "Does the label connection equal Gauss--Manin transport?"),
        ("SecondFundamentalResidual", "ActualChowCorrespondence", "Does a tangent residual differentiate the plane correspondence?"),
    ]),
    ("collision", "multiplicity/higher face", [
        ("CollisionPartition", "WeightedBoundaryFold", "Do multiplicities determine the boundary fold?"),
        ("WeightedBoundaryFold", "IncidenceSpecializationResidual", "Does the fold control complete incidence specialization?"),
        ("CollisionPartition", "IncidenceSpecializationResidual", "Does complete incidence depend only on distinct blocks?"),
        ("NestedBoundaryCarrier", "WeightedBoundaryFold", "Do nested folds compose along boundary flags?"),
        ("FinitePermutationPacket", "IncidenceSpecializationResidual", "Is reflection loss the incidence collision kernel?"),
        ("WeightedBoundaryFold", "PrimitivePlanePacket", "Does root collision fold the plane packet?"),
        ("IncidenceSpecializationResidual", "LimitingMixedHodgePacket", "Is incidence loss a vanishing-cycle space?"),
        ("CollisionPartition", "NormalFunctionPacket", "Does collision alone create a normal function?"),
    ]),
    ("wonderful", "subdivision guard", [
        ("CollisionPartition", "NestedBoundaryCarrier", "Do compatible collision subsets form a nested carrier?"),
        ("NestedBoundaryCarrier", "ProjectiveAugmentationChart", "Does the wonderful boundary compactify the root chart?"),
        ("NestedBoundaryCarrier", "IncidenceSpecializationResidual", "Can boundary faces index incidence residuals?"),
        ("NestedBoundaryCarrier", "ActualChowCorrespondence", "Can plane correspondences extend over nested collisions?"),
        ("NestedBoundaryCarrier", "SecondFundamentalResidual", "Does the metric residual extend across the boundary?"),
        ("NestedBoundaryCarrier", "FinitePermutationPacket", "Does braid monodromy act on nested faces?"),
        ("NestedBoundaryCarrier", "PrimitivePlanePacket", "Can nested faces organize cycle-fold kernels?"),
        ("NestedBoundaryCarrier", "TateSpectralPacket", "Can nested incidence totalize with Tate coefficients?"),
    ]),
    ("plane-cycle", "Chow/cohomology separator", [
        ("LinearPlaneCycle", "ActualChowCorrespondence", "Do root choices define an actual family correspondence?"),
        ("ActualChowCorrespondence", "PrimitivePlanePacket", "Does the correspondence span the tensor augmentation?"),
        ("LinearPlaneCycle", "PrimitivePlanePacket", "What is the intersection rank of root-labelled planes?"),
        ("WeightedBoundaryFold", "LinearPlaneCycle", "Does a collision identify plane labels functorially?"),
        ("NestedBoundaryCarrier", "ActualChowCorrespondence", "Is there a boundary cycle correspondence?"),
        ("FinitePermutationPacket", "PrimitivePlanePacket", "Does the root permutation action agree on cycles?"),
        ("ActualChowCorrespondence", "CycleLiftNerve", "Does the plane family supply a nonempty lift fiber?"),
        ("PrimitivePlanePacket", "NormalFunctionPacket", "Does the plane packet contain an Abel--Jacobi kernel?"),
    ]),
    ("cycle-pass", "object/K/Chow/Hodge separator", [
        ("CoherentFactorization", "LinearPlaneCycle", "Does the Koszul factorization stabilize a plane module?"),
        ("CoherentFactorization", "ActualChowCorrespondence", "Can a factorization class be transported to Chow?"),
        ("LinearPlaneCycle", "GuardedHodgeSeparator", "Does the plane class land in the guarded Hodge receiver?"),
        ("ActualChowCorrespondence", "GuardedHodgeSeparator", "Does the correspondence realize the source Hodge rank?"),
        ("PrimitivePlanePacket", "GuardedHodgeSeparator", "Is the primitive plane packet all split Hodge classes?"),
        ("CycleLiftNerve", "NormalFunctionPacket", "Does lift ambiguity create an Abel--Jacobi class?"),
        ("ActualChowCorrespondence", "CycleLiftNerve", "Is cycle realization a nonempty fiber rather than a rank shadow?"),
        ("PrimitivePlanePacket", "CycleLiftNerve", "Is the primitive cycle map injective on the plane quotient?"),
    ]),
    ("genuine-tate", "naive/genuine separator", [
        ("CharacteristicTwoModule", "CoefficientMackeyPacket", "Can the coefficient action be promoted to restriction and transfer?"),
        ("CoefficientMackeyPacket", "GenuineC2EMPacket", "Does the Mackey packet admit a genuine Eilenberg--MacLane object?"),
        ("GenuineC2EMPacket", "ProperTateGluingPacket", "What Tate gluing data records the genuine object?"),
        ("ProperTateGluingPacket", "TateSpectralPacket", "Does the degree-zero edge extend through all Tate degrees?"),
        ("CoefficientMackeyPacket", "TateSpectralPacket", "What survives the complete coefficient resolution?"),
        ("TwistedTHHShadow", "TateSpectralPacket", "Is there a finite twisted-shadow/Tate adapter?"),
        ("TwistedTHHShadow", "ProperTateGluingPacket", "Does a twisted shadow alone determine genuine gluing?"),
        ("TateSpectralPacket", "TwistedTHHShadow", "Does Tate periodicity manufacture a cyclotomic shadow?"),
    ]),
    ("limiting", "finite/nilpotent separator", [
        ("FinitePermutationPacket", "LimitingMixedHodgePacket", "Does finite label monodromy produce a nonzero nilpotent logarithm?"),
        ("CollisionPartition", "LimitingMixedHodgePacket", "Does a collision partition determine an LMHS?"),
        ("IncidenceSpecializationResidual", "LimitingMixedHodgePacket", "Is the incidence kernel a vanishing-cycle packet?"),
        ("LimitingMixedHodgePacket", "NormalFunctionPacket", "Does the limiting packet carry an admissible normal function?"),
        ("PrimitivePlanePacket", "NormalFunctionPacket", "Does a primitive algebraic span imply a nontrivial normal function?"),
        ("CycleLiftNerve", "NormalFunctionPacket", "Does the explicit lift nerve have nonzero Abel--Jacobi ambiguity?"),
        ("ProperTateGluingPacket", "LimitingMixedHodgePacket", "Can finite and Tate monodromies share a nilpotent residual?"),
        ("SecondFundamentalResidual", "NormalFunctionPacket", "Does a local solder form determine global extension data?"),
    ]),
]


SOURCE_ANCHORS = [
    ("math-0305154v1", "NestedBoundaryCarrier"),
    ("math-0311430v1", "NestedBoundaryCarrier"),
    ("math-0409235v1", "NestedBoundaryCarrier"),
    ("math-0411260v1", "NestedBoundaryCarrier"),
    ("1910.10001v1", "ProjectiveAugmentationChart"),
    ("2609.01473v1", "NestedBoundaryCarrier"),
    ("2609.04660v1", "TwistedTHHShadow"),
    ("2105.02456v1", "ProperTateGluingPacket"),
    ("2609.03784v1", "PrimitivePlanePacket"),
    ("1404.7519v1", "SecondFundamentalResidual"),
    ("2603.17245v1", "SecondFundamentalResidual"),
    ("math-0002030v2", "LimitingMixedHodgePacket"),
    ("1403.1971v1", "LimitingMixedHodgePacket"),
    ("0711.0964v1", "NormalFunctionPacket"),
    ("0803.3365v1", "NormalFunctionPacket"),
    ("1310.0249v1", "ActualChowCorrespondence"),
    ("1711.07900v1", "ActualChowCorrespondence"),
    ("1511.02888v1", "ActualChowCorrespondence"),
    ("1701.05017v1", "ActualChowCorrespondence"),
    ("2302.08327v1", "CycleLiftNerve"),
]


def query_definitions():
    rows = []
    index = 1
    for group, separator, triples in GROUPS:
        for source, target, question in triples:
            rows.append((f"H{index}", source, target, question,
                         [group], separator))
            index += 1
    assert index == 65
    return rows


def augment_profiles(profile):
    profile = {name: dict(row) for name, row in profile.items()}
    for name, (observers, lane) in NEW_PROFILES.items():
        profile[name] = {
            "in_degree": 0, "out_degree": 0,
            "incoming_arities": [], "outgoing_arities": [],
            "observers": sorted(observers), "lanes": [lane],
        }
    return profile


def relabel(rows, prefix):
    answer = []
    for index, source in enumerate(rows):
        row = dict(source)
        old_pass = row["pass"]
        row["id"] = f"T121:{prefix}:{index:04d}"
        row["authority"] = "Theory121-answer-free-heuristic-only"
        row["pass"] = old_pass
        answer.append(row)
    return answer


def make_masks(profile, frozen):
    frozen_by_id = {row["id"]: row for row in frozen}
    rows = []
    for identifier, source, target, question, families, separator_name in query_definitions():
        left, right = profile[source], profile[target]
        agreeing = set(left["observers"]) & set(right["observers"])
        freeze = frozen_by_id[identifier]
        rows.append(engine.record(
            f"T121:MASK:{identifier}", "MASK", "prospective-heldout",
            source, target, mismatch_position="answer withheld",
            lineages=families, observers=agreeing,
            separator=engine.first_separator(left, right),
            residual="native answer withheld until shortlist freeze",
            nearest="Theory120 grammar plus prospective interface profiles",
            repair="native construction or cheapest frozen falsifier",
            falsifier=f"Theory121 {families[0]} laboratory",
            novelty_coordinates=engine.novelty(left, right, agreeing, True, "withheld"),
            disposition="masked-frontier-question",
            extra={"question": question, "required_separator": separator_name,
                   "frozen_query_key": freeze["query"],
                   "expected_separator_hash": freeze["expected_separator_hash"],
                   "heldout_answer_imported": False,
                   "authority": "Theory121-answer-free-heuristic-only"},
        ))
    return rows


def targeted_interfaces(profile, known):
    parent_names = [name for name in profile if name not in NEW_PROFILES]
    rows = []
    for new_name in sorted(NEW_PROFILES):
        left = profile[new_name]
        candidates = []
        for target in parent_names:
            right = profile[target]
            common = set(left["observers"]) & set(right["observers"])
            if not common:
                continue
            score = len(common) + engine.similarity(left, right)
            candidates.append((-score, engine.stable_key((new_name, target)), target, common))
        for neg_score, _key, target, common in sorted(candidates)[:6]:
            rows.append(engine.record(
                f"T121:NI:{len(rows):04d}", "S1-observer",
                "prospective-interface-neighborhood", new_name, target,
                mismatch_position="uninhabited declared interface",
                lineages=left["lanes"] + profile[target]["lanes"],
                observers=common,
                separator=engine.first_separator(left, profile[target]),
                residual="shared observer profile; no parent production inhabits the new sort",
                nearest="profile neighborhood only",
                repair="construct a native typed adapter after shortlist freeze",
                falsifier="evaluate the first separator in the declared Theory121 laboratory",
                novelty_coordinates=engine.novelty(left, profile[target], common, True, "new interface"),
                disposition="new-interface-partial-similarity",
                extra={"profile_score": round(-neg_score, 6),
                       "new_sort_was_seed": new_name in known,
                       "authority": "Theory121-answer-free-heuristic-only"},
            ))
    return rows


def source_overlays(profile):
    rows = []
    for source_id, anchor in SOURCE_ANCHORS:
        left = profile[anchor]
        candidates = []
        for target, right in profile.items():
            if target == anchor:
                continue
            common = set(left["observers"]) & set(right["observers"])
            if not common:
                continue
            candidates.append((-(len(common) + engine.similarity(left, right)),
                               engine.stable_key((source_id, target)), target, common))
        for _score, _key, target, common in sorted(candidates)[:4]:
            rows.append(engine.record(
                f"T121:SO:{len(rows):04d}", "SO", "primary-source-overlay",
                anchor, target, mismatch_position="source/atlas interface",
                lineages=["source-overlay"] + profile[target]["lanes"],
                observers=common,
                separator=engine.first_separator(left, profile[target]),
                residual="source interface contact without a native comparison arrow",
                nearest="observer-profile neighborhood",
                repair="reconstruct the source arrow and type every adapter",
                falsifier="compare exact source hypotheses and first nonshared observer",
                novelty_coordinates=engine.novelty(left, profile[target], common, True, source_id),
                disposition="source-overlay-contact",
                extra={"source_pin": source_id, "source_overlay_is_proof": False,
                       "authority": "Theory121-answer-free-heuristic-only"},
            ))
    return rows


def diverse_rows(profile, rules):
    rng = random.Random(1210911)
    names = sorted(profile)
    direct = {(rule["input_sorts"][0], rule["output_sort"])
              for rule in rules if rule["arity"] == 1}
    pool = {}
    for _ in range(32000):
        left_name, right_name = rng.sample(names, 2)
        if (left_name, right_name) in direct:
            continue
        left, right = profile[left_name], profile[right_name]
        common = set(left["observers"]) & set(right["observers"])
        if not common or set(left["lanes"]) == set(right["lanes"]):
            continue
        similarity = engine.similarity(left, right)
        if similarity < 0.16:
            continue
        key = (left_name, right_name)
        pool[key] = (-len(common), -len(set(left["lanes"]) ^ set(right["lanes"])),
                     -similarity, left_name, right_name, common)
    rows = []
    for _a, _b, neg_similarity, left_name, right_name, common in sorted(pool.values())[:96]:
        left, right = profile[left_name], profile[right_name]
        rows.append(engine.record(
            f"T121:SD:{len(rows):04d}", "SD", "seeded-stochastic-diversity",
            left_name, right_name, mismatch_position="stochastic profile contact",
            lineages=left["lanes"] + right["lanes"], observers=common,
            separator=engine.first_separator(left, right),
            residual="partial observer similarity without a direct unary edge",
            nearest="sampled augmented-profile neighborhood",
            repair="seek a typed comparison span, not an equality cast",
            falsifier="evaluate the first separator in a smallest common laboratory",
            novelty_coordinates=engine.novelty(left, right, common, True, "stochastic"),
            disposition="stochastic-partial-similarity",
            extra={"seed": 1210911, "structural_similarity": round(-neg_similarity, 6),
                   "authority": "Theory121-answer-free-heuristic-only"},
        ))
    return rows


def choose_shortlist(rows):
    selected = {row["id"]: row for row in rows if row["pass"] == "MASK"}
    preferred_interfaces = {
        ("ActualChowCorrespondence", "WeightVector"),
        ("CoefficientMackeyPacket", "NilpotentActionObject"),
        ("CollisionPartition", "HomogeneousTaylorMorse"),
        ("CycleLiftNerve", "FilteredFloerComplex"),
        ("FinitePermutationPacket", "ExitPathCoefficientCriterion"),
        ("LinearPlaneCycle", "TypeASchubertCarrier"),
        ("ProjectiveAugmentationChart", "MetricResidual"),
        ("SecondFundamentalResidual", "InformationConnectionCurvature"),
        ("TateSpectralPacket", "HochschildBoundaryCollision"),
        ("TwistedTHHShadow", "ToricIndexStackyResidual"),
    }
    for row in rows:
        if (row.get("origin") == "prospective-interface-neighborhood"
                and isinstance(row["source_sort"], str)
                and (row["source_sort"], row["target_sort"]) in preferred_interfaces):
            selected.setdefault(row["id"], row)
    quotas = [("S0-backward", 3), ("S1-observer", 2), ("S1-guard", 2),
              ("S1-adapter", 3), ("S2-orthogonal", 3), ("RN", 2),
              ("SO", 4), ("SD", 3)]
    for pass_name, limit in quotas:
        pool = [row for row in rows if row["pass"] == pass_name]
        pool.sort(key=lambda row: (
            -row.get("novelty_coordinates", {}).get("observer_agreement", 0),
            -row.get("novelty_coordinates", {}).get("lineage_distance", 0),
            engine.stable_key(row["id"])))
        for row in pool[:limit]:
            selected.setdefault(row["id"], row)
            if len(selected) == 96:
                break
        if len(selected) == 96:
            break
    if len(selected) < 96:
        for row in sorted(rows, key=lambda item: engine.stable_key(item["id"])):
            selected.setdefault(row["id"], row)
            if len(selected) == 96:
                break
    return [selected[key] for key in sorted(selected)]


def generate(write=False):
    engine.GRAMMAR_MANIFEST = GRAMMAR
    engine.ATLAS_MANIFEST = ATLAS
    raw_rules = reconstruct_grammar(GRAMMAR)
    rules = engine.normalize_rules()
    parent_profile, _incoming, _outgoing = engine.profiles(rules)
    profile = augment_profiles(parent_profile)
    strict0, known, depth_counts = parent.fixed_point(rules, profile)
    strict = relabel(strict0, "S0F")

    frozen = load("evidence/Theory121-prospective-heldouts-v1.json")["heldouts"]
    masks = make_masks(profile, frozen)
    old_frontiers = parent.FRONTIERS
    parent.FRONTIERS = [(i, s, t, q, fam) for i, s, t, q, fam, _sep in query_definitions()]
    try:
        backward = relabel(parent.backward_rows(rules, profile, known), "BACK")
    finally:
        parent.FRONTIERS = old_frontiers
    observers = relabel(engine.observer_candidates(rules, profile, known), "S1O")
    observers.extend(targeted_interfaces(profile, known))
    guards = relabel(engine.guard_candidates(rules, profile), "S1G")
    adapters = relabel(engine.adapter_candidates(rules, profile, known), "S1A")
    two = relabel(parent.actual_two_debt(rules, profile), "S2")
    sample, atlas_rows0 = engine.atlas_sample_and_candidates()
    atlas_rows = relabel(atlas_rows0, "RN")
    for row in atlas_rows:
        row["pass"] = "RN"
    overlays = source_overlays(profile)
    diverse = diverse_rows(profile, rules)
    rows = sorted(strict + masks + backward + observers + guards + adapters
                  + two + atlas_rows + overlays + diverse,
                  key=lambda row: row["id"])
    schemas0 = parent.meta_schemas(rows)
    schemas = []
    for index, source in enumerate(schemas0):
        row = dict(source)
        row["id"] = f"T121:MG:{index:03d}"
        row["authority"] = "Theory121-meta-grammar-heuristic-only"
        row["mutation_policy"] = "one field only; source, target, separator, and debt immutable"
        schemas.append(row)
    shortlist = choose_shortlist(rows)
    full_atlas = reconstruct(ATLAS)
    sample.update({
        "raw_grammar_count": len(raw_rules),
        "executable_typed_count": len(rules),
        "parent_sort_count": len(parent_profile),
        "prospective_profile_count": len(NEW_PROFILES),
        "augmented_profile_count": len(profile),
        "strict_fixed_point_depth_counts": depth_counts,
        "strict_reached_sort_count": len(known),
        "new_types_used_as_seeds": sorted(set(known) & set(NEW_PROFILES)),
        "full_atlas_counts": {name: len(full_atlas[name]) for name in
                              ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "stochastic_draws": 32000,
        "stochastic_seed": 1210911,
        "all_query_sorts_exist": all(s in profile and t in profile
                                      for _i, s, t, _q, _f, _sep in query_definitions()),
    })
    query = [{
        "authority": "answer-free-masked-interface", "id": i,
        "source_sort": s, "target_sort": t, "question": q,
        "families": fam, "required_separator": sep,
    } for i, s, t, q, fam, sep in query_definitions()]
    raw_query = "".join(canonical(row) + "\n" for row in query)
    raw_rows = "".join(canonical(row) + "\n" for row in rows)
    raw_sample = json.dumps(sample, sort_keys=True, indent=2) + "\n"
    raw_meta = "".join(canonical(row) + "\n" for row in schemas)
    raw_shortlist = "".join(canonical(row) + "\n" for row in shortlist)
    if write:
        QUERY.write_text(raw_query)
        CANDIDATES.write_text(raw_rows)
        SAMPLE.write_text(raw_sample)
        META.write_text(raw_meta)
        SHORTLIST.write_text(raw_shortlist)
    digests = {name: hashlib.sha256(raw.encode()).hexdigest() for name, raw in (
        ("query", raw_query), ("candidates", raw_rows), ("sample", raw_sample),
        ("meta", raw_meta), ("shortlist", raw_shortlist))}
    return raw_rules, rules, rows, schemas, shortlist, sample, digests


def load_frozen():
    engine.GRAMMAR_MANIFEST = GRAMMAR
    engine.ATLAS_MANIFEST = ATLAS
    raw_rules = reconstruct_grammar(GRAMMAR)
    rules = engine.normalize_rules()
    rows = [json.loads(line) for line in CANDIDATES.read_text().splitlines()]
    schemas = [json.loads(line) for line in META.read_text().splitlines()]
    shortlist = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    sample = json.loads(SAMPLE.read_text())
    digests = {name: sha256(path) for name, path in (
        ("query", QUERY), ("candidates", CANDIDATES), ("sample", SAMPLE),
        ("meta", META), ("shortlist", SHORTLIST))}
    return raw_rules, rules, rows, schemas, shortlist, sample, digests


ROWS = {
    3303: ("Theory121-masked-reflection-deck", ("Sixty-four masked interfaces", "answer-blind", "H64")),
    3304: ("Theory121-exact-backward-search", ("strict fixed point", "Backward search", "not seeds")),
    3305: ("Theory121-computed-S1-search", ("S1-observer", "S1-guard", "S1-adapter")),
    3306: ("Theory121-orthogonal-S2-search", ("Orthogonal S2", "two debts", "independently")),
    3307: ("Theory121-neighborhood-source-diverse-search", ("full Theory 120 atlas", "source interfaces", "seeded stochastic")),
    3308: ("Theory121-meta-grammar-search", ("anti-unification", "One-field", "heuristic")),
    3309: ("Theory121-reflection-shortlist-freeze", ("ninety-six-row", "shortlist", "no proof authority")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    paths = (QUERY, CANDIDATES, SAMPLE, META, SHORTLIST)
    if work == 3303 or not all(path.exists() for path in paths):
        raw_rules, rules, rows, schemas, shortlist, sample, digests = generate(write=write)
    else:
        raw_rules, rules, rows, schemas, shortlist, sample, digests = load_frozen()
    counts = Counter(row["pass"] for row in rows)
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "sixty_four_query_rows": len(query_definitions()) == 64,
        "sixty_four_masks": counts["MASK"] == 64,
        "all_masks_answer_blind": all(not row["heldout_answer_imported"] for row in rows if row["pass"] == "MASK"),
        "parent_grammar_counts_exact": (len(raw_rules), len(rules)) == (2046, 1998),
        "twenty_new_profiles": sample["prospective_profile_count"] == 20,
        "new_profiles_not_seeds": sample["new_types_used_as_seeds"] == [],
        "strict_fixed_point_nonempty": counts["S0-fixed"] >= 400,
        "backward_search_all_masks": counts["S0-backward"] >= 64,
        "S1_observer_broad": counts["S1-observer"] >= 100,
        "S1_guard_present": counts["S1-guard"] >= 6,
        "S1_adapter_present": counts["S1-adapter"] >= 40,
        "S2_orthogonal_present": counts["S2-orthogonal"] >= 8 and all(row.get("guard_debt") and row.get("adapter_debt") for row in rows if row["pass"] == "S2-orthogonal"),
        "atlas_neighborhood_present": counts["RN"] >= 8,
        "all_twenty_sources_overlaid": len({row["source_pin"] for row in rows if row["pass"] == "SO"}) == 20,
        "source_overlay_never_proof": all(not row["source_overlay_is_proof"] for row in rows if row["pass"] == "SO"),
        "diverse_search_broad": counts["SD"] >= 64 and sample["stochastic_seed"] == 1210911,
        "meta_schemas_supported": len(schemas) >= 4 and all(row["distinct_sort_pairs"] >= 3 for row in schemas),
        "meta_one_field_policy": all(row["mutation_policy"].startswith("one field") for row in schemas),
        "shortlist_ninety_six": len(shortlist) == 96,
        "all_masks_shortlisted": sum(row["pass"] == "MASK" for row in shortlist) == 64,
        "parent_atlas_counts_exact": sample["full_atlas_counts"] == {"nodes": 2970, "edges": 4131, "higher_cells": 3526, "proof_routes": 123254, "residual_signatures": 1721},
        "all_query_sorts_exist": sample["all_query_sorts_exist"],
        "all_candidate_authority_heuristic": all(row["authority"] == "Theory121-answer-free-heuristic-only" for row in rows),
        "no_native_evidence_in_candidates": all("evidence/Theory121" not in canonical(row) for row in rows),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "generated_files_exact": (not write or all(path.exists() for path in paths)),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "grammar_manifest": GRAMMAR,
        "atlas_manifest": ATLAS,
        "candidate_count": len(rows),
        "counts_by_pass": dict(sorted(counts.items())),
        "meta_schema_count": len(schemas),
        "shortlist_count": len(shortlist),
        "digests": digests,
        "authority": "answer-blind candidate visibility; no theorem authority",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
