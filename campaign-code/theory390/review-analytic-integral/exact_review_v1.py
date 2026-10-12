"""Independent receipt checks for changed Theory390 claims; no authority writes."""
import json, gzip, itertools, runpy, sys, os
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector, ceil, floor, PolynomialRing, GF
ROOT=Path(__file__).resolve().parents[3]; os.chdir(ROOT); D=ROOT/'campaign-code/theory390/review-analytic-integral'
I=ROOT/'campaign-code/theory390/integral-history'
def read(p):
    return json.load(gzip.open(p,'rt')) if str(p).endswith('.gz') else json.load(open(p))
out={}
# Reconstruct original incidence/period matrices, not the submitted dual solver.
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
M=runpy.run_path(str(ROOT/'campaign-code/theory373/integral-history/work2_generic_v1.py'))
cycles=M['cycles']; A=matrix(QQ,[[c.get(i,0) for i in range(324)] for c in cycles])
p=read(I/'work2-primary-t14-v1.json.gz'); R=QQ(p['feasible_radius']); w=vector(QQ,p['weights']); periods=vector(QQ,p['periods'])
norms=[sum(abs(A[j,i])*w[i] for i in range(324)) for j in range(85)]
boxes=[list(range(ceil(periods[j]-R*norms[j]),floor(periods[j]+R*norms[j])+1)) for j in range(85)]
assert boxes==p['integer_boxes']
rels=A.left_kernel_matrix(); assert rels*periods==0
poss={tuple(n) for n in itertools.product(*boxes) if rels*vector(QQ,n)==0}
saved={tuple(z['integer_periods']) for z in p['solved_sectors']}
assert poss==saved and len(saved)==162
for z in p['solved_sectors']:
    v=vector(QQ,324); d=vector(QQ,z['dual']); r=QQ(z['radius']); rhs=periods-vector(QQ,z['integer_periods'])
    for i,q in z['primal']: v[i]=QQ(q)
    assert A*v==rhs and max(abs(v[i])/w[i] for i in range(324))==r
    cycle=A.transpose()*d
    assert sum(abs(cycle[i])*w[i] for i in range(324))==1 and d*rhs==r
assert min(QQ(z['radius']) for z in p['solved_sectors'])==R
out['primary']={'all_enumerated_sectors':len(saved),'minimum_sectors':sum(QQ(z['radius'])==R for z in p['solved_sectors']),'independently_derived_boxes_and_relations':True,'all_exact_primal_dual_certificates':True}
q=read(I/'work2-exact-pivot-dual-v1.json'); rows=list(A.transpose().pivots()); B=A.matrix_from_rows(rows)*matrix.diagonal(w)
def kkt(u,l,n):
    u=vector(QQ,u); l=vector(QQ,l); n=vector(QQ,n)
    assert A*vector(QQ,[u[i]*w[i] for i in range(324)])==periods-n
    assert max(abs(x) for x in u)<=R
    g=2*u+B.transpose()*l
    assert all(gi==0 if abs(ui)<R else gi<=0 if ui==R else gi>=0 for ui,gi in zip(u,g))
    return u*u
assert kkt(q['winner_u'],q['winner_lambda'],q['winner_periods'])==QQ(q['winner_energy'])
piv=q['first_actual_pivot']; assert kkt(piv['new_u'],piv['new_lambda'],piv['period'])==QQ(piv['new_energy'])
assert QQ(piv['new_u'][220])<R
old=[read(ROOT/f'campaign-code/theory{t}/integral-history/{name}')['points'][idx] for t,name,idx in [(387,'work2-segment-samples-v1.json.gz',1),(388,'work2-neighbourhood-samples-v2.json.gz',4)]]
maps=[{tuple(v['integer_periods']):v for v in z['sector_metrics']} for z in old]
winner=tuple(q['winner_periods']); E=QQ(q['winner_energy'])
for v in q['dual_bounds']:
    n=tuple(v['period']); l0=vector(QQ,maps[0][n]['equality_multipliers']); l1=vector(QQ,maps[1][n]['equality_multipliers']); lam=l0+14*(l1-l0)
    g=B.transpose()*lam; clip=vector(QQ,[max(-R,min(R,-a/2)) for a in g]); rhs=vector(QQ,[periods[j]-n[j] for j in rows]); lower=clip*clip+g*clip-lam*rhs
    assert lower==QQ(v['dual_lower_bound']) and (lower>=E if n==winner else lower>E)
out['secondary']={'winner_and_pivot_KKT':True,'strict_competitor_duals':104,'released_coordinate':220}
f=read(I/'work2-pivot-actual-integral-filling-v1.json'); n=tuple(piv['period']); u0=vector(QQ,maps[0][n]['scaled_minimizer']); u1=vector(QQ,maps[1][n]['scaled_minimizer']); old_u=u0+14*(u1-u0); delta=vector(QQ,[(QQ(piv['new_u'][i])-old_u[i])*w[i] for i in range(324)])
boundary=matrix(QQ,324,486,{(j,i):v for j in range(324) for i,v in C.boundary(3,{j:1}).items()})
h=vector(QQ,f['rational_filling']); half=vector(QQ,f['half_unit_representatives']); den=ZZ(f['denominator'])
assert boundary*h==delta and all(den*x in ZZ for x in h) and sum(abs(den*x) for x in h)==ZZ(f['integer_lift_l1_volume'])
assert all(-QQ(1)/2<=x<QQ(1)/2 for x in half) and all(a-b in ZZ for a,b in zip(h,half)) and max(abs(x) for x in boundary*half)<=3
out['integral_filling']={'all324_equations':True,'half_open_rounding':True,'denominator_and_l1':True}
s=read(I/'schreyer-degree5-overlap-v1.json'); a=matrix(ZZ,s['A5']); k=matrix(ZZ,s['K5']); t=matrix(ZZ,s['degree4_times_variables_in_K5'])
assert a*k.transpose()==0 and k.row_module()==a.right_kernel() and t.nrows()==k.nrows()
assert t.smith_form()[0].diagonal()==[1]*29
out['degree5']={'saturated_kernel_rank':int(k.nrows()),'recorded_generation_matrix_unit_Smith':True,'multiplication_coordinates_independently_reconstructed':False}
z=read(I/'actual-tag-product-diamond-v1.json'); prism=read(I/'actual-native-product-prism-v1.json'); ds=matrix(ZZ,z['source_boundary']); di=matrix(ZZ,3,3,{(0,2):-1,(1,2):1}); p0=matrix(ZZ,prism['F0']); p1=matrix(ZZ,prism['F1']); hp=matrix(ZZ,prism['prism'])
assert ds*p0==p0*di and ds*p1==p1*di and ds*hp+hp*di==p1-p0
out['prism']={'degree_correct_chain_homotopy_on_same_square':True}
ring=PolynomialRing(GF(3),['y','v']); y,v=ring.gens(); ideal=ring.ideal(v**3-v-y**4+y**2); t=y**3-y
for j in range(3):
    u=v-2*y*y-(j+1)*y
    assert ideal.reduce(u**3-u-t*t+(j+1)*t)==0 and u(y+1,v+y+j)==u and t(y+1,v+y+j)==t
out['AS']={'all_three_exact_invariant_quotient_equations':True,'Z2_projector_proof_reviewed_separately':True,'full_Tate_basis':False}
out['automatic_promotions']=0
(D/'exact-review-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
