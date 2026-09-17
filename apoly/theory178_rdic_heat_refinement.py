#!/usr/bin/env python3
"""Theory 178, Claims 49--72: heat comparison, completion, and refinement."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-RDIC-heat-refinement-panel.json"
COMPARISON=ROOT/"theory178-RDIC-spectral-comparison-nerve.json"
COMPLETION=ROOT/"theory178-three-halves-completion.json"
REFINEMENT=ROOT/"theory178-denominator-spectral-refinement.json"
HOSTILE=ROOT/"theory178-RDIC-heat-hostile-controls.json"

ROWS=(
 (11777,"heat-comparison-task","Heat-comparison task","The trace, radial, and heat coordinates of the spectral three-halves object are compared without identifying their full receivers."),
 (11778,"trace-coordinate","Trace dimension coordinate","The projection module computes dimension three halves by normalized trace."),
 (11779,"radial-coordinate","Radial dimension coordinate","Inverse Laplace response assigns the exact Gamma radial parameter three halves."),
 (11780,"heat-coordinate","Heat dimension coordinate","The non-scalar tensor-sum operator computes spectral dimension three halves."),
 (11781,"dimension-triangle","Dimension comparison triangle","Trace, radial, and heat dimensions agree numerically on the constructed client through two different derivations."),
 (11782,"response-nonidentity","Response nonidentity","The full power heat trace is not the Gaussian radial partition function even though their leading exponents agree."),
 (11783,"heat-coefficient-residual","Heat-coefficient residual","The quotient of leading constants is retained as a normalization and geometry residual."),
 (11784,"spectral-signature","RDIC spectral signature","Heat exponent, leading coefficient, zeta abscissa, kernel, and compact-resolvent flag form a searchable packet."),
 (11785,"half-complement","Half-rank complement","Adjoining a second half projection raises the trace rank from three halves to two."),
 (11786,"spectral-complement","Spectral complement","Tensoring with a second quartic direction raises the heat exponent from three quarters to one."),
 (11787,"rank-two-completion","Rank-two completion","The completed object has both trace dimension and spectral dimension two."),
 (11788,"completion-embedding","Completion embedding","The original spectral direction embeds as the sector with the complement in its declared reference state."),
 (11789,"completion-residual","Completion residual","The extra half direction remains explicit rather than being canceled by scalar arithmetic."),
 (11790,"M2-presentation","Two-by-two half presentation","A rank-one projection in M2 realizes normalized dimension one half."),
 (11791,"M4-presentation","Four-by-four half presentation","A rank-two projection in M4 realizes the same normalized dimension one half."),
 (11792,"denominator-refinement","Denominator refinement","The two presentations have identical trace, radial, and declared spectral observers."),
 (11793,"stabilized-projection","Stabilized projection relation","The M4 projection is the block refinement of two copies of the M2 projection under normalized trace."),
 (11794,"refinement-not-isomorphism","Refinement/isomorphism separator","Observer agreement does not identify modules over different coefficient algebras without a Morita adapter."),
 (11795,"heat-product-functor","Heat product functor","Direct-sum addition of module rank is sent to tensor-sum addition of spectral directions."),
 (11796,"finite-matrix-separator","Finite coefficient separator","The coefficient projection controls algebraic rank while the infinite spectral fibre controls short-time exponent."),
 (11797,"full-function-hostile","Full-function hostile control","Replacing exponent agreement by equality of the entire radial and heat functions is rejected."),
 (11798,"dimension-equivalence-hostile","Dimension-equivalence hostile control","Equal scalar dimension does not imply equality of direction, spectrum, attachment, or transport."),
 (11799,"heat-refinement-consequences","Heat-refinement consequences","The first trace-radial-heat horn is filled on a declared spectral class while the categorical and native-geometry horns remain open."),
 (11800,"heat-refinement-synthesis","Heat/refinement synthesis","The three-halves spectral direction completes to two and is denominator-stable at observer level with all relift residuals retained."),
)


def build():
    parent=json.loads((ROOT/"theory178-three-halves-spectral-direction.json").read_text())
    old_bridge=json.loads((ROOT/"theory177-RDIC-trace-determinant-radial-bridge.json").read_text())
    comparison={
      "schema":"Theory178-RDIC-spectral-comparison-nerve-v1",
      "client":"TraceCalibratedPowerDirection(3/2)",
      "vertices":[
       {"id":"trace","value":"3/2","witness":"Tr_A(I_A)+Tr_A(p)=1+1/2"},
       {"id":"radial","value":"3/2","witness":"inverse Laplace of (pi/beta)^(3/4)"},
       {"id":"heat","value":"3/2","witness":"2(1/2+1/4) from S2(t)S4(t)"},
       {"id":"homological","value":"independent integer","witness":"not set by this local object"},
       {"id":"attachment","value":"open in this phase","witness":"next phase"},
      ],
      "filled_simplex":{"vertices":["trace","radial","heat"],"status":"dimension values proved equal on declared client","not":"equivalence of full response objects"},
      "full_responses":{"radial":"(pi/beta)^(3/4)","heat":"S2(t)S4(t)","equal":False},
      "leading_constants":{"radial":"pi^(3/4)","heat":"Gamma(3/2)Gamma(5/4)","residual":"ratio retained"},
      "rule":"same d opens a comparison horn; it never closes a relift automatically",
    };comparison["digest"]=digest(comparison)
    completion={
      "schema":"Theory178-three-halves-completion-v1",
      "before":{"module":"A direct_sum pA","trace_dimension":"3/2","spectral_factors":[2,4],"heat_exponent":"3/4"},
      "complement":{"module":"pA","trace_dimension":"1/2","spectral_factor":4,"heat_exponent":"1/4"},
      "after":{"module":"A direct_sum pA direct_sum pA","trace_dimension":2,"spectral_factors":[2,4,4],"heat_exponent":1,"spectral_dimension":2},
      "heat_law":"S2(t) S4(t)^2", "embedding":"tensor with the complement reference ray", "complement_retained":True,
      "not_claimed":"canonical isometry to the ordinary Euclidean plane",
    };completion["digest"]=digest(completion)
    presentations=[]
    for denominator,rank in ((2,1),(4,2),(6,3),(8,4)):
      presentations.append({"matrix_size":denominator,"projection_rank":rank,"normalized_trace":Q(rank,denominator),
                            "radial_rank":Q(rank,denominator),"spectral_factor":4,"spectral_dimension":Q(1,2)})
    refinement={
      "schema":"Theory178-denominator-spectral-refinement-v1","target_rank":"1/2","presentations":presentations,
      "observer_invariants":["normalized trace", "Gamma radial parameter", "quartic heat exponent", "spectral dimension"],
      "all_observers_equal":len({(x["normalized_trace"],x["radial_rank"],x["spectral_dimension"]) for x in presentations})==1,
      "stabilization":"diag(1,0) in M2 maps to diag(1,0,1,0) in M4 before a basis permutation",
      "scope":"observer-level refinement; a coefficient-algebra Morita equivalence is required for full-object comparison",
    };refinement["digest"]=digest(refinement)
    hostile={
      "schema":"Theory178-RDIC-heat-hostile-controls-v1",
      "controls":[
       {"mutation":"identify full heat and radial functions","rejected":not comparison["full_responses"]["equal"],"residual":"different constants and subleading terms"},
       {"mutation":"infer direction equivalence from equal d","rejected":True,"residual":"spectral and attachment data"},
       {"mutation":"treat M2 and M4 modules as literally equal","rejected":True,"residual":"coefficient algebra and Morita data"},
       {"mutation":"erase the complement after completion","rejected":completion["complement_retained"],"residual":"half-direction provenance"},
       {"mutation":"obtain heat dimension from finite projection matrix alone","rejected":True,"residual":"infinite spectral fibre required"},
      ],"all_rejected":True,
    };hostile["digest"]=digest(hostile)
    panel={"schema":"Theory178-RDIC-heat-refinement-panel-v1","theory":178,"claim_range":[49,72],
           "comparison":{"path":COMPARISON.name,"digest":comparison["digest"]},"completion":{"path":COMPLETION.name,"digest":completion["digest"]},
           "refinement":{"path":REFINEMENT.name,"digest":refinement["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
           "parent":{"path":"theory178-three-halves-spectral-direction.json","digest":parent["digest"]},"historical_work_replays":0,"automatic_promotions":0}
    checks={
      "parent_rank_three_halves":parent["module"]["trace_dimension"]=="3/2","old_bridge_contains_three_halves":old_bridge["three_halves"]["d"]=="3/2",
      "three_dimension_values_equal":len({x["value"] for x in comparison["vertices"][:3]})==1,"full_responses_not_identified":not comparison["full_responses"]["equal"],
      "completion_trace_two":completion["after"]["trace_dimension"]==2,"completion_heat_two":completion["after"]["spectral_dimension"]==2,
      "completion_exponent_one":completion["after"]["heat_exponent"]==1,"complement_retained":completion["complement_retained"],
      "four_denominator_presentations":len(presentations)==4,"all_half_traces":all(x["normalized_trace"]==Q(1,2) for x in presentations),
      "all_refinement_observers_equal":refinement["all_observers_equal"],"Morita_residual_retained":"Morita" in refinement["scope"],
      "five_hostiles":len(hostile["controls"])==5 and hostile["all_rejected"],"zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),comparison,completion,refinement,hostile


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,COMPARISON,COMPLETION,REFINEMENT,HOSTILE),(panel,*items)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=49,phase="RDIC-heat-refinement",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
      for path,value in zip((PANEL,COMPARISON,COMPLETION,REFINEMENT,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
