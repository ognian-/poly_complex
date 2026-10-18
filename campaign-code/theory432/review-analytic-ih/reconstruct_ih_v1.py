"""Independent certificate review using the original cubical receiver directly."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
import sys,json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C
IH=ROOT/'campaign-code/theory432/integral-history'
def read(n):return json.loads((IH/n).read_text())
checks={}

# Build actual Work2 period matrix directly, without author solver imports.
cycles=[C.boundary(4,{v:1},C.COMPLETED) for v in range(81)]+[C.coordinate_inclusion(3,{I:1}) for I in C.AXIS_SETS[3]]
A=matrix(QQ,[[c.get(i,0) for i in range(324)] for c in cycles]);rows=list(A.T.pivots())
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]); B=A*diagonal_matrix(w)
wall=read('work2-wall-output-v2.json');suc=read('work2-successor-output-v1.json')
P=PolynomialRing(QQ,'s');s=P.gen();per=vector(P,wall['full85_periods'])
star=QQ(wall['first_primary_crossing']);lo=QQ(59)/100;hi=QQ(3)/5
oldrad=QQ(5)/49*s; rad=QQ(suc['radius'])
norms=[sum(abs(v)*w[j] for j,v in enumerate(A.row(i))) for i in range(85)]
def sectors(radius,left,right):
    boxes=[range(ceil(min((per[i]-norms[i]*radius)(left),(per[i]-norms[i]*radius)(right))),floor(max((per[i]+norms[i]*radius)(left),(per[i]+norms[i]*radius)(right)))+1) for i in range(85)]
    return {tuple(n) for n in product(*boxes) if sum(n[:81])==0}
def dual_ok(y):return sum(abs(t)*w[i] for i,t in enumerate(A.T*y))<=1
pre=sectors(oldrad,lo,hi);post=sectors(P(rad),star,hi)
assert len(pre)==len(post)==576
seen={tuple(wall['old_sector'])}
for rec in wall['excluded_through_three_fifths']:
    y=vector(QQ,rec['dual']);n=vector(ZZ,rec['integer_periods']);gap=y*(per-n)-oldrad
    assert dual_ok(y) and gap(lo)>=0 and gap(star)>=0
    seen.add(tuple(n))
for rec in wall['crossing_candidates']:
    y=vector(QQ,rec['primary_dual']);n=vector(ZZ,rec['integer_periods']);t=QQ(rec['first_feasible_parameter']);u=vector(QQ,rec['scaled324_at_crossing'])
    gap=y*(per-n)-oldrad
    assert dual_ok(y) and gap(lo)>0 and gap(star)>=0 and gap(t)==0
    assert B*u==vector(QQ,[f(t) for f in per])-n and max(abs(v) for v in u)<=oldrad(t)
    seen.add(tuple(n))
assert pre==seen
u=vector(P,suc['scaled324']);n=vector(ZZ,suc['integer_periods'])
assert B*u==per-n and all(abs(f(t))<=rad for f in u for t in [star,hi])
seen=set()
for rec in suc['sector_certificates']:
    y=vector(QQ,rec['dual']);nn=vector(ZZ,rec['integer_periods']);gap=y*(per-nn)-rad
    assert dual_ok(y) and gap(star)>=0 and gap(hi)>=0
    seen.add(tuple(nn))
assert post==seen and oldrad(star)==rad and oldrad(hi)>rad
checks['Work2_primary']=dict(prewall_sectors=576,postwall_sectors=576,all_dual_norms_and_endpoints=True,wall=float(star),successor_primal_all_interval=True)

# Reconstruct selected exact secondary lower bounds and both endpoint KKT tests.
old=json.loads((ROOT/'campaign-code/theory431/integral-history/work2-extension-output-v1.json').read_text())
Br=B.matrix_from_rows(rows); inv=(Br*Br.T).inverse()
uo=vector(P,old['scaled324']);eo=uo*uo
chosen=[wall['crossing_candidates'][0]['integer_periods'],wall['strict_secondary_gaps'][0]['integer_periods'],wall['strict_secondary_gaps'][-1]['integer_periods']]
for nn in chosen:
    rhs=vector(P,[per[i]-nn[i] for i in rows]);poly=rhs*inv*rhs-eo;pts=[lo,star]
    if poly.degree()==2 and poly[2]>0 and lo<-poly[1]/(2*poly[2])<star:pts.append(-poly[1]/(2*poly[2]))
    assert min(poly(t) for t in pts)>0
grad=2*uo+Br.T*vector(P,old['multipliers']);active=dict(old['active_bounds'])
for j in range(324):
    for t in [lo,star]:
        assert abs(uo[j](t))<=oldrad(t)
        assert active[j]*grad[j](t)<=0 if j in active else grad[j](t)==0
sec=read('work2-secondary-output-v1.json')['winner'];uu=vector(QQ,sec['scaled_minimizer']);nn=vector(ZZ,sec['integer_periods']);act=dict(sec['active_bounds']);gr=2*uu+Br.T*vector(QQ,sec['equality_multipliers'])
assert B*uu==vector(QQ,[f(hi) for f in per])-nn and max(abs(v) for v in uu)<=rad
assert uu*uu==QQ(sec['energy'])
for j in range(324):assert act[j]*gr[j]<=0 if j in act else gr[j]==0
checks['Work2_secondary']=dict(old_KKT_interval_endpoints=True,new_point_KKT=True,independently_recomputed_other_sector_energy_bounds=3,global_point_exclusions='author receipts/code inspected, not all 107 energy gaps independently recomputed')

# Reconstruct compact orientation and actual H3 marking independently.
labels=C.top_labels(0);cy=C.top_basis(0);counts=C.CELL_COUNTS[:4]
h3m=[m for m in range(16) if m.bit_count()==3]
log=json.loads((ROOT/'campaign-code/theory431/integral-history/log-blowup-output-v2.json').read_text())
betas=matrix(QQ,log['actual_cochain_F2_basis'][2:])
def compact(m,seam):
    k=m.bit_count();axes=tuple(i for i in range(4) if m&(1<<i));v=zero_vector(QQ,counts[k])
    for j in range(counts[k]):
        point,aa=C.decode_cell(k,j)
        if tuple(aa)==axes and (not seam or all(point[a]==2 for a in axes)):v[j]=QQ(-1 if m&1 else 1)/(1 if seam else 3**k)
    return v
def pairing(v):return [sum(v[j]*a for j,a in cy[label].items()) for label in labels]
rational=matrix(QQ,[pairing(compact(m,False)) for m in h3m]+[pairing(-betas.row(i)) for i in range(80)])
intbeta=matrix(QQ,[[C.top_dual(0)['boundary',i].get(j,0) for j in range(324)] for i in range(1,81)])
integral=matrix(QQ,[pairing(compact(m,True)) for m in h3m]+[pairing(-intbeta.row(i)) for i in range(80)])
assert rational==matrix(QQ,read('gysin-model-output-v2.json')['original_cochain_comparison']['actual_marked_H3_period_matrix'])
assert integral==matrix(QQ,read('gysin-integral-output-v1.json')['integral_actual_marked_chain_comparison']['H3_period_matrix'])
assert rational.det()==-1 and integral.det()in[-1,1] and integral.denominator()==1
assert rational!=integral and (rational-integral).denominator()==3

# Exceptional A2 pair, rebuilt from the original cubical contraction:
# D(u_i,e_i)=-Beta_i; K(u_i,e_i)=-h Beta_i; K(e_i,e_i)=-p Beta_i.
boundary=matrix(QQ,counts[2],counts[3],{(i,j):v for j,col in enumerate(C.boundary_columns(3)) for i,v in col.items()},sparse=True)
ht=matrix(QQ,counts[2],counts[3],{(i,j):v for i in range(counts[2]) for j,v in C.contraction(2,{i:1}).items()},sparse=True)
for beta in [betas.row(16),betas.row(68),intbeta.row(16),intbeta.row(68)]:
    hbeta=ht*beta;pbet=beta-boundary.T*hbeta
    Kue=-hbeta;Kee=-pbet
    assert boundary.T*Kue+Kee==-beta and beta!=0 and Kee!=0
checks['Gysin_marking_A2']=dict(rational_determinant=str(rational.det()),integral_determinant=str(integral.det()),Hodge_change_denominator=3,changed_exceptional_indices=[17,69],omit_K_fails=True,universal_A2='homotopy identity reviewed, selected exceptionals independently reconstructed')

# Central cover lattice from sheet exchange, compare the actual supplied marking.
S=identity_matrix(ZZ,98);J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]]) for _ in range(49)])
for k in range(24):
    a=2+4*k
    S[a:a+4,a:a+4]=matrix(ZZ,[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
z=read('central-prym-output-v1.json');assert S==matrix(ZZ,z['deck_matrix'])
M=matrix(ZZ,z['anti_invariant_basis']);V=matrix(ZZ,z['invariant_basis'])
assert S*M==-M and S*V==V and V.T*J*M==0
assert M.T*J*M==2*block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]]) for _ in range(24)])
assert abs(V.augment(M).det())==2**48 and ((identity_matrix(QQ,98)-S)/2).denominator()==2
checks['central_cover']=dict(anti_rank=M.rank(),invariant_rank=V.rank(),join_index=str(2**48),restricted_polarization_type=[2]*24,original98_adapter=False)
(D/'ih-reconstruction-output-v1.json').write_text(json.dumps(dict(schema='Theory432IndependentIHReconstruction-v1',status='PASS',checks=checks,automatic_promotions=0),indent=2,default=int)+'\n')
print('PASS independent IH selected reconstruction and all primary dual certificates')
