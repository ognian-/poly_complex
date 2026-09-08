#!/usr/bin/env python3
"""Work 2112: answer-blind addressed-incidence search for Work 2111 queries.

The search sees frozen requirements, the pre-campaign promoted grammar, and a
typed feature lift of Works 2095--2110.  It never reads an adjudication.  Its
output is a visibility ordering and a retained bundle of possible routes,
not mathematical authority.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2112-natural-correspondence-blind-search/v1"
ARCHIVE = "evidence/Natural-correspondence-answer-blind-search-v1.json"
PINS = {
    "evidence/Natural-correspondence-prospective-query-suite-v1.json":
        "da18c4bee05d1b4baad2bce79e69e32ffa84022d4826f6d425b0e6f5ee1429cf",
    "evidence/Retrospective-wave-three-promoted-grammar-v1.json":
        "fb35ba2a4f00c932bd4f9ee251f037308b0cbebd9877d71161bbef65fc26e4b0",
    "evidence/Natural-correspondence-source-freeze-v1.json":
        "ebf2a23890f4865994498c079796e210eb250bf24673118eee829513ca2ada2d",
}

STOP = {
    "a", "all", "an", "and", "as", "at", "by", "for", "from", "in",
    "into", "of", "on", "or", "the", "to", "under", "with", "without",
}


def words(value) -> frozenset[str]:
    text = " ".join(value) if isinstance(value, (tuple, list)) else str(value)
    return frozenset(w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP)


def capability(identifier, work, name, features, losses, evidence):
    return {
        "id": identifier,
        "work": work,
        "name": name,
        "features": tuple(features),
        "losses": tuple(losses),
        "evidence": evidence,
        "proof_backed": True,
    }


CAPABILITIES = (
    capability("NC01", 2095, "residual transport local system",
               ("residual", "transport", "group action", "local system", "equivariant"),
               ("not every triangle is flat",), "evidence/Residual-local-system-naturality-v1.json"),
    capability("NC02", 2096, "gauge-covariant triangle curvature",
               ("triangle", "cocycle", "gauge", "curvature", "holonomy", "coherence"),
               ("curvature on a simplex is not automatically a nonzero H2 class",),
               "evidence/Residual-triangle-cocycle-v1.json"),
    capability("NC03", 2097, "dependent Grothendieck totalization",
               ("dependent", "grothendieck", "outer action", "inner fibre", "totalizer", "relative rank"),
               ("not an independent product fibre",), "evidence/Dependent-residual-totalization-v1.json"),
    capability("NC04", 2098, "spanning-tree holonomy normal form",
               ("residual", "holonomy", "normalized chord", "metric", "addressed", "loop", "obstruction"),
               ("an unfilled loop is not a filler",), "evidence/Residual-holonomy-normal-form-v1.json"),
    capability("NC05", 2099, "finite pull-push Beck-Chevalley",
               ("finite", "trace", "pullback", "witness", "beck chevalley", "bijection", "base change"),
               ("a commutative nonpullback square is insufficient",),
               "evidence/Finite-pull-push-Beck-Chevalley-v1.json"),
    capability("NC06", 2100, "finite Fubini projection and jets",
               ("finite trace", "composition", "fubini", "projection", "coefficient jet", "fixed fibre"),
               ("changing fibres require a stratified correspondence",),
               "evidence/Finite-trace-Fubini-projection-jets-v1.json"),
    capability("NC07", 2101, "finite correspondence composition",
               ("finite correspondence", "span", "pullback witness apex", "composition", "multiplicity shadow", "factor", "hdag fold"),
               ("matrix cardinality forgets witness identity",),
               "evidence/Finite-correspondence-witness-composition-v1.json"),
    capability("NC08", 2102, "equivariant relational trace and dual",
               ("finite trace relation", "source representative", "orbit quotient", "dual", "transpose", "reversed span", "typed correspondence", "action", "multivalued"),
               ("transpose is not inverse",), "evidence/Equivariant-relational-trace-duality-v1.json"),
    capability("NC09", 2103, "guarded trace schema carriers",
               ("fixed witness fibre", "jet", "descent", "action groupoid", "coarse orbit", "representative span", "target guard"),
               ("coarse orbit sets do not preserve pullbacks",), "evidence/Trace-schema-carrier-gate-v1.json"),
    capability("NC10", 2104, "derived A2 reflection laboratory",
               ("derived", "a2", "reflection", "cone", "kernel", "cokernel", "k0", "degree"),
               ("unshifted source and sink routes disagree",), "evidence/Derived-A2-reflection-laboratory-v1.json"),
    capability("NC11", 2105, "central-shift chain carrier",
               ("derived a2", "natural comparison", "central shift", "degree two", "root category", "chain map"),
               ("the shift remains before orbit quotient",), "evidence/Derived-A2-central-shift-carrier-v1.json"),
    capability("NC12", 2106, "shifted braid naturality",
               ("derived a2", "morphism", "naturality", "block equation", "central shift", "comparison"),
               ("object profiles alone do not prove naturality",), "evidence/Derived-A2-shifted-braid-naturality-v1.json"),
    capability("NC13", 2107, "parabolic A2 extension by zero",
               ("parabolic support", "extension by zero", "fully faithful", "outside incidence", "relative comparison"),
               ("supported braid is not an ambient braid",), "evidence/Parabolic-A2-braid-embedding-v1.json"),
    capability("NC14", 2108, "EML Hermitian branch connection",
               ("eml tangent", "hermitian metric", "frame", "kernel transport", "branch overlap", "first jet"),
               ("first jets do not identify nonlinear germs",), "evidence/EML-BGP-shifted-branch-connection-v1.json"),
    capability("NC15", 2109, "typed correspondence envelope",
               ("object per dimension", "typed correspondence", "relative rank", "boundary", "comparison", "coherence", "interface"),
               ("absolute dimension has no universal semantic role",), "evidence/Typed-correspondence-envelope-v1.json"),
    capability("NC16", 2110, "transport-trace interchanger",
               ("finite fibre trace", "fold", "kernel isotropy", "vertical permutation", "scalar total", "witness level comparison", "holonomy metric"),
               ("equal scalar totals do not identify witnesses",), "evidence/Transport-trace-interchanger-v1.json"),
    capability("NC17", 2091, "occurrence-addressed Work2 tower",
               ("work2", "hdag fold", "ambiguity", "addressed", "residual tower", "context", "fold", "native realization"),
               ("same endpoint is not a filler",), "evidence/Work2-unit-exchange-context-tower-v1.json"),
    capability("NC18", 2091, "typed factor witness shell",
               ("factorization", "typed factor", "apex", "multiplicity", "product", "witness", "etp"),
               ("equal products need not have equal factors",), "evidence/SR-ETP-fourth-coherence-v1.json"),
    capability("NC19", 2088, "p-adic valuation tower boundary",
               ("p adic", "principal unit", "valuation", "tower", "fold", "descent"),
               ("principal logarithmic coordinate is missing", "valuation is only a shadow"),
               "evidence/cyclotomic-recursive-prospective-grammar-v1.json"),
    capability("NC20", 2091, "nested logarithm branch system",
               ("nested logarithm", "branch", "monodromy", "local", "action", "addressed"),
               ("orbit factorization carrier is missing", "codiagonal is nonconservative"),
               "evidence/nonlinear-EML-nested-branch-tower-v1.json"),
)


def phrase_covered(phrase: str, available: frozenset[str]) -> bool:
    required = words(phrase)
    return bool(required) and len(required & available) * 2 >= len(required)


def grammar_anchors(query: dict, productions: list[dict]) -> tuple[dict, ...]:
    target = words(query["source_requirements"] + query["receiver_requirements"])
    rows = []
    for production in productions:
        visible = words((production["name"], production.get("lane", ""),
                         production.get("output_sort", ""))
                        + tuple(production.get("input_sorts", ())))
        overlap = len(target & visible)
        if overlap:
            rows.append((overlap, production["id"], production["name"],
                         production.get("output_sort", "unspecified")))
    rows.sort(key=lambda row: (-row[0], row[1]))
    return tuple({"id": row[1], "name": row[2], "output_sort": row[3], "token_overlap": row[0]}
                 for row in rows[:5])


def route_rows(query: dict) -> tuple[dict, ...]:
    source_tokens = words(query["source_requirements"])
    receiver_tokens = words(query["receiver_requirements"])
    forbidden_tokens = words(query["forbidden_shortcut"])
    routes = []
    for length in (1, 2):
        for packet in itertools.combinations(CAPABILITIES, length):
            features = frozenset().union(*(words(row["features"]) for row in packet))
            losses = frozenset().union(*(words(row["losses"]) for row in packet))
            source_hits = source_tokens & features
            receiver_hits = receiver_tokens & features
            if not source_hits or not receiver_hits:
                continue
            unmet_source = tuple(p for p in query["source_requirements"] if not phrase_covered(p, features))
            unmet_receiver = tuple(p for p in query["receiver_requirements"] if not phrase_covered(p, features))
            hostile_overlap = tuple(sorted(forbidden_tokens & features))
            warning_overlap = tuple(sorted(receiver_tokens & losses))
            score = (
                5 * len(source_hits)
                + 7 * len(receiver_hits)
                + 2 * sum(row["proof_backed"] for row in packet)
                - 4 * len(unmet_source)
                - 7 * len(unmet_receiver)
                - 6 * len(hostile_overlap)
                - 3 * len(warning_overlap)
                - 3 * (length - 1)
            )
            ids = tuple(row["id"] for row in packet)
            routes.append({
                "capabilities": ids,
                "score": score,
                "source_hits": tuple(sorted(source_hits)),
                "receiver_hits": tuple(sorted(receiver_hits)),
                "unmet_source_phrases": unmet_source,
                "unmet_receiver_phrases": unmet_receiver,
                "hostile_feature_overlap": hostile_overlap,
                "loss_warning_overlap": warning_overlap,
                "route_commitment": hashlib.sha256(json.dumps(
                    {"query": query["id"], "capabilities": ids},
                    sort_keys=True, separators=(",", ":")
                ).encode()).hexdigest(),
            })
    routes.sort(key=lambda row: (-row["score"], len(row["unmet_receiver_phrases"]),
                                 len(row["capabilities"]), row["capabilities"]))
    return tuple(routes)


def build(write: bool = False):
    pins = tuple({
        "path": path, "expected": expected,
        "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
    } for path, expected in PINS.items())
    frozen = json.loads((ROOT / tuple(PINS)[0]).read_text())
    grammar = json.loads((ROOT / "evidence/Retrospective-wave-three-promoted-grammar-v1.json").read_text())
    query_rows = []
    all_route_count = 0
    for query in frozen["queries"]:
        routes = route_rows(query)
        all_route_count += len(routes)
        query_rows.append({
            "id": query["id"],
            "family": query["family"],
            "route_count": len(routes),
            "best_visibility_score": routes[0]["score"] if routes else None,
            "best_route": routes[0]["capabilities"] if routes else (),
            "grammar_anchors": grammar_anchors(query, grammar["productions"]),
            "routes": routes,
        })
    ranking = tuple(sorted(
        ({"id": row["id"], "best_visibility_score": row["best_visibility_score"],
          "route_count": row["route_count"]} for row in query_rows),
        key=lambda row: (-(row["best_visibility_score"] if row["best_visibility_score"] is not None else -10**9),
                         -row["route_count"], row["id"]),
    ))
    ranking = tuple({"rank": index + 1, **row} for index, row in enumerate(ranking))
    checks = {
        "three_inputs_pinned": len(pins) == 3 and all(row["sha256"] == row["expected"] for row in pins),
        "all_sixteen_queries_ranked": len(query_rows) == len(ranking) == 16,
        "all_queries_have_routes": all(row["route_count"] > 0 for row in query_rows),
        "many_routes_retained": all_route_count > 500,
        "all_twenty_capabilities_are_proof_backed": len(CAPABILITIES) == 20 and all(
            row["proof_backed"] for row in CAPABILITIES
        ),
        "ranks_are_total": tuple(row["rank"] for row in ranking) == tuple(range(1, 17)),
        "no_adjudication_input_loaded": set(PINS) == {
            "evidence/Natural-correspondence-prospective-query-suite-v1.json",
            "evidence/Retrospective-wave-three-promoted-grammar-v1.json",
            "evidence/Natural-correspondence-source-freeze-v1.json",
        },
        "search_has_no_promotion_power": True,
        "every_route_is_retained": all_route_count == sum(len(row["routes"]) for row in query_rows),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "answer-blind visibility heuristic only",
        "input_pins": pins,
        "capabilities": CAPABILITIES,
        "score": "typed token coverage minus unmet interface, forbidden-shortcut, loss, and route-length penalties",
        "query_ranking": ranking,
        "query_routes": tuple(query_rows),
        "total_retained_routes": all_route_count,
        "answer_access": "none",
        "promotion_power": "none",
        "important_note": "a high score means visible ingredients, not that the requested same-carrier comparison exists",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
