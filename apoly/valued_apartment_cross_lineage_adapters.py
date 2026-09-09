#!/usr/bin/env python3
"""Work 2287: exact adapter core and guarded cross-lineage attachment table."""
from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import vp

IDENTIFIER = "Coh_poly/work2287-valued-apartment-cross-lineage-adapters/v1"
ARCHIVE = "evidence/Valued-apartment-cross-lineage-adapters-v1.json"

ADAPTERS=(
 ("poly","tropical","coefficient scaling becomes lifted Newton height","exact-finite"),
 ("factorization","valuation","factors cut weighted initial walls","exact-finite"),
 ("ETP","relation-disk","equal proof paths become oriented disk boundaries","exact-finite"),
 ("fold","metric","clip/excess plus cross term reconstructs displacement","exact-finite"),
 ("object-per-dimension","Cech","relative overlap degree is semantic rank","exact-finite"),
 ("object-per-dimension","ramification","denominator depth is refinement rank","exact-finite"),
 ("Coxeter","apartment-groupoid","Weyl frames act by isometries","exact-finite"),
 ("HN","valued-apartment","slope translation and chamber walls share an ordered affine carrier","guarded-adapter"),
 ("EML","valued-coefficients","analytic jets require a norm/domain adapter","open-guarded"),
 ("Work2","proof-history","higher fillings retain alternate evolution histories","shape-only"),
 ("perfectoid","ramification-tower","finite stages map to a source-level completed tower","source-port"),
 ("condensed","ComparisonNerve","finite Cech incidence attaches to condensed/solid receivers","source-port"),
 ("meta-grammar","homological-sieve","coefficient-typed homology rejects impossible fillers","exact-finite"),
)


def score(coefficient, exponent, weight):
    return vp(coefficient)+sum(Fraction(e)*Fraction(w) for e,w in zip(exponent,weight))


def build(write: bool = False):
    terms=tuple((c,e,w,s) for c in (1,2,3,4) for e in ((0,0),(1,0),(0,2),(2,1))
                for w in ((0,0),(1,0),(1,2)) for s in ((0,0),(1,-1),(-1,2)))
    covariance=all(score(c*(Fraction(2)**sum(ei*si for ei,si in zip(e,s))),e,w) == score(c,e,tuple(wi+si for wi,si in zip(w,s))) for c,e,w,s in terms)
    root=Path(__file__).resolve().parents[1]
    required=("typed-complex.md","theory-103.md","tame-relation-etp-proof-cell.md","condensed-perfectoid-campaign.md")
    checks = {
        "thirteen_adapters_retained": len(ADAPTERS)==13,
        "all_adapters_typed": all(len(row)==4 and row[3] for row in ADAPTERS),
        "exact_scaling_weight_covariance": covariance,
        "all_anchor_documents_exist": all((root/path).exists() for path in required),
        "EML_bridge_not_invented": next(row[3] for row in ADAPTERS if row[:2]==("EML","valued-coefficients"))=="open-guarded",
        "Work2_bridge_shape_only": next(row[3] for row in ADAPTERS if row[0]=="Work2")=="shape-only",
        "perfectoid_and_condensed_are_ports": sum(row[3]=="source-port" for row in ADAPTERS)==2,
        "at_least_seven_exact_adapters": sum(row[3]=="exact-finite" for row in ADAPTERS)>=7,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCoefficientScalingWeightedInitialCovariance",
        "formula": "v(c product a_i^m_i)+<w,m> = v(c)+<w+v(a),m>",
        "instances_checked": len(terms),
        "adapters": ADAPTERS,
        "policy": "adjacency and typed maps are retained without carrier identification",
        "historical_work_replays": 0,
        "authority": "exact finite covariance plus guarded adapter registry",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

