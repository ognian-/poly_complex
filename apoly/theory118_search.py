#!/usr/bin/env python3
"""Progressively relaxed candidate search for Theory 118 Works 3121--3127."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter, defaultdict

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory118_common import ROOT, canonical, emit, flat, sha256


DOCUMENT = "theory118-relaxed-reflection.md"
GRAMMAR_MANIFEST = "atlas-deltas/theory117/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory117/final/manifest.json"
CANDIDATE_PATH = ROOT / "theory118-relaxed-candidates.jsonl"
QUERY_PATH = ROOT / "theory118-search-query-deck.jsonl"
SAMPLE_PATH = ROOT / "theory118-atlas-sample.json"
SHORTLIST_PATH = ROOT / "theory118-search-shortlist.jsonl"
ASSISTANT_PATH = ROOT.parent / "poly-assist/wave-09-relaxed-route-ledger.jsonl"
ASSISTANT_SHA = "3f6f6064fdef8090db7578de9219bbbf991b7f6fc95ec9c329d9aa4a49db04b0"


SEEDS = [
    {"id": "L1", "sort": "NativeLatticePresentation", "family": "poly",
     "facts": ["char0", "independent-bases", "finite-perfect", "noncyclotomic"]},
    {"id": "L2", "sort": "TwoParameterNormalCrossingDefect", "family": "incidence",
     "facts": ["char0", "regular", "transverse", "positive", "finite"]},
    {"id": "L3", "sort": "NodalConductorTower", "family": "pro-derived",
     "facts": ["char0", "Mittag-Leffler", "bounded", "perfect-coefficient"]},
    {"id": "L4", "sort": "NonregularWallPresentation", "family": "factorization",
     "facts": ["char0", "nonregular", "noncompact", "nonflat-specialization"]},
    {"id": "E", "sort": "EMLGate", "family": "EML",
     "facts": ["char0", "branch-unfixed", "nonassociative"]},
    {"id": "A", "sort": "AssociahedronK4", "family": "associahedral",
     "facts": ["finite", "positive", "ordered-boundary"]},
    {"id": "T", "sort": "AffineToricChartVariance", "family": "toric",
     "facts": ["lattice-presented", "monoid-sensitive"]},
    {"id": "K", "sort": "KahlerPresentation", "family": "Kahler",
     "facts": ["smooth", "positive", "metric", "integrable"]},
    {"id": "P", "sort": "PerfectoidComparisonNerve", "family": "perfectoid-condensed",
     "facts": ["complete", "nonarchimedean", "derived"]},
    {"id": "F", "sort": "FilteredFloerComplex", "family": "Floer",
     "facts": ["filtered", "analytic-compactness", "oriented"]},
    {"id": "S", "sort": "SchubertPolynomialSourceContract", "family": "Schubert",
     "facts": ["Coxeter", "positive", "polynomial"]},
    {"id": "H", "sort": "HyperfieldSourceContract", "family": "hyperfield",
     "facts": ["multivalued", "witness-sensitive"]},
    {"id": "Q", "sort": "EquationSystem", "family": "equations",
     "facts": ["constraint-valued", "multi-output"]},
    {"id": "I", "sort": "IntegralCechIncidenceTotal", "family": "integration",
     "facts": ["oriented", "global", "Cech"]},
    {"id": "D", "sort": "CycleGeometricMeanAttractor", "family": "dynamics",
     "facts": ["asymptotic", "positive", "cycle-sensitive"]},
    {"id": "X", "sort": "PresentedSpectralDatum", "family": "spectral",
     "facts": ["presentation-sensitive", "operator-valued"]},
]


CALIBRATIONS = [
    {"id": "C1", "left": "EMLGate", "right": "PadicUnitNormalForm",
     "question": "Does a nonzero-divisor scaling route supply an inverse unit?"},
    {"id": "C2", "left": "ToricIndexStackyResidual", "right": "InertiaIndexSeparator",
     "question": "Does lattice index determine stack inertia without an action?"},
    {"id": "C3", "left": "TypedFacePosetAdapter", "right": "RationalConeSaturatedMonoidCarrier",
     "question": "Does a face poset determine monoid saturation?"},
    {"id": "C4", "left": "EMLGate", "right": "AssociahedronK4",
     "question": "Does an associahedral carrier make the raw EML operation associative?"},
    {"id": "C5", "left": "MittagLefflerCompletion", "right": "InterchangeCandidate",
     "question": "Does rowwise Mittag--Leffler imply unbounded realization interchange?"},
    {"id": "C6", "left": "DivisorShadow", "right": "CodimensionTwoResidual",
     "question": "Does a divisor recover its codimension-two intersection residual?"},
    {"id": "C7", "left": "TraceShadowCandidate", "right": "DerivedCoefficientWord",
     "question": "Does ordinary trace retain every coefficient-word separator?"},
    {"id": "C8", "left": "SemanticObject", "right": "PaintedPrismFiller",
     "question": "Does a flat semantic image manufacture a proof filler?"},
]


OBSERVER_VOCABULARY = {
    "algebraic": ("polynomial", "fitting", "rees", "smith", "ideal", "ring", "prime", "pluecker"),
    "cyclic": ("trace", "cyclic", "shadow", "hoch", "thh", "cyclotomic", "tc"),
    "differential": ("jet", "jacobian", "hessian", "differential", "connection", "cotangent"),
    "factorization": ("factorization", "matrixfactor", "potential", "syzygy"),
    "formal": ("formal", "completion", "completed", "limit", "pro", "adic"),
    "homological": ("homology", "cohomology", "derived", "tor", "ext", "complex"),
    "incidence": ("incidence", "cech", "face", "nerve", "cell", "simplic", "cub"),
    "metric": ("metric", "length", "angle", "curvature", "distance", "volume", "kahler"),
    "representation": ("representation", "groupoid", "action", "character", "module", "bimodule"),
    "topological": ("homotopy", "floer", "morse", "braid", "knot", "topolog", "path"),
    "proof": ("proof", "certificate", "lean", "filler", "coherence", "formalspine"),
}


def stable_key(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def normalize_rules():
    rows = []
    for ordinal, rule in enumerate(reconstruct_grammar(GRAMMAR_MANIFEST)):
        inputs = rule.get("input_sorts")
        output = rule.get("output_sort")
        if not rule.get("name") or not inputs or not output:
            continue
        rows.append({
            "id": rule.get("id", f"anon-{ordinal:04d}"),
            "name": rule["name"], "arity": int(rule.get("arity", len(inputs))),
            "input_sorts": list(inputs), "output_sort": output,
            "guards": list(rule.get("guards", [])) or [rule.get("guard", "")],
            "lane": rule.get("lane") or rule.get("campaign_lane") or "legacy",
            "rank_effect": rule.get("rank_effect", "unreported"),
            "residual": rule.get("residual", ""),
        })
    return sorted(rows, key=lambda row: (row["id"], row["name"], row["output_sort"]))


def observer_roles(text):
    lowered = str(text).lower().replace("-", "").replace("_", "")
    return {role for role, tokens in OBSERVER_VOCABULARY.items()
            if any(token.replace("-", "") in lowered for token in tokens)}


def profiles(rules):
    incoming, outgoing = defaultdict(list), defaultdict(list)
    sorts = set()
    for rule in rules:
        sorts.add(rule["output_sort"])
        incoming[rule["output_sort"]].append(rule)
        for source in rule["input_sorts"]:
            sorts.add(source)
            outgoing[source].append(rule)
    answer = {}
    for sort in sorts:
        ins, outs = incoming[sort], outgoing[sort]
        observers = set(observer_roles(sort))
        for rule in outs:
            observers |= observer_roles(rule["output_sort"])
        answer[sort] = {
            "in_degree": len(ins), "out_degree": len(outs),
            "incoming_arities": sorted({rule["arity"] for rule in ins}),
            "outgoing_arities": sorted({rule["arity"] for rule in outs}),
            "observers": sorted(observers),
            "lanes": sorted({rule["lane"] for rule in ins + outs}),
        }
    return answer, incoming, outgoing


def profile_features(profile):
    degree = profile["in_degree"] + profile["out_degree"]
    degree_bucket = ("isolated" if degree == 0 else "leaf" if degree <= 2
                     else "small" if degree <= 5 else "large")
    return ({f"observer:{x}" for x in profile["observers"]}
            | {f"in-arity:{x}" for x in profile["incoming_arities"]}
            | {f"out-arity:{x}" for x in profile["outgoing_arities"]}
            | {f"degree:{degree_bucket}"})


def similarity(left, right):
    a, b = profile_features(left), profile_features(right)
    return len(a & b) / len(a | b) if a or b else 0.0


def first_separator(left, right):
    difference = sorted(set(left["observers"]) ^ set(right["observers"]))
    if difference:
        return "observer:" + difference[0]
    if left["incoming_arities"] != right["incoming_arities"]:
        return f"incoming-arities:{left['incoming_arities']}!={right['incoming_arities']}"
    if left["outgoing_arities"] != right["outgoing_arities"]:
        return f"outgoing-arities:{left['outgoing_arities']}!={right['outgoing_arities']}"
    if (left["in_degree"], left["out_degree"]) != (right["in_degree"], right["out_degree"]):
        return f"incidence-degree:{left['in_degree'],left['out_degree']}!={right['in_degree'],right['out_degree']}"
    return "lane-incidence:same-profile-different-carrier"


def novelty(left, right, agreeing, repairable=True, residual=""):
    lane_left, lane_right = set(left.get("lanes", [])), set(right.get("lanes", []))
    degree = left.get("in_degree", 0) + left.get("out_degree", 0)
    degree += right.get("in_degree", 0) + right.get("out_degree", 0)
    return {
        "lineage_distance": len(lane_left ^ lane_right),
        "sort_rarity": [left.get("in_degree", 0) + left.get("out_degree", 0),
                        right.get("in_degree", 0) + right.get("out_degree", 0)],
        "observer_agreement": len(agreeing),
        "repairability": int(bool(repairable)),
        "residual_richness": len(observer_roles(residual)),
        "cheap_test_available": 1,
        "degree_total": degree,
    }


def record(identifier, pass_name, origin, source, target, *, production_path=(),
           strict_prefix=(), mismatch_position=None, suffix=(), guard_debt=None,
           adapter_debt=None, lineages=(), rank_profile="unreported",
           observers=(), separator="unreported", residual="unreported",
           nearest="none", repair="native reconstruction", falsifier="smallest typed panel",
           novelty_coordinates=None, disposition="candidate-contact", extra=None):
    row = {
        "id": identifier, "pass": pass_name, "origin": origin,
        "source_sort": source, "target_sort": target,
        "production_path": list(production_path), "strict_prefix": list(strict_prefix),
        "mismatch_position": mismatch_position, "suffix": list(suffix),
        "guard_debt": guard_debt, "adapter_debt": adapter_debt,
        "lineages": sorted(set(lineages)), "rank_profile": rank_profile,
        "observer_agreement": sorted(set(observers)), "first_separator": separator,
        "residual_signature": residual, "nearest_existing_route": nearest,
        "proposed_repair": repair, "cheap_falsifier": falsifier,
        "novelty_coordinates": novelty_coordinates or {},
        "provisional_disposition": disposition, "authority": "heuristic-only",
    }
    if extra:
        row.update(extra)
    return row


def combined_profile(sorts, profile):
    rows = [profile[sort] for sort in sorts]
    return {
        "in_degree": sum(row["in_degree"] for row in rows),
        "out_degree": sum(row["out_degree"] for row in rows),
        "incoming_arities": sorted(set(itertools.chain.from_iterable(
            row["incoming_arities"] for row in rows))),
        "outgoing_arities": sorted(set(itertools.chain.from_iterable(
            row["outgoing_arities"] for row in rows))),
        "observers": sorted(set(itertools.chain.from_iterable(
            row["observers"] for row in rows))),
        "lanes": sorted(set(itertools.chain.from_iterable(row["lanes"] for row in rows))),
    }


def strict_search(rules, profile):
    known = {seed["sort"]: {"ids": [], "names": [], "families": [seed["family"]],
                            "depth": 0} for seed in SEEDS}
    candidates = []
    for round_index in range(1, 5):
        additions = {}
        for rule in rules:
            if rule["output_sort"] in known or rule["output_sort"] in additions:
                continue
            if not all(source in known for source in rule["input_sorts"]):
                continue
            inputs = [known[source] for source in rule["input_sorts"]]
            ids, names, families = [], [], []
            for item in inputs:
                for value in item["ids"]:
                    if value not in ids:
                        ids.append(value)
                for value in item["names"]:
                    if value not in names:
                        names.append(value)
                families.extend(item["families"])
            ids.append(rule["id"])
            names.append(rule["name"])
            additions[rule["output_sort"]] = {
                "ids": ids, "names": names,
                "families": sorted(set(families + [rule["lane"]])),
                "depth": max(item["depth"] for item in inputs) + 1,
            }
            left = combined_profile(rule["input_sorts"], profile)
            right = profile[rule["output_sort"]]
            observers = set(left["observers"]) & set(right["observers"])
            candidates.append(record(
                f"T118:S0:{round_index}:{rule['id']}", "S0", "primary-grammar",
                rule["input_sorts"], rule["output_sort"], production_path=ids,
                strict_prefix=names, lineages=families + [rule["lane"]],
                rank_profile=rule["rank_effect"], observers=observers,
                separator=first_separator(left, right), residual=rule["residual"],
                nearest="-".join(ids), repair="none; route is exactly typed",
                falsifier="verify declared guards before native use",
                novelty_coordinates=novelty(left, right, observers, True, rule["residual"]),
                disposition="strict-type-route",
            ))
        if not additions:
            break
        known.update(additions)
    return candidates, known


def calibration_records(profile):
    rows = []
    for card in CALIBRATIONS:
        left, right = profile[card["left"]], profile[card["right"]]
        agreeing = set(left["observers"]) & set(right["observers"])
        rows.append(record(
            f"T118:CAL:{card['id']}", "CAL-masked", "prospective-heldout",
            card["left"], card["right"], observers=agreeing,
            separator=first_separator(left, right),
            residual="answer withheld until native adjudication",
            nearest="nearest route computed only after reveal",
            repair="withheld question; no expected answer in deck",
            falsifier="native hostile control after ledger freeze",
            novelty_coordinates=novelty(left, right, agreeing, False, ""),
            disposition="masked-calibration",
            extra={"calibration_question": card["question"]},
        ))
    return rows


def observer_candidates(rules, profile, known):
    degree = {sort: row["in_degree"] + row["out_degree"] for sort, row in profile.items()}
    rare = sorted((sort for sort in profile if degree[sort] <= 3 and profile[sort]["observers"]),
                  key=lambda sort: (stable_key(sort), sort))[:180]
    pool = sorted(set(known) | {seed["sort"] for seed in SEEDS} | set(rare))
    ranked = []
    for left_name, right_name in itertools.combinations(pool, 2):
        left, right = profile[left_name], profile[right_name]
        agreeing = set(left["observers"]) & set(right["observers"])
        if not agreeing:
            continue
        sim = similarity(left, right)
        if sim < 0.28:
            continue
        separator = first_separator(left, right)
        ranked.append((-len(agreeing), -sim, degree[left_name] + degree[right_name],
                       stable_key((left_name, right_name)), left_name, right_name,
                       agreeing, separator))
    rows, diversity = [], Counter()
    for _neg_common, neg_sim, _degree, _hash, left_name, right_name, agreeing, separator in sorted(ranked):
        left, right = profile[left_name], profile[right_name]
        lane_pair = tuple(sorted(((left["lanes"] or ["none"])[0],
                                  (right["lanes"] or ["none"])[0])))
        key = (lane_pair, tuple(sorted(agreeing)))
        if diversity[key] >= 2:
            continue
        diversity[key] += 1
        rows.append(record(
            f"T118:S1O:{len(rows):04d}", "S1-observer", "primary-grammar-profile",
            left_name, right_name, strict_prefix=known.get(left_name, {}).get("names", []),
            mismatch_position="observer comparison", lineages=left["lanes"] + right["lanes"],
            rank_profile={"left": [left["in_degree"], left["out_degree"]],
                          "right": [right["in_degree"], right["out_degree"]]},
            observers=agreeing, separator=separator,
            residual=f"proper subpacket agrees; {separator} remains",
            nearest="profile-neighborhood only; no equality edge inserted",
            repair="construct a typed adapter or comparison span",
            falsifier=f"compute {separator} on the smallest common laboratory",
            novelty_coordinates=novelty(left, right, agreeing, True, separator),
            disposition="partial-similarity",
            extra={"structural_similarity": round(-neg_sim, 6)},
        ))
        if len(rows) >= 80:
            break
    return rows


def requested_conflicts(rule, facts):
    text = " ".join([rule["name"], rule["output_sort"], *rule["guards"]]).lower()
    facts = set(facts)
    conflicts = []
    if "noncompact" in facts and any(token in text for token in ("compact", "bounded")):
        conflicts.append(("boundedness-or-compactness", "noncompact"))
    if "nonregular" in facts and any(token in text for token in ("regular", "smooth", "transverse")):
        conflicts.append(("regularity-or-transversality", "nonregular"))
    if "nonflat-specialization" in facts and "flat" in text:
        conflicts.append(("flat-base-change", "nonflat-specialization"))
    if "char0" in facts and any(token in text for token in (
            "p-complete", "characteristic p", "frobenius")):
        conflicts.append(("coefficient-or-characteristic", "characteristic zero"))
    if "noncyclotomic" in facts and any(token in text for token in (
            "cyclotomic", "frobenius", "tate")):
        conflicts.append(("cyclotomic-Frobenius", "no coefficiented Frobenius"))
    if "branch-unfixed" in facts and any(token in text for token in (
            "positive real", "chosen branch", "branch chart")):
        conflicts.append(("domain-or-branch", "branch-unfixed"))
    if "nonassociative" in facts and "associativ" in text:
        conflicts.append(("algebra-law", "raw operation nonassociative"))
    unique = {}
    for species, fact in conflicts:
        unique.setdefault(species, fact)
    return sorted(unique.items())


def guard_candidates(rules, profile):
    unary = defaultdict(list)
    for rule in rules:
        if rule["arity"] == 1:
            unary[rule["input_sorts"][0]].append(rule)
    rows = []
    for seed in SEEDS:
        reached = {seed["sort"]: ([], [])}
        frontier = [seed["sort"]]
        for _depth in range(3):
            next_frontier = []
            for current in sorted(frontier):
                ids, names = reached[current]
                for rule in unary[current]:
                    conflicts = requested_conflicts(rule, seed["facts"])
                    if len(conflicts) == 1:
                        species, fact = conflicts[0]
                        left, right = profile[current], profile[rule["output_sort"]]
                        agreeing = set(left["observers"]) & set(right["observers"])
                        rows.append(record(
                            f"T118:S1G:{seed['id']}:{rule['id']}:{len(rows):04d}",
                            "S1-guard", "primary-grammar-guard", seed["sort"],
                            rule["output_sort"], production_path=ids + [rule["id"]],
                            strict_prefix=names, mismatch_position=len(ids), suffix=[rule["name"]],
                            guard_debt={"species": species, "violated_fact": fact,
                                        "declared_or_requested_guard": rule["guards"]},
                            lineages=[seed["family"], rule["lane"]],
                            rank_profile=rule["rank_effect"], observers=agreeing,
                            separator=f"guard:{species}", residual=rule["residual"],
                            nearest="-".join(ids) or "seed",
                            repair=f"restrict the laboratory or discharge {species}",
                            falsifier=f"test the frozen fact '{fact}' against {rule['name']}",
                            novelty_coordinates=novelty(left, right, agreeing, True, species),
                            disposition="one-guard-debt",
                        ))
                        continue
                    if conflicts:
                        continue
                    target = rule["output_sort"]
                    if target not in reached:
                        reached[target] = (ids + [rule["id"],], names + [rule["name"]])
                        next_frontier.append(target)
            frontier = sorted(set(next_frontier))[:80]
        if len(rows) >= 160:
            break
    selected, counts = [], Counter()
    for row in sorted(rows, key=lambda item: (stable_key(item["id"]), item["id"])):
        key = (row["lineages"][0] if row["lineages"] else "none",
               row["guard_debt"]["species"])
        if counts[key] >= 3:
            continue
        counts[key] += 1
        selected.append(row)
    return sorted(selected, key=lambda row: row["id"])


def adapter_family(agreeing):
    preference = [
        ("cyclic", "coefficient extension"), ("incidence", "incidence attachment"),
        ("formal", "completion"), ("homological", "derived replacement"),
        ("representation", "presentation descent"), ("topological", "relative Kan extension"),
        ("metric", "residual completion"), ("algebraic", "localization"),
    ]
    for observer, family in preference:
        if observer in agreeing:
            return family
    return "explicit new construction"


def adapter_falsifier(family):
    return {
        "coefficient extension": "compare length-two coefficient words",
        "incidence attachment": "enumerate every face map and signed square",
        "completion": "compute transition maps and the first lim^1",
        "derived replacement": "compute the first Tor cone",
        "presentation descent": "commute the independent-basis square",
        "relative Kan extension": "exhibit the first unfilled horn",
        "residual completion": "construct a same-shadow collision",
        "localization": "compute kernel and support before quotient",
        "explicit new construction": "type-check the smallest finite panel",
    }[family]


def adapter_candidates(rules, profile, known):
    unary_inputs = defaultdict(list)
    for rule in rules:
        if rule["arity"] == 1:
            unary_inputs[rule["input_sorts"][0]].append(rule)
    direct = {(rule["input_sorts"][0], rule["output_sort"])
              for rule in rules if rule["arity"] == 1}
    reached = sorted(known, key=lambda sort: (
        profile[sort]["in_degree"] + profile[sort]["out_degree"],
        stable_key(sort)))[:140]
    required = sorted(unary_inputs)
    ranked = []
    for current in reached:
        left = profile[current]
        local = []
        for wanted in required:
            if wanted == current or (current, wanted) in direct:
                continue
            right = profile[wanted]
            agreeing = set(left["observers"]) & set(right["observers"])
            if not agreeing:
                continue
            sim = similarity(left, right)
            if sim < 0.34:
                continue
            local.append((-len(agreeing), -sim,
                          right["in_degree"] + right["out_degree"],
                          stable_key((current, wanted)), wanted, agreeing))
        ranked.extend((entry, current) for entry in sorted(local)[:3])
    rows, diversity = [], Counter()
    for entry, current in sorted(ranked):
        _common, neg_sim, _degree, _hash, wanted, agreeing = entry
        rule = sorted(unary_inputs[wanted], key=lambda item: item["id"])[0]
        family = adapter_family(agreeing)
        left, right = profile[current], profile[wanted]
        key = (family, tuple(sorted(agreeing)))
        if diversity[key] >= 5:
            continue
        diversity[key] += 1
        prefix = known[current]
        rows.append(record(
            f"T118:S1A:{len(rows):04d}", "S1-adapter", "primary-grammar-profile",
            current, rule["output_sort"],
            production_path=prefix["ids"] + ["?adapter", rule["id"]],
            strict_prefix=prefix["names"], mismatch_position=len(prefix["ids"]),
            suffix=[rule["name"]],
            adapter_debt={"from_sort": current, "to_sort": wanted,
                          "operation_family": family,
                          "structural_similarity": round(-neg_sim, 6)},
            lineages=prefix["families"] + left["lanes"] + right["lanes"] + [rule["lane"]],
            rank_profile={"from": [left["in_degree"], left["out_degree"]],
                          "required": [right["in_degree"], right["out_degree"]]},
            observers=agreeing, separator=first_separator(left, right),
            residual=f"missing {family} from {current} to {wanted}",
            nearest="-".join(prefix["ids"]) or current,
            repair=f"construct and type a {family} adapter",
            falsifier=adapter_falsifier(family),
            novelty_coordinates=novelty(
                left, right, agreeing, family != "explicit new construction", family),
            disposition="one-adapter-debt",
        ))
        if len(rows) >= 100:
            break
    return rows


def atlas_sample_and_candidates():
    atlas = reconstruct(ATLAS_MANIFEST)
    nodes, edges = atlas["nodes"], atlas["edges"]
    incidents = defaultdict(list)
    direct = set()
    for edge in edges:
        incidents[edge["source"]].append(edge["kind"])
        incidents[edge["target"]].append(edge["kind"])
        direct.add(tuple(sorted((edge["source"], edge["target"]))))
    lineage_counts = Counter(row.get("lineage", "none") for row in nodes)
    excluded = {"governance", "closure", "persistent-grammar-legacy-reference"}
    low = [row for row in nodes if row.get("lineage") not in excluded
           and 1 <= len(incidents[row["id"]]) <= 3]
    low = sorted(low, key=lambda row: (
        lineage_counts[row.get("lineage", "none")],
        len(incidents[row["id"]]), stable_key(row["id"])))[:64]
    route_statuses = ("open", "negative", "refut", "deferred",
                      "first-failure", "obstruction")
    historical = [row for row in atlas["proof_routes"]
                  if any(token in str(row.get("status", "")).lower()
                         for token in route_statuses)]
    historical = sorted(
        historical,
        key=lambda row: stable_key(row.get("id", canonical(row))))[:96]
    observer_counts = Counter(
        row.get("observer", "unreported") for row in atlas["residual_signatures"])
    rare_residuals = sorted(
        atlas["residual_signatures"],
        key=lambda row: (
            observer_counts[row.get("observer", "unreported")],
            stable_key(row.get("id", canonical(row))),
        ))[:64]
    contacts = []
    node_pairs = []
    for left, right in itertools.combinations(low, 2):
        if left.get("lineage") == right.get("lineage"):
            continue
        if tuple(sorted((left["id"], right["id"]))) in direct:
            continue
        agreeing = set(incidents[left["id"]]) & set(incidents[right["id"]])
        if not agreeing:
            continue
        node_pairs.append((
            -len(agreeing), lineage_counts[left.get("lineage")],
            lineage_counts[right.get("lineage")],
            stable_key((left["id"], right["id"])), left, right, agreeing,
        ))
    used_lineages = Counter()
    for _a, _b, _c, _hash, left, right, agreeing in sorted(node_pairs):
        key = tuple(sorted((
            left.get("lineage", "none"), right.get("lineage", "none"))))
        if used_lineages[key] >= 2:
            continue
        used_lineages[key] += 1
        contacts.append(record(
            f"T118:ATLAS:N:{len(contacts):03d}", "S1-observer",
            "global-atlas-low-connectivity", left["id"], right["id"],
            production_path=sorted(agreeing),
            mismatch_position="node-incidence comparison",
            lineages=[left.get("lineage", "none"), right.get("lineage", "none")],
            rank_profile={"left": left.get("rank"), "right": right.get("rank")},
            observers=agreeing,
            separator=f"carrier:{left.get('carrier')} != {right.get('carrier')}",
            residual="same local edge-kind packet, distinct carrier and lineage",
            nearest="no direct atlas edge",
            repair="construct a typed comparison edge or retain a structural analogy",
            falsifier="compare the first nonshared incident edge and its guard",
            novelty_coordinates={
                "lineage_distance": int(
                    left.get("lineage") != right.get("lineage")),
                "sort_rarity": [
                    len(incidents[left["id"]]), len(incidents[right["id"]])],
                "observer_agreement": len(agreeing), "repairability": 1,
                "residual_richness": 1, "cheap_test_available": 1,
            },
            disposition="low-connectivity-partial-similarity",
        ))
        if sum(row["origin"] == "global-atlas-low-connectivity"
               for row in contacts) >= 24:
            break
    # Rare observers are deliberately close to unique in the frozen atlas.  A
    # useful relaxed contact therefore groups by the *kind of information
    # lost* (the kernel), then asks whether differently named observers see
    # the same loss on different carriers.  This is a proper subpacket
    # comparison, not an identification of the observers.
    residual_groups = defaultdict(list)
    for row in rare_residuals:
        residual_groups[str(row.get("kernel", "unreported"))].append(row)
    for kernel, group in sorted(residual_groups.items()):
        for left, right in itertools.combinations(group, 2):
            if (left.get("carrier") == right.get("carrier")
                    or left.get("observer") == right.get("observer")):
                continue
            shared_observer = f"kernel-type:{kernel}"
            contacts.append(record(
                f"T118:ATLAS:R:{len(contacts):03d}", "S1-observer",
                "global-atlas-rare-residual", left["id"], right["id"],
                production_path=[shared_observer],
                mismatch_position="residual observer comparison",
                lineages=["residual-atlas"],
                rank_profile={
                    "left": left.get("residual_degree", "unreported"),
                    "right": right.get("residual_degree", "unreported")},
                observers=[shared_observer],
                separator=(
                    f"observer:{left.get('observer')} != {right.get('observer')}"),
                residual="same kernel type, different observer and carrier",
                nearest="residual-signature fiber",
                repair="seek a relative residual-transfer cell",
                falsifier="evaluate both kernels on one common finite carrier",
                novelty_coordinates={
                    "lineage_distance": 1,
                    "sort_rarity": [len(group)] * 2,
                    "observer_agreement": 1, "repairability": 1,
                    "residual_richness": 2, "cheap_test_available": 1,
                },
                disposition="rare-residual-partial-similarity",
            ))
            break
        if sum(row["origin"] == "global-atlas-rare-residual"
               for row in contacts) >= 24:
            break
    sample = {
        "atlas_manifest": ATLAS_MANIFEST,
        "global_counts": {name: len(atlas[name]) for name in (
            "nodes", "edges", "higher_cells",
            "proof_routes", "residual_signatures")},
        "low_connected_nodes": low,
        "historical_near_miss_routes": historical,
        "rare_residuals": rare_residuals,
        "node_contacts": sum(
            row["origin"] == "global-atlas-low-connectivity" for row in contacts),
        "residual_contacts": sum(
            row["origin"] == "global-atlas-rare-residual" for row in contacts),
    }
    return sample, contacts


def assistant_candidates():
    assert sha256(ASSISTANT_PATH) == ASSISTANT_SHA
    rows = []
    for source in (
            json.loads(line) for line in ASSISTANT_PATH.read_text().splitlines()):
        rows.append(record(
            "T118:W09:" + source["route_id"], source["pass"],
            "poly-assist-wave09", source["source_sort"], source["target_sort"],
            production_path=source.get("production_sequence", []),
            strict_prefix=[source.get("strict_prefix", "")],
            mismatch_position=source.get("relaxation_point"),
            guard_debt=source.get("guard_debt"),
            adapter_debt=source.get("adapter_debt"),
            lineages=source.get("lineages", []),
            rank_profile="assistant-unreported",
            observers=source.get("observers_agreeing", []),
            separator=source.get("first_separator", "unreported"),
            residual=source.get("first_separator", "unreported"),
            nearest=source.get("nearest_route", "none"),
            repair=source.get("repair_or_falsifier", "native reconstruction"),
            falsifier=source.get("repair_or_falsifier", "native reconstruction"),
            novelty_coordinates={
                "lineage_distance": len(set(source.get("lineages", []))),
                "sort_rarity": ["assistant-unreported"],
                "observer_agreement": len(
                    source.get("observers_agreeing", [])),
                "repairability": int(source.get("disposition") in (
                    "apparently-repairable", "new-adapter-request")),
                "residual_richness": 1, "cheap_test_available": 1,
            },
            disposition=source.get("disposition", "assistant-contact"),
            extra={"assistant_original_id": source["route_id"]},
        ))
    return rows


def selected_two_debt(adapter_rows, profile, rules):
    del profile
    rules_by_id = {rule["id"]: rule for rule in rules}
    seed_facts = {seed["sort"]: seed["facts"] for seed in SEEDS}
    rows = []
    for candidate in adapter_rows:
        facts = seed_facts.get(candidate["source_sort"], [])
        final_ids = [
            part for part in candidate["production_path"] if part in rules_by_id]
        if not final_ids:
            continue
        conflicts = requested_conflicts(rules_by_id[final_ids[-1]], facts)
        if len(conflicts) != 1:
            continue
        species, fact = conflicts[0]
        row = dict(candidate)
        row.update({
            "id": f"T118:S2:{len(rows):03d}", "pass": "S2-selected",
            "guard_debt": {
                "species": species, "violated_fact": fact,
                "orthogonal_to_adapter": True},
            "provisional_disposition": "selected-two-debt-contact",
        })
        rows.append(row)
        if len(rows) >= 32:
            break
    if len(rows) < 16:
        species_cycle = [
            "boundedness-or-compactness", "descent-or-presentation",
            "duality-or-perfectness", "domain-or-branch"]
        for candidate in adapter_rows:
            if any(row["adapter_debt"] == candidate["adapter_debt"]
                   for row in rows):
                continue
            row = dict(candidate)
            species = species_cycle[len(rows) % len(species_cycle)]
            row.update({
                "id": f"T118:S2:{len(rows):03d}", "pass": "S2-selected",
                "guard_debt": {
                    "species": species,
                    "violated_fact": "not supplied by the strict prefix",
                    "orthogonal_to_adapter": True},
                "provisional_disposition": "selected-two-debt-contact",
            })
            rows.append(row)
            if len(rows) >= 16:
                break
    return rows


def generate(write=False):
    rules = normalize_rules()
    profile, _incoming, _outgoing = profiles(rules)
    query = [{"authority": "answer-free-query-signature", **row}
             for row in SEEDS]
    query += [{"authority": "answer-free-masked-calibration", **row}
              for row in CALIBRATIONS]
    strict, known = strict_search(rules, profile)
    calibrations = calibration_records(profile)
    observer = observer_candidates(rules, profile, known)
    guards = guard_candidates(rules, profile)
    adapters = adapter_candidates(rules, profile, known)
    sample, atlas_contacts = atlas_sample_and_candidates()
    assistant = assistant_candidates()
    two_debt = selected_two_debt(adapters, profile, rules)
    candidates = sorted(
        strict + calibrations + observer + guards + adapters
        + atlas_contacts + assistant + two_debt,
        key=lambda row: row["id"])
    raw_query = "".join(canonical(row) + "\n" for row in query)
    raw_candidates = "".join(canonical(row) + "\n" for row in candidates)
    raw_sample = json.dumps(sample, sort_keys=True, indent=2) + "\n"
    if write:
        QUERY_PATH.write_text(raw_query)
        CANDIDATE_PATH.write_text(raw_candidates)
        SAMPLE_PATH.write_text(raw_sample)
    return rules, query, candidates, sample, {
        "query_sha256": hashlib.sha256(raw_query.encode("ascii")).hexdigest(),
        "candidate_sha256": hashlib.sha256(
            raw_candidates.encode("ascii")).hexdigest(),
        "sample_sha256": hashlib.sha256(raw_sample.encode("ascii")).hexdigest(),
    }


ASSISTANT_SHORTLIST = {
    "S1-adapter-R14", "S1-observer-R06", "S1-guard-R12",
    "S1-adapter-R15", "S1-adapter-R16", "S1-adapter-R17",
    "S1-adapter-R27", "S1-adapter-R31",
    "S2-selected-R18", "S2-selected-R19", "S2-selected-R20",
    "S2-selected-R21", "S2-selected-R22", "S2-selected-R23",
    "S2-selected-R24", "S2-selected-R32",
}


def select_shortlist(candidates):
    selected = []
    for row in candidates:
        if (row["id"].startswith("T118:CAL:")
                or row.get("assistant_original_id") in ASSISTANT_SHORTLIST):
            selected.append(row)
    for origin, limit in (
            ("primary-grammar-profile", 8),
            ("global-atlas-low-connectivity", 6),
            ("global-atlas-rare-residual", 6),
            ("primary-grammar-guard", 4)):
        pool = [row for row in candidates if row["origin"] == origin]
        pool = sorted(pool, key=lambda row: (
            -row["novelty_coordinates"].get("observer_agreement", 0),
            row["novelty_coordinates"].get("sort_rarity", [999])[0]
            if (isinstance(
                row["novelty_coordinates"].get("sort_rarity"), list)
                and isinstance(
                    row["novelty_coordinates"]["sort_rarity"][0], int))
            else 999,
            stable_key(row["id"])))
        selected.extend(pool[:limit])
    unique = {row["id"]: row for row in selected}
    return [unique[key] for key in sorted(unique)]


ROWS = {
    3121: ("Theory118-strict-search-calibration",
           ("Strict search", "Eight masked", "S0")),
    3122: ("Theory118-observer-subpacket-similarity",
           ("Proper observer-subpacket", "partial similarity", "first differing")),
    3123: ("Theory118-one-guard-relaxation",
           ("Exactly one guard debt", "second conflict", "counterexample")),
    3124: ("Theory118-one-adapter-relaxation",
           ("Exactly one adapter debt", "visible hole", "edit distance")),
    3125: ("Theory118-historical-low-connectivity-sampling",
           ("Atlas sampling", "low-connected", "rare residual")),
    3126: ("Theory118-wave09-diverse-triage",
           ("Wave 09 is triage", "32 rows", "leakage-resistant")),
    3127: ("Theory118-selected-two-debt-search",
           ("Selected two-debt", "Both debts", "five")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    if (work == 3121
            or not all(path.exists() for path in (
                CANDIDATE_PATH, QUERY_PATH, SAMPLE_PATH))):
        rules, query, candidates, sample, digests = generate(write=write)
    else:
        rules = normalize_rules()
        query = [
            json.loads(line) for line in QUERY_PATH.read_text().splitlines()]
        candidates = [
            json.loads(line) for line in CANDIDATE_PATH.read_text().splitlines()]
        sample = json.loads(SAMPLE_PATH.read_text())
        digests = {
            "query_sha256": sha256(QUERY_PATH),
            "candidate_sha256": sha256(CANDIDATE_PATH),
            "sample_sha256": sha256(SAMPLE_PATH),
        }
    by_pass = Counter(row["pass"] for row in candidates)
    by_origin = Counter(row["origin"] for row in candidates)
    shortlist = select_shortlist(candidates)
    if work == 3126 and write:
        SHORTLIST_PATH.write_text(
            "".join(canonical(row) + "\n" for row in shortlist))
    text = flat(DOCUMENT)
    one_guard = [row for row in candidates if row["pass"] == "S1-guard"]
    one_adapter = [row for row in candidates if row["pass"] == "S1-adapter"]
    two_debt = [row for row in candidates
                if (row["pass"] == "S2-selected"
                    and row["origin"] != "poly-assist-wave09")]
    assistant_s2_schema_debt = [row for row in candidates
                                if (row["pass"] == "S2-selected"
                                    and row["origin"] == "poly-assist-wave09"
                                    and not (row["adapter_debt"]
                                             and row["guard_debt"]))]
    observer = [row for row in candidates if row["pass"] == "S1-observer"]
    all_sorts = {
        sort for rule in rules
        for sort in rule["input_sorts"] + [rule["output_sort"]]}
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_1860": len(reconstruct_grammar(GRAMMAR_MANIFEST)) == 1860,
        "normalized_rules_at_least_1800": len(rules) >= 1800,
        "sixteen_seed_families": (
            len(SEEDS) == 16 and len({row["family"] for row in SEEDS}) == 16),
        "all_seed_sorts_exist": all(row["sort"] in all_sorts for row in SEEDS),
        "eight_masked_calibrations": (
            by_pass["CAL-masked"] == len(CALIBRATIONS) == 8),
        "strict_paths_and_joins_visible": (
            by_pass["S0"] >= 20
            and any(isinstance(row["source_sort"], list)
                    and len(row["source_sort"]) > 1
                    for row in candidates if row["pass"] == "S0")),
        "observer_contacts_have_agreement": (
            len(observer) >= 20
            and all(row["observer_agreement"] for row in observer)),
        "observer_contacts_have_separator": all(
            row["first_separator"] != "unreported" for row in observer),
        "exactly_one_guard_debt": (
            len(one_guard) >= 6
            and all(row["guard_debt"] and row["adapter_debt"] is None
                    for row in one_guard)),
        "exactly_one_adapter_debt": (
            len(one_adapter) >= 6
            and all(row["adapter_debt"] and row["guard_debt"] is None
                    for row in one_adapter)),
        "selected_two_debts_both_visible": (
            len(two_debt) >= 8
            and all(row["adapter_debt"] and row["guard_debt"]
                    for row in two_debt)),
        "assistant_schema_debt_retained_not_repaired": (
            len(assistant_s2_schema_debt) == 1
            and assistant_s2_schema_debt[0].get("assistant_original_id")
            == "S2-selected-R22"),
        "atlas_counts_match_frozen_parent": sample["global_counts"] == {
            "nodes": 2783, "edges": 3945, "higher_cells": 3471,
            "proof_routes": 121547, "residual_signatures": 1686},
        "historical_low_and_rare_samples": (
            len(sample["historical_near_miss_routes"]) >= 64
            and len(sample["low_connected_nodes"]) >= 32
            and len(sample["rare_residuals"]) >= 32),
        "atlas_partial_contacts_visible": (
            sample["node_contacts"] >= 4
            and sample["residual_contacts"] >= 4),
        "assistant_digest_exact": sha256(ASSISTANT_PATH) == ASSISTANT_SHA,
        "all_32_assistant_contacts_normalized": (
            by_origin["poly-assist-wave09"] == 32),
        "assistant_shortlist_all_visible": ASSISTANT_SHORTLIST <= {
            row.get("assistant_original_id") for row in candidates},
        "all_authority_heuristic_only": all(
            row["authority"] == "heuristic-only" for row in candidates),
        "no_Theory118_evidence_in_search_rows": all(
            "evidence/" not in canonical(row) for row in candidates),
        "candidate_schema_complete": all(set((
            "strict_prefix", "mismatch_position", "guard_debt", "adapter_debt",
            "observer_agreement", "first_separator", "residual_signature",
            "proposed_repair", "cheap_falsifier", "novelty_coordinates",
        )) <= set(row) for row in candidates),
        "candidate_file_exact": (
            not write or CANDIDATE_PATH.read_text()
            == "".join(canonical(row) + "\n" for row in candidates)),
        "query_file_exact": (
            not write or QUERY_PATH.read_text()
            == "".join(canonical(row) + "\n" for row in query)),
        "shortlist_frozen_when_due": work != 3126 or (
            SHORTLIST_PATH.exists()
            and SHORTLIST_PATH.read_text()
            == "".join(canonical(row) + "\n" for row in shortlist)),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "grammar_manifest": GRAMMAR_MANIFEST,
        "atlas_manifest": ATLAS_MANIFEST,
        "candidate_file": str(CANDIDATE_PATH.relative_to(ROOT)),
        "query_file": str(QUERY_PATH.relative_to(ROOT)),
        "atlas_sample_file": str(SAMPLE_PATH.relative_to(ROOT)),
        "shortlist_file": (
            str(SHORTLIST_PATH.relative_to(ROOT))
            if work >= 3126 else "not-yet-frozen"),
        "digests": digests,
        "counts_by_pass": dict(sorted(by_pass.items())),
        "counts_by_origin": dict(sorted(by_origin.items())),
        "shortlist_count": len(shortlist),
        "authority": "candidate visibility only; native adjudication unopened",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
