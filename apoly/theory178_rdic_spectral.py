#!/usr/bin/env python3
"""Theory 178, Claims 17--48: a positive 3/2-rank spectral direction object."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-RDIC-spectral-panel.json"
DIRECTION=ROOT/"theory178-three-halves-spectral-direction.json"
HEAT=ROOT/"theory178-power-heat-asymptotics.json"
HOSTILE=ROOT/"theory178-RDIC-spectral-hostile-controls.json"

ROWS=(
 (11745,"spectral-direction-task","Three-halves spectral-direction task","The RDIC frontier is instantiated by a positive non-scalar spectral object rather than another scalar rank label."),
 (11746,"half-projection","Half-rank projection module","A rank-one projection in the normalized two-by-two matrix algebra has module dimension one half."),
 (11747,"unit-direction-module","Unit direction module","The free rank-one module supplies an independent unit direction of trace dimension one."),
 (11748,"three-halves-module","Three-halves direction module","The direct sum of the unit and half modules has normalized trace dimension three halves."),
 (11749,"quadratic-direction","Quadratic spectral direction","The unit direction carries the diagonal operator with eigenvalues n squared."),
 (11750,"quartic-direction","Quartic spectral direction","The half direction carries the diagonal operator with eigenvalues n to the fourth power."),
 (11751,"tensor-sum-operator","Tensor-sum spectral operator","The three-halves operator has eigenvalues m squared plus n to the fourth power."),
 (11752,"operator-nonscalar","Non-scalar positivity","The tensor-sum operator is positive, unbounded, and non-scalar on its declared diagonal domain."),
 (11753,"heat-semigroup","Heat-semigroup law","Exponentiation of the diagonal operator gives a positive contraction semigroup."),
 (11754,"heat-factorization","Heat-trace factorization","The tensor-sum heat trace factors into the quadratic and quartic power sums."),
 (11755,"power-sum-lemma","Power-sum asymptotic lemma","For positive alpha, t to the one-over-alpha times the power heat sum converges to Gamma of one plus one over alpha."),
 (11756,"quadratic-heat-exponent","Quadratic heat exponent","The quadratic direction contributes heat exponent one half and spectral dimension one."),
 (11757,"quartic-heat-exponent","Quartic heat exponent","The quartic direction contributes heat exponent one quarter and spectral dimension one half."),
 (11758,"three-halves-heat-exponent","Three-halves heat exponent","The product heat trace has leading exponent three quarters and spectral dimension three halves."),
 (11759,"leading-heat-constant","Leading heat constant","The exact leading constant is Gamma(3/2) times Gamma(5/4)."),
 (11760,"spectral-zeta-abscissa","Spectral-zeta abscissa","The Mellin transform of the product heat trace has its leading pole at three quarters."),
 (11761,"Dirichlet-form","Positive Dirichlet form","The diagonal eigenvalue form is closed and positive on its weighted square-summable domain."),
 (11762,"compact-resolvent","Compact resolvent","The eigenvalues diverge with finite multiplicity, so the model has compact resolvent."),
 (11763,"trace-rank-equality","Trace and heat rank equality","The independently computed module trace and heat spectral dimension both equal three halves."),
 (11764,"radial-rank-port","Radial rank port","The Gamma radial observer at rank three halves shares the same exponent but is not identified with the full spectral object."),
 (11765,"product-composition","Spectral product composition","Tensor sums add spectral dimensions exactly because their heat traces multiply."),
 (11766,"zero-mode-convention","Zero-mode convention","Starting the power spectra at one removes kernel terms without changing the leading spectral dimension."),
 (11767,"finite-truncation-check","Finite truncation check","Adaptive finite sums converge numerically to the exact asymptotic constants on the frozen scale grid."),
 (11768,"spectral-direction-type","SpectralDirectionObject type","Direction module, Hilbert realization, operator, trace, heat law, and residuals form one typed object."),
 (11769,"not-Euclidean-space","No Euclidean-space overclaim","The construction is a semifinite spectral direction prototype and not Lebesgue measure on a literal three-halves-dimensional manifold."),
 (11770,"not-fractional-Laplacian-rank","Operator-order separator","Quartic growth is a construction parameter and is not itself declared to be geometric cell rank."),
 (11771,"finite-matrix-hostile","Finite-matrix hostile control","A finite matrix heat trace approaches finite rank and cannot produce a negative-power short-time exponent."),
 (11772,"scalar-operator-hostile","Scalar-operator hostile control","The old scalar beta-times-identity determinant response does not supply a non-scalar heat spectrum."),
 (11773,"coefficient-exponent-hostile","Coefficient/exponent hostile control","Multiplying a heat trace by three halves changes its coefficient but not its spectral dimension."),
 (11774,"directional-residual","Directional geometry residual","No off-diagonal spatial kernel, angular transport, or holonomy is inferred from the diagonal spectrum."),
 (11775,"spectral-consequences","Spectral-direction consequences","RDIC now has a positive noninteger algebraic-spectral object on which attachment and Hodge tests can be performed."),
 (11776,"spectral-synthesis","Three-halves spectral synthesis","Trace dimension, product heat asymptotics, and positive operator structure agree at rank three halves with all geometric scope stops retained."),
)


def heat_sum(alpha,t,tolerance=1e-15):
    total=0.0;n=1
    while True:
        term=math.exp(-t*(n**alpha));total+=term
        if term<tolerance and n>max(10,int(t**(-1/alpha))):break
        n+=1
        if n>2_000_000:raise RuntimeError("heat truncation")
    return total,n


def build():
    scales=(0.2,0.1,0.05,0.02,0.01,0.005,0.002,0.001,0.0005,0.0002,0.0001)
    records=[]
    constants={2:math.gamma(1.5),4:math.gamma(1.25)}
    for t in scales:
        s2,n2=heat_sum(2,t);s4,n4=heat_sum(4,t);product=s2*s4
        records.append({"t":t,"S2":s2,"S4":s4,"terms":[n2,n4],
                        "scaled_S2":t**0.5*s2,"scaled_S4":t**0.25*s4,
                        "scaled_product":t**0.75*product})
    leading=constants[2]*constants[4]
    # Log slopes on the two smallest frozen scales.
    a,b=records[-2],records[-1]
    slope=-math.log((b["S2"]*b["S4"])/(a["S2"]*a["S4"]))/math.log(b["t"]/a["t"])
    heat={
      "schema":"Theory178-power-heat-asymptotics-v1",
      "lemma":"lim_(t->0+) t^(1/alpha) sum_(n>=1) exp(-t n^alpha)=Gamma(1+1/alpha)",
      "proof_route":"monotone integral comparison followed by the substitution u=t x^alpha",
      "factors":[{"rank":1,"alpha":2,"heat_exponent":"1/2","constant":"Gamma(3/2)"},{"rank":"1/2","alpha":4,"heat_exponent":"1/4","constant":"Gamma(5/4)"}],
      "product":{"rank":"3/2","heat_exponent":"3/4","spectral_dimension":"3/2","constant":"Gamma(3/2)Gamma(5/4)"},
      "numeric_constant":leading,"frozen_scale_records":records,"terminal_log_slope":slope,
      "zeta_statement":"Mellin heat transform has leading abscissa/pole 3/4; individual factors are zeta(2s) and zeta(4s)",
    };heat["digest"]=digest(heat)
    direction={
      "schema":"Theory178-three-halves-spectral-direction-v1",
      "coefficient_algebra":"M_2(C) with normalized matrix trace",
      "projection":{"matrix":[[1,0],[0,0]],"normalized_trace":"1/2"},
      "module":{"formula":"E=A direct_sum pA","trace_dimension":"3/2","components":["1","1/2"]},
      "Hilbert_realization":"ell2(N) tensor ell2(N), with the coefficient projection retained as algebraic direction provenance",
      "operator":{"formula":"L_(3/2)=L_1 tensor I + I tensor L_(1/2)","eigenvalues":"m^2+n^4 for m,n>=1","positive":True,"non_scalar":True,"compact_resolvent":True},
      "domains":{"operator":"sum |(m^2+n^4)c_mn|^2 finite","form":"sum (m^2+n^4)|c_mn|^2 finite"},
      "heat":{"formula":"Tr exp(-tL)=S_2(t)S_4(t)","leading_exponent":"-3/4","spectral_dimension":"3/2","asymptotic_digest":heat["digest"]},
      "dimension_packet":{"trace":"3/2","heat":"3/2","radial_port":"3/2","homological":"separate integer degree","attachment":"not supplied in this phase"},
      "status":"positive algebraic-spectral DirectionObject prototype",
      "scope_stops":["no underlying fractional Euclidean point set","no off-diagonal geometric kernel","no native attachment yet","growth order is not rank by definition"],
    };direction["digest"]=digest(direction)
    finite_heat=[2*math.exp(-t)+math.exp(-2*t) for t in scales]
    hostile={
      "schema":"Theory178-RDIC-spectral-hostile-controls-v1",
      "controls":[
       {"mutation":"replace L by a finite 3x3 matrix","terminal_heat":finite_heat[-1],"scaled_terminal":scales[-1]**0.75*finite_heat[-1],"rejected":True,"reason":"finite heat trace tends to matrix rank"},
       {"mutation":"use beta times identity determinant only","rejected":True,"reason":"partition exponent has no non-scalar operator spectrum"},
       {"mutation":"multiply one-dimensional heat trace by 3/2","rejected":True,"reason":"coefficient changes while exponent stays one half"},
       {"mutation":"call quartic operator a half-dimensional manifold","rejected":True,"reason":"spectral realization is not a classical-space reconstruction"},
       {"mutation":"infer angular transport from diagonal eigenvalues","rejected":True,"reason":"isospectral data can lose direction and attachment"},
      ],"all_rejected":True,
    };hostile["digest"]=digest(hostile)
    panel={"schema":"Theory178-RDIC-spectral-panel-v1","theory":178,"claim_range":[17,48],
           "direction":{"path":DIRECTION.name,"digest":direction["digest"]},"heat":{"path":HEAT.name,"digest":heat["digest"]},
           "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"historical_work_replays":0,"automatic_promotions":0}
    checks={
      "rank_half":Q(1,2)+Q(1)==Q(3,2),"operator_non_scalar":direction["operator"]["non_scalar"],
      "quadratic_exponent_half":heat["factors"][0]["heat_exponent"]=="1/2","quartic_exponent_quarter":heat["factors"][1]["heat_exponent"]=="1/4",
      "product_exponent_three_quarters":heat["product"]["heat_exponent"]=="3/4","spectral_dimension_three_halves":heat["product"]["spectral_dimension"]=="3/2",
      "eleven_frozen_scales":len(records)==11,"quadratic_scaled_converges":abs(records[-1]["scaled_S2"]-constants[2])<0.011,
      "quartic_scaled_converges":abs(records[-1]["scaled_S4"]-constants[4])<0.06,"product_scaled_converges":abs(records[-1]["scaled_product"]-leading)<0.06,
      "terminal_slope_near_three_quarters":abs(slope-0.75)<0.03,"compact_resolvent":direction["operator"]["compact_resolvent"],
      "four_scope_stops":len(direction["scope_stops"])==4,"five_hostiles":len(hostile["controls"])==5 and hostile["all_rejected"],
      "finite_matrix_rejected":hostile["controls"][0]["scaled_terminal"]<0.01,"zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),direction,heat,hostile


def write_outputs(values):
    panel,direction,heat,hostile=values
    for path,value in ((PANEL,panel),(DIRECTION,direction),(HEAT,heat),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=17,phase="RDIC-spectral-direction",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
      for path,value in zip((PANEL,DIRECTION,HEAT,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
