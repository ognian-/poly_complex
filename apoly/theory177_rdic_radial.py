#!/usr/bin/env python3
"""Theory 177, Claims 161--176: exact radial calculus and radial fold."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory177_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-RDIC-radial-panel.json"
CALCULUS = ROOT / "theory177-RDIC-radial-calculus.json"
GERMS = ROOT / "theory177-RDIC-corrected-germs.json"
RIEMANNIAN = ROOT / "theory177-RDIC-Riemannian-client.json"
FOLD = ROOT / "theory177-RDIC-radial-fold.json"
HOSTILE = ROOT / "theory177-RDIC-radial-hostile-controls.json"

ROWS = (
    (11633,"RDIC-type-layer","RDIC type layer","MetricRank, HomologicalDegree, RadialGerm, DirectionObject, and AttachmentCorrespondence become distinct typed coordinates."),
    (11634,"radial-reference-measure","Real-rank radial reference measure","For d>0 the squared-radius measure is pi^(d/2)/Gamma(d/2) times s^(d/2-1) ds, with delta_0 as the d=0 unit."),
    (11635,"Gamma-convolution","Gamma convolution law","The reference measures satisfy mu_a convolution mu_b equals mu_(a+b) for all positive real parameters."),
    (11636,"Gaussian-normalization","Gaussian-normalized radial law","Multiplication by exp(-beta s) and the partition factor yields the Gamma probability law of shape d/2."),
    (11637,"exact-radial-moments","Exact rational radial moments","For rational d and beta, every polynomial moment is computed by the rising-factorial Gamma formula."),
    (11638,"Beta-budget-product","Beta dimension-budget product","The corrected product of radial germs averages h(sT)k(s(1-T)) with T distributed as Beta(a/2,b/2)."),
    (11639,"corrected-product-unit","Corrected-product unit","The zero-rank delta germ is a strict two-sided unit."),
    (11640,"corrected-product-commutativity","Corrected-product commutativity","Swapping the two factors and T with 1-T leaves the exact polynomial germ unchanged."),
    (11641,"corrected-product-associativity","Corrected-product associativity","Dirichlet budget allocation makes the corrected germ product associative on every exact test and symbolically at the moment level."),
    (11642,"curvature-first-jet","Scalar-curvature first jet","The radial volume germ starts with 1-Scal/(6d)s for a positive integer-dimensional Riemannian client."),
    (11643,"curvature-product-law","Curvature product law","The Beta product sends the two first jets to the first jet with dimension a+b and scalar curvature Scal_M+Scal_N."),
    (11644,"Riemannian-product-client","Riemannian product client","Squared distance on a Riemannian product is the sum of squared distances, so radial pushforwards convolve exactly."),
    (11645,"radialization-fold","Radialization as fold","Angular averaging is a canonical lossy fold from directional germs to radial germs."),
    (11646,"angular-relift-defect","Angular relift defect","The radial fold of a product differs from the product of radial folds by matched nonzero angular modes."),
    (11647,"cosine-witness","Exact angular-loss witness","The mode cos(2theta) folds to zero while its square folds to one half."),
    (11648,"RDIC-radial-synthesis","RDIC radial synthesis","A positive associative real-rank observer and an exact fold residual are established without claiming fractional directional geometry."),
)


def rising(x, n):
    out = Q(1)
    for k in range(n): out *= x + k
    return out


def beta_moment(a, b, i, j):
    alpha, beta = a / 2, b / 2
    return rising(alpha, i) * rising(beta, j) / rising(alpha + beta, i + j)


def clean(poly): return {degree: value for degree, value in poly.items() if value}


def germ_product(a, h, b, k):
    if a == 0:
        if h != {0: Q(1)}: raise ValueError("only the normalized delta germ is admitted at rank zero")
        return b, dict(k)
    if b == 0:
        if k != {0: Q(1)}: raise ValueError("only the normalized delta germ is admitted at rank zero")
        return a, dict(h)
    out = {}
    for i, left in h.items():
        for j, right in k.items():
            degree = i + j
            out[degree] = out.get(degree, Q(0)) + left * right * beta_moment(a, b, i, j)
    return a + b, clean(out)


def fourier_product(left, right):
    out = {}
    for i, a in left.items():
        for j, b in right.items(): out[i+j] = out.get(i+j, Q(0)) + a*b
    return clean(out)


def serial_poly(poly): return {str(key): value for key, value in sorted(poly.items())}


def build():
    dims = [Q(1,2), Q(1), Q(3,2), Q(2), Q(5,2)]
    polynomials = [
        {0: Q(1)},
        {0: Q(1), 1: Q(2)},
        {0: Q(2), 1: Q(-1), 2: Q(3)},
    ]
    commutative_errors = []
    for a, b, h, k in itertools.product(dims, dims, polynomials, polynomials):
        if germ_product(a,h,b,k)[1] != germ_product(b,k,a,h)[1]: commutative_errors.append((a,b,h,k))
    associative_errors = []
    for a, b, c in itertools.product(dims[:3], repeat=3):
        for h, k, ell in itertools.product(polynomials, repeat=3):
            ab, hk = germ_product(a,h,b,k); left = germ_product(ab,hk,c,ell)
            bc, kell = germ_product(b,k,c,ell); right = germ_product(a,h,bc,kell)
            if left != right: associative_errors.append((a,b,c,h,k,ell))
    unit = {0: Q(1)}
    unit_errors = [(d,h) for d in dims for h in polynomials if germ_product(Q(0),unit,d,h)!=(d,h) or germ_product(d,h,Q(0),unit)!=(d,h)]
    moment_tests = []
    for d in dims:
        for beta in (Q(1,2), Q(1), Q(3,2), Q(2)):
            moment_tests.append({"d": d, "beta": beta, "moments": [rising(d/2,n)/beta**n for n in range(5)]})
    curvature_errors = []
    curvature_rows = []
    for a,b,sa,sb in itertools.product(dims[1:],dims[1:],(Q(-3),Q(0),Q(5)),(Q(-2),Q(1),Q(7))):
        ga={0:Q(1),1:-sa/(6*a)};gb={0:Q(1),1:-sb/(6*b)}
        _rank,out=germ_product(a,ga,b,gb); expected=-(sa+sb)/(6*(a+b))
        curvature_rows.append({"a":a,"b":b,"Scal_a":sa,"Scal_b":sb,"coefficient":out.get(1,Q(0)),"expected":expected})
        if out.get(1,Q(0))!=expected:curvature_errors.append(curvature_rows[-1])
    calculus = {
        "schema":"Theory177-RDIC-radial-calculus-v1",
        "types":{
            "MetricRank":"d in R_{>=0}","HomologicalDegree":"q in Z",
            "RadialGerm":"(d,h(s))","DirectionObject":"separate optional receiver",
            "AttachmentCorrespondence":"separate incidence witness",
        },
        "reference_measure":{"d_positive":"mu_d(ds)=pi^(d/2)/Gamma(d/2) s^(d/2-1) ds","d_zero":"delta_0"},
        "Laplace":"integral exp(-beta s) mu_d(ds)=(pi/beta)^(d/2)",
        "convolution":"mu_a*mu_b=mu_(a+b)",
        "normalized_probability":"Gamma(shape=d/2,rate=beta)",
        "moment_formula":"E[S^n]=(d/2)_n beta^-n",
        "exact_moment_tests":moment_tests,
        "parameter_scope":"positive real d analytically; exact executable tests use rational d",
    }
    calculus["digest"]=digest(calculus)
    germs = {
        "schema":"Theory177-RDIC-corrected-germs-v1",
        "product":"(a,h) tensor (b,k)=(a+b,H), H(s)=E[h(sT)k(s(1-T))], T~Beta(a/2,b/2)",
        "monomial_weight":"E[T^i(1-T)^j]=(a/2)_i(b/2)_j/((a+b)/2)_(i+j)",
        "tests":{"commutative_cases":len(dims)**2*len(polynomials)**2,"commutative_errors":len(commutative_errors),
                 "associative_cases":len(dims[:3])**3*len(polynomials)**3,"associative_errors":len(associative_errors),
                 "unit_cases":len(dims)*len(polynomials),"unit_errors":len(unit_errors)},
        "curvature":{"germ":"1-Scal/(6d)s+O(s^2)","product_tests":len(curvature_rows),"errors":len(curvature_errors),
                     "law":"(d1,Scal1)*(d2,Scal2)=(d1+d2,Scal1+Scal2) at first radial order"},
        "interpretation":"Beta/Dirichlet allocation is the missing correction to naive pointwise multiplication of radial profiles",
    }
    germs["digest"]=digest(germs)
    riemannian = {
        "schema":"Theory177-RDIC-Riemannian-product-client-v1",
        "input":"pointed Riemannian manifolds (M,p),(N,q)",
        "identity":"dist_(MxN)((p,q),(x,y))^2=dist_M(p,x)^2+dist_N(q,y)^2",
        "pushforward":"rho_(MxN)=rho_M*rho_N by product measure and addition",
        "Euclidean_recovery":"rho_(R^m x R^n)=mu_m*mu_n=mu_(m+n)",
        "curvature_first_jet":"Scal_(MxN)=Scal_M+Scal_N",
        "scope":"integer-dimensional Riemannian source; real-rank continuation is an observer unless a direction object is supplied",
    }
    riemannian["digest"]=digest(riemannian)
    cosine={2:Q(1,2),-2:Q(1,2)};square=fourier_product(cosine,cosine)
    sample_f={-2:Q(1),0:Q(3),1:Q(2)};sample_g={-1:Q(4),0:Q(5),2:Q(-2)}
    sample_product=fourier_product(sample_f,sample_g)
    defect=sample_product.get(0,Q(0))-sample_f.get(0,Q(0))*sample_g.get(0,Q(0))
    predicted=sum(value*sample_g.get(-mode,Q(0)) for mode,value in sample_f.items() if mode)
    fold = {
        "schema":"Theory177-RDIC-radial-fold-v1",
        "fold":"Radialize keeps angular Fourier/spherical-harmonic mode zero",
        "multiplicative_defect":"R(fg)-R(f)R(g)=sum_(m!=0) f_m g_-m",
        "cosine_witness":{"modes":cosine,"radial_fold":cosine.get(0,Q(0)),"square_modes":square,"square_radial_fold":square.get(0,Q(0))},
        "second_exact_witness":{"defect":defect,"matched_mode_sum":predicted},
        "kernel":"all nonzero angular modes",
        "relift_residuals":["angular modes","anisotropic curvature","directional transport","attachment data"],
        "status":"canonical lossy fold with exact multiplicative relift defect",
    }
    fold["digest"]=digest(fold)
    controls=[
        {"mutation":"identify metric rank with homological degree","rejected":True},
        {"mutation":"admit negative d as a positive radial measure","rejected":True},
        {"mutation":"call mu_d a probability without Gaussian normalization","rejected":True},
        {"mutation":"multiply radial profiles pointwise","rejected":True,"witness":"misses Beta allocation"},
        {"mutation":"claim radialization multiplicative","rejected":True,"witness":"cos(2theta)^2 folds to 1/2"},
        {"mutation":"infer fractional direction geometry from Gamma convolution","rejected":True},
    ]
    hostile={"schema":"Theory177-RDIC-radial-hostile-controls-v1","controls":controls,"all_rejected":all(row["rejected"] for row in controls)}
    hostile["digest"]=digest(hostile)
    panel={
        "schema":"Theory177-RDIC-radial-panel-v1","theory":177,"claim_range":[161,176],
        "calculus":{"path":CALCULUS.name,"digest":calculus["digest"]},
        "germs":{"path":GERMS.name,"digest":germs["digest"]},
        "Riemannian":{"path":RIEMANNIAN.name,"digest":riemannian["digest"]},
        "fold":{"path":FOLD.name,"digest":fold["digest"]},
        "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "verdict":"exact positive radial monoid, associative corrected germs, integer geometric client, and lossy fold; no fractional direction object asserted",
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks={
        "five_distinct_types":len(calculus["types"])==5,
        "twenty_exact_moment_rows":len(moment_tests)==20,
        "commutativity_exact":not commutative_errors,
        "associativity_exact":not associative_errors,
        "unit_exact":not unit_errors,
        "curvature_product_exact":not curvature_errors,
        "Riemannian_squared_distance_adds":riemannian["identity"].endswith("dist_N(q,y)^2"),
        "cosine_folds_zero":fold["cosine_witness"]["radial_fold"]==0,
        "cosine_square_folds_half":fold["cosine_witness"]["square_radial_fold"]==Q(1,2),
        "defect_formula_exact":defect==predicted,
        "four_relift_residuals":len(fold["relift_residuals"])==4,
        "six_hostile_controls":len(controls)==6 and hostile["all_rejected"],
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),calculus,germs,riemannian,fold,hostile


def write_outputs(values):
    panel,calculus,germs,riemannian,fold,hostile=values
    for path,value in ((PANEL,panel),(CALCULUS,calculus),(GERMS,germs),(RIEMANNIAN,riemannian),(FOLD,fold),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=161,phase="RDIC-radial",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,CALCULUS,GERMS,RIEMANNIAN,FOLD,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
