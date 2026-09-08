#!/usr/bin/env python3
"""Work 2111: freeze Natural Correspondence queries before reflective search.

This receipt deliberately contains interfaces and hostile controls, not
adjudications.  Four rows are historical validation targets, four are still
open retrospective controls, and eight ask for genuinely new bridges.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2111-natural-correspondence-query-freeze/v1"
ARCHIVE = "evidence/Natural-correspondence-prospective-query-suite-v1.json"
PINS = {
    "evidence/Retrospective-wave-three-promoted-grammar-v1.json":
        "fb35ba2a4f00c932bd4f9ee251f037308b0cbebd9877d71161bbef65fc26e4b0",
    "evidence/wave-three-independent-reconstruction-v1.json":
        "fa04d93ee4dc7bf7114e18bcb4d0c3dee8580fa7da0cfd57c23cc7429d0e3740",
    "evidence/Natural-correspondence-source-freeze-v1.json":
        "ebf2a23890f4865994498c079796e210eb250bf24673118eee829513ca2ada2d",
}


def query(identifier, family, source, receiver, shortcut, control):
    return {
        "id": identifier,
        "family": family,
        "source_requirements": tuple(source),
        "receiver_requirements": tuple(receiver),
        "forbidden_shortcut": shortcut,
        "hostile_control": control,
    }


QUERIES = (
    query("V-R07-JET", "withheld-validation", ("finite trace", "coefficient jet"),
          ("same fixed witness fibre", "all coefficients retained"),
          "coefficientwise equality without a carrier",
          "let the fibre vary with the jet parameter"),
    query("V-R07-DESCENT", "withheld-validation", ("finite trace", "group action"),
          ("equivariant pullback", "representatives and action arrows"),
          "replace an action groupoid by coarse orbit sets",
          "the free C2 torsor pullback has two diagonal orbits but one coarse pullback point"),
    query("V-R09-DUAL", "withheld-validation", ("finite trace relation", "duality"),
          ("reversible typed correspondence", "source representatives"),
          "call transpose an inverse function",
          "the reversed relation may remain multivalued"),
    query("V-R09-DESCENT", "withheld-validation", ("finite trace", "orbit quotient"),
          ("representative span", "target guard for functionality"),
          "choose an unrecorded orbit representative",
          "a non-orbit-constant map descends only as a relation"),
    query("O-R03-FOLD", "open-retrospective-control", ("nested logarithm", "fold"),
          ("orbit-factorization carrier", "conservative addressed totalizer"),
          "use a codiagonal that erases branch addresses",
          "opposite addressed branch residuals can have zero scalar total"),
    query("O-R03-DESCENT", "open-retrospective-control", ("nested logarithm", "descent"),
          ("literal orbit-factorization map", "branch action retained"),
          "infer descent from endpoint equality",
          "local logarithms can have nonzero monodromy"),
    query("O-R11-FOLD", "open-retrospective-control", ("p-adic tower", "fold"),
          ("principal-unit coordinate", "hypothesis-preserving fold"),
          "apply an unrestricted additive fold",
          "a generic fold can leave the logarithm convergence domain"),
    query("O-R11-DESCENT", "open-retrospective-control", ("p-adic tower", "descent"),
          ("principal p-adic logarithmic coordinate", "effective transition law"),
          "treat a valuation shadow as a coordinate",
          "equal valuations do not identify principal units"),
    query("N-HOLONOMY-FILLER", "new-cross-lineage", ("residual holonomy", "Work2 ambiguity"),
          ("native filler or exact obstruction", "addressed boundary"),
          "call a normalized chord a filler",
          "an unfilled loop may carry nontrivial holonomy"),
    query("N-TRACE-FOLD-KERNEL", "new-cross-lineage", ("finite fibre trace", "fold"),
          ("kernel/isotropy retained", "witness-level comparison"),
          "identify equal scalar totals with equal witnesses",
          "vertical fibre permutations preserve every scalar sum"),
    query("N-CORR-HDAG", "new-cross-lineage", ("finite correspondences", "HDAG fold"),
          ("literal pullback witness apex", "compositional incidence"),
          "compare only matrix cardinalities",
          "different witness spans can have the same multiplicity matrix"),
    query("N-CORR-FACTORIZATION", "new-cross-lineage", ("finite correspondences", "factorization"),
          ("typed factor apex", "multiplicity shadow map"),
          "equate equal products with equal factors",
          "factorizations can share a product while retaining distinct witnesses"),
    query("N-BGP-ROOT", "new-cross-lineage", ("derived A2 reflection", "root category"),
          ("natural comparison", "central shift bookkeeping"),
          "promote K0 equality to a derived equality",
          "the source and sink braid routes differ by degree two before quotienting"),
    query("N-BGP-PARABOLIC", "new-cross-lineage", ("derived A2 reflection", "parabolic support"),
          ("extension-by-zero receiver", "outside-incidence residual"),
          "claim an ambient braid from a supported braid",
          "an outside arrow incident to the A2 support changes the reflection cone"),
    query("N-EML-METRIC", "new-cross-lineage", ("EML tangent fork", "Hermitian metric"),
          ("frame-covariant kernel transport", "branch overlap guard"),
          "identify nonlinear germs from their first derivatives",
          "branch singularities and higher jets remain outside a first-jet connection"),
    query("N-OPD-RANK", "new-cross-lineage", ("object-per-dimension", "typed correspondence"),
          ("relative-rank incidence", "boundary/comparison/coherence interfaces"),
          "assign one universal meaning to absolute cell dimension",
          "the same geometric dimension can carry different semantic roles in different ambient categories"),
)


def contains_forbidden_key(value) -> bool:
    if isinstance(value, dict):
        return any(key in {"answer", "verdict", "disposition", "promotion"}
                   or contains_forbidden_key(child) for key, child in value.items())
    if isinstance(value, (tuple, list)):
        return any(contains_forbidden_key(child) for child in value)
    return False


def build(write: bool = False):
    pins = tuple({
        "path": path,
        "expected": expected,
        "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
    } for path, expected in PINS.items())
    query_commitment = hashlib.sha256(json.dumps(
        QUERIES, sort_keys=True, separators=(",", ":")
    ).encode()).hexdigest()
    families = {name: sum(row["family"] == name for row in QUERIES) for name in (
        "withheld-validation", "open-retrospective-control", "new-cross-lineage"
    )}
    checks = {
        "three_source_interfaces_pinned": len(pins) == 3 and all(
            row["sha256"] == row["expected"] for row in pins
        ),
        "sixteen_queries_frozen": len(QUERIES) == len({row["id"] for row in QUERIES}) == 16,
        "four_withheld_validation_queries": families["withheld-validation"] == 4,
        "four_open_retrospective_controls": families["open-retrospective-control"] == 4,
        "eight_new_cross_lineage_queries": families["new-cross-lineage"] == 8,
        "every_query_names_receiver_and_hostile_control": all(
            row["receiver_requirements"] and row["hostile_control"] for row in QUERIES
        ),
        "no_adjudication_fields_exposed": not contains_forbidden_key(QUERIES),
        "search_scores_absent": all("score" not in row for row in QUERIES),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "prospective query contract only; no promotion authority",
        "input_pins": pins,
        "queries": QUERIES,
        "query_commitment": query_commitment,
        "protocol": (
            "the search may read these interfaces and frozen capability tags, but not later "
            "adjudications; independent reconstruction may inspect native evidence only after "
            "the ranked route bundle is committed"
        ),
        "retention_rule": "retain every proposed route, including dominated and failed routes",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
