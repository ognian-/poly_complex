"""Receiver-local independent derivations, changed samples and hostile controls."""
from sage.all import *
from pathlib import Path
from collections import Counter
from itertools import product,permutations,combinations
from functools import lru_cache
import json,gzip,hashlib,os,time
P=Path(__file__).resolve().parent;os.chdir(P.parents[2]);D=Path('campaign-code/theory389/integral-history')
start=time.time();checks={}
def load(p):
    p=Path(p)
    return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else p.open())
def note(k,v):checks[k]=v;print(k,flush=True)
def pol(z):
    if isinstance(z,dict):return z
    return {tuple(r['word']):QQ(r['coefficient'])for r in z}if z and isinstance(z[0],dict)else{tuple(w):QQ(c)for w,c in z}
def plus(a,b,c=1):
    q=Counter(a)
    for w,d in b.items():q[w]+=c*d
    return {w:d for w,d in q.items()if d}
def mul(a,b):
    q=Counter()
    for u,c in a.items():
        for v,d in b.items():q[u+v]+=c*d
    return {w:c for w,c in q.items()if c}
def br(a,b):return plus(mul(a,b),mul(b,a),-1)
def sub(a,m):
    q={}
    for w,c in a.items():
        p={():c}
        for g in w:p=mul(p,m[g])
        q=plus(q,p)
    return q
X={('x',):1};Y={('y',):1};Z1={('Z1',):1}
H=load(D/'weight12-cross-block-overlap-v1.json')
F=br(X,Z1);zdata=load('campaign-code/theory383/integral-history/lie-weight10-after-gate-v1.json')
z=pol(zdata['new_filler_cycles'][1]);den=lcm(c.denominator()for c in z.values());z={w:den*c for w,c in z.items()}
Z=sub(F,{'x':X,'Z1':z});A=br(Y,Z);B=br(X,Z)
assert F==pol(H['source_filler'])and Z==pol(H['weight11_cycle'])and A==pol(H['block84_cycle'])and B==pol(H['block93_cycle'])
FA,FB=br(Y,F),br(X,F);O=plus(br(X,A),br(Y,B),-1);OF=plus(br(X,FA),br(Y,FB),-1)
assert O==br(br(X,Y),Z)==pol(H['overlap_polynomial'])and OF==br(br(X,Y),F)==pol(H['overlap_filler'])
assert sub(OF,{'x':X,'y':Y,'Z1':z})==O
faces=[{g:pol(v)for g,v in f.items()}for f in load('campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json')['degree2_faces']]
assert all(not sub(a,f)for a in[A,B,O]for f in faces)
assert all(not sub(a,{'x':X,'y':Y,'Z1':{}})for a in[FA,FB,OF])
@lru_cache(None)
def lyndon(w):return all(w<w[i:]for i in range(1,len(w)))
@lru_cache(None)
def basis(w):
    if len(w)==1:return {w:1}
    j=next(i for i in range(1,len(w))if lyndon(w[i:]))
    return br(basis(w[:j]),basis(w[j:]))
old=load('campaign-code/theory387/integral-history/weight12-block-and-cylinder-v1.json.gz');new=load('campaign-code/theory388/integral-history/weight12-new-block-v1.json.gz');review=load('campaign-code/theory387/review-integral/weight12-polynomials-v1.json')
for a,d,k,key in[(A,old,review['correct_image_coordinate_basis'],'kernel84_coordinates_correct_reviewed_basis'),(B,new,new['kernel_basis'],'kernel93_coordinates_literal388_basis')]:
    ws=list(map(tuple,d['basis_words']));K=matrix(ZZ,k);v=vector(ZZ,H[key])*K;q={}
    for w,c in zip(ws,v):
        if c:q=plus(q,basis(w),c)
    assert q==a
# A changed integral Jacobi input, outside the displayed pair, checks coefficient/orientation convention.
Q=br(plus(X,Y,2),Z);assert plus(br(X,br(Y,Q)),br(Y,br(X,Q)),-1)==br(br(X,Y),Q)
assert plus(br(X,A),br(Y,B),1)!=O
note('higher_weight_actual_faces',{'weight12_terms':[len(A),len(B)],'weight13_overlap_terms':len(O),'coefficient':1,'normalized_faces_zero':True,'corrected_old_basis_used':True,'changed_Jacobi_input_checked':True,'universal_confluence':False})

# Reconstruct KKT continuation from actual cycle matrix and pinned exact endpoints.
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(P/'unused.py')};exec(s[:s.index('out=[]')],ns)
AA=ns['A'];Ar=ns['Ar'];weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);BB=Ar*diagonal_matrix(weights)
q0=load('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz')['points'][1];q1=load('campaign-code/theory388/integral-history/work2-neighbourhood-samples-v2.json.gz')['points'][4]
rows=[{tuple(v['integer_periods']):v for v in q['sector_metrics']}for q in[q0,q1]];assert set(rows[0])==set(rows[1])and len(rows[0])==105
R=PolynomialRing(QQ,'t');t=R.gen();aff=lambda a,b:R(QQ(a))+(QQ(b)-QQ(a))*t
radius=aff(q0['radius']['feasible_radius'],q1['radius']['feasible_radius']);profiles=[]
# End-point feasibility in all85 marked rows is necessary to interpolate the actual receiver.
for p in rows[0]:
    u=vector(R,[aff(a,b)for a,b in zip(rows[0][p]['scaled_minimizer'],rows[1][p]['scaled_minimizer'])]);lam=vector(R,[aff(a,b)for a,b in zip(rows[0][p]['equality_multipliers'],rows[1][p]['equality_multipliers'])]);g=2*u+BB.transpose()*lam
    for j,q in enumerate([q0,q1]):
        rhs=vector(QQ,[QQ(a)-b for a,b in zip(q['radius']['periods'],p)])
        assert AA*vector(QQ,[u[i](j)*weights[i]for i in range(324)])==rhs
    inequalities=[]
    for i in range(324):
        inequalities +=[(radius-u[i],'upper-bound',i),(radius+u[i],'lower-bound',i)]
        if u[i]==radius:inequalities.append((-g[i],'upper-KKT',i))
        elif u[i]==-radius:inequalities.append((g[i],'lower-KKT',i))
        else:assert g[i]==0
    assert all(f(0)>=0 and f(1)>=0 for f,_,_ in inequalities)
    bounds=[(-f[0]/f[1],p,kind,i,f)for f,kind,i in inequalities if f.degree()==1 and f[1]<0]
    profiles.append((p,u*u,min(bounds)if bounds else None))
bound=min(row[2]for row in profiles if row[2]is not None);QK=load(D/'work2-active-continuation-v1.json');assert bound[0]==QQ(QK['inherited105_sector_KKT_interval_right']);assert bound[2]=='upper-KKT'and bound[3]==220
newt=1+QQ(3)/4*(bound[0]-1);energies=[(en(newt),p)for p,en,_ in profiles];energies.sort();gap=energies[1][0]-energies[0][0];assert gap>0
winner=tuple(q0['sector_metrics'][q0['best_indices'][0]]['integer_periods']);assert energies[0][1]==winner
assert bound[4](bound[0]+QQ(1)/137)<0
marked=load('campaign-code/theory388/integral-history/work2-wall-full-profiles-v1.json.gz')['marked_parametric_profiles'][1]
cm=R(marked['Cayley_Menger_polynomial']);gram=R(marked['Gram_determinant_polynomial']);assert cm==-4*gram and gram(newt)>0
assert any(QQ(x)for x in marked['all85_marked_period_jump'])
compact_jump=vector(QQ,marked['all85_marked_period_jump'][-4:])*vector(QQ,marked['original_attachment_compact_log_column'])
assert compact_jump==0 and all(QQ(x)==0 for x in marked['all85_marked_period_jump'][-4:])
note('105_KKT_changed_extension_point',{'first_boundary':str(bound[0]),'constraint':[bound[2],int(bound[3])],'changed_parameter':str(newt),'strict_gap':str(gap),'all85_endpoint_equalities':True,'CM_equals_minus4Gram':True,'actual_compact_column_jump':str(compact_jump),'new_sector_enumeration':False,'scope':'Strictly convex sector QPs certified only while all105 active certificates hold.'})

# New CM11 lattice transport independently checked, using own already sealed actual geometry review.
T=load(D/'cm11-prime11-choice-transport-v1.json');ng=load('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json');og=load('campaign-code/theory388/geometry/CM11-order-pairing-v1.json')
J=matrix(ZZ,T['old_to_new_integral_map']);F=matrix(ZZ,ng['divisor_action']).transpose();G=matrix(QQ,ng['rosati_gram']);L=matrix(QQ,ng['divisor_lattice_basis']);Lo=matrix(QQ,og['curve_pairing_lattice_basis'])*matrix(QQ,og['rosati_gram']).inverse();Fo=(Lo*matrix(QQ,og['divisor_action'])*Lo.inverse()).transpose()
assert J==(Lo*L.inverse()).transpose()and abs(J.det())==11**6 and F*J==J*Fo
K=matrix(ZZ,T['fixed_basis']);p=matrix(ZZ,T['new_integral_retraction']);c=matrix(ZZ,T['new_connecting_cocycle']);W=matrix(ZZ,T['five_coboundary']);I=identity_matrix(ZZ,25)
assert p*K==identity_matrix(ZZ,5)and(F-I)*K==0 and c==p*(F-I)and W*(F-I)==5*c and W*K==0
N=sum((F**i for i in range(5)),zero_matrix(ZZ,25));proj=N/5
assert lcm(x.denominator()for x in proj.list())==5 and proj*proj==proj
assert p*proj*K==identity_matrix(QQ,5)
Ko=(Fo-I).change_ring(ZZ).right_kernel_matrix().transpose();ss,uu,vv=Ko.smith_form();po=vv*uu[:Ko.ncols(),:];B=K.solve_right(J*Ko);HH=p*J-B*po;co=po*(Fo-I)
assert c*J-B*co==HH*(Fo-I)and HH==matrix(ZZ,T['naturality_choice_cochain'])
Aug=N.right_kernel_matrix().transpose();dd=F-I;adj=G.inverse()*dd.transpose()*G
assert F.transpose()*G*F==G and K.transpose()*G*Aug==0 and proj*dd==dd*proj and proj*adj==adj*proj
note('CM11_prime11_choice',{'index':str(abs(J.det())),'order':5,'naturality_checked':True,'metric_reduction_checked':True,'geometry_authority':'review-cm11/manifest-v1.json','Chow_transport':False})

(P/'independent-secondary-review-v1.json').write_text(json.dumps({'schema':'Theory389IndependentSecondaryReview-v1','checks':checks,'elapsed_seconds':time.time()-start,'automatic_promotions':0},indent=2,sort_keys=True)+'\n')
print('PASS',len(checks),'groups',time.time()-start,flush=True)
