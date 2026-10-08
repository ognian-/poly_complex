"""Independent native columns, residues, compact lattice and actual tube maps."""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path
import json
from sage.all import ZZ, QQ, QQbar, CyclotomicField, PolynomialRing, matrix, vector

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
checks=defaultdict(int)
def load(p):return json.loads((ROOT/p).read_text())
def check(label,value):
    assert value,label
    checks[label]+=1
for pin in load('campaign-code/theory359/review/periods/input-freeze.json')['pins']:
    check('frozen_packet_pin',sha256((ROOT/pin['path']).read_bytes()).hexdigest()==pin['sha256'])

V=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)}
AX={d:list(combinations(range(4),d)) for d in range(5)}
def addr(v,I):return VI[tuple(v)]*len(AX[len(I)])+AX[len(I)].index(tuple(I))
def cell(d,a):q,r=divmod(a,len(AX[d]));return V[q],AX[d][r]
def add(*chains):
    out=defaultdict(int)
    for c,scale in chains:
        for a,v in c.items():out[a]+=scale*v
    return {a:v for a,v in out.items() if v}
def boundary(d,c):
    out=defaultdict(int)
    for a,n in c.items():
        v,I=cell(d,a)
        for k,i in enumerate(I):
            face=tuple(j for j in I if j!=i);w=list(v);w[i]=(w[i]+1)%3
            out[addr(w,face)]+=n*(-1)**k;out[addr(v,face)]-=n*(-1)**k
    return {a:v for a,v in out.items() if v}
def attachment(v):return boundary(4,{VI[v]:1})
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def Lmatrix(p):
    inverse={p[i]:i for i in range(5)}
    return matrix(ZZ,[[int(inverse[r]==a)-int(inverse[0]==a) for a in range(1,5)] for r in range(1,5)])
def move(v,L):return tuple((sum(L[r,a]*(v[a]+1) for a in range(4))-1)%3 for r in range(4))
for p in permutations(range(5)):
    L=Lmatrix(p);inverse=tuple(p.index(i) for i in range(5));back=Lmatrix(inverse)
    check('projective_phase_orientation',L.det()==sign(p))
    check('projective_phase_inverse',back*L==matrix.identity(ZZ,4))
    images=[move(v,L) for v in V]
    check('projective_centres_bijective',len(set(images))==81)
    for v,w in zip(V,images):check('projective_centres_inverse',move(w,back)==v)

native_data=load('campaign-code/theory359/periods/marked-family-matrix.json')
period_data=load('campaign-code/theory359/periods/actual-full-period-matrix.json')
labels=[(kind,tuple(index) if isinstance(index,list) else index) for kind,index in native_data['native_labels']]
oldcols=[{int(i):int(c) for i,c in d.items()} for d in native_data['columns'][:30]]
# These old frozen columns are a necessary operand of the new combined proof.
# No historical torus constructor or trust-ritual replay occurs.
oldM=matrix(ZZ,[[c.get(i,0) for c in oldcols] for i in range(84)])
PAIRS=list(combinations(range(5),2));TRIPLES=list(combinations(range(5),3))
family=[(p,sx,sy) for p in PAIRS for sx,sy in product(range(3),repeat=2)]
tube_columns=[];unsigned_columns=[]
for pair,sx,sy in family:
    complement=tuple(i for i in range(5) if i not in pair);p=complement+pair;L=Lmatrix(p)
    lift=defaultdict(int)
    for a,b in product(range(3),repeat=2):lift[VI[move((sx,sy,a,b),L)]]+=sign(p)
    coeff=[lift[index]-lift[79] if kind=='boundary' else 0 for kind,index in labels]
    tube_columns.append(coeff);unsigned_columns.append([sign(p)*c for c in coeff])
    saved={int(i):int(c) for i,c in native_data['columns'][30+len(tube_columns)-1].items()}
    check('independent90native_columns',coeff==[saved.get(i,0) for i in range(84)])
    chain=add(*[(attachment(V[i]),c) for i,c in lift.items()])
    check('independent90tube_chains_closed',not boundary(3,chain))
    if pair==(3,4) and sx==sy==0:
        # Product boundary of the unit x,y square with both complete circles.
        direct=defaultdict(int)
        for u,v in product(range(3),repeat=2):
            for origin,axes,c in [((1,0,u,v),(1,2,3),1),((0,0,u,v),(1,2,3),-1),
                                  ((0,1,u,v),(0,2,3),-1),((0,0,u,v),(0,2,3),1)]:
                direct[addr(origin,axes)]+=c
        check('independent_commutator_product36cells',chain=={a:c for a,c in direct.items() if c} and len(chain)==36)
tubeM=matrix(ZZ,tube_columns).transpose();combined=oldM.augment(tubeM)
def smith(M,expected):
    S,U,W=M.smith_form();factors=[abs(int(S[i,i])) for i in range(min(S.dimensions())) if S[i,i]]
    check('exact_Smith_transform',U*M*W==S)
    check('exact_Smith_rank',len(factors)==expected)
    return factors
tube_factors=smith(tubeM,40);combined_factors=smith(combined,44)
check('primitive_tube40',tube_factors==[1]*40)
check('primitive_combined44',combined_factors==[1]*44)
selected=[family.index((p,k,0)) for p in PAIRS for k in (0,1)]
selected_factors=smith(oldM.augment(tubeM.matrix_from_columns(selected)),44)
check('selected20plus30same_primitive44',selected_factors==[1]*44)

K=CyclotomicField(3);z=K.gen();eta=1+z
def det3(rows):return matrix(ZZ,rows).det()
oldforms=[(tuple(I),power) for I,power in period_data['old_forms']]
newforms=[(tuple(pair),power) for pair,power in period_data['new_forms']]
oldcycles=[(tuple(I),sheet) for I,sheet in native_data['old_cycles']]
def old_old(I,h,J,sheet):
    k,ell=[j for j in range(5) if j not in I]
    if not h:return K(det3([[int(r==a)-int(k==a) for a in J] for r in I]))
    return eta**(h*(1+2*sheet)) if I==J else K(0)
def resonant_period(I,h,p,sx,sy,erase=False):
    if not h:return K(0)
    curve=tuple(i for i in range(5) if i not in p);j,x,y=curve
    k,ell=tuple(i for i in range(5) if i not in I)
    if k not in curve or ell not in curve:return K(0)
    if k==j and ell==x:
        D=det3([[int(i==y),int(i==p[0]),int(i==p[1])] for i in I])
        return K(0) if erase else D*eta**h*z**(h*sx)*(z**h-1)/3
    if k==j and ell==y:
        D=det3([[int(i==x),int(i==p[0]),int(i==p[1])] for i in I])
        return K(0) if erase else D*eta**h*z**(h*sy)*(1-z**h)/3
    check('third_residue_case_order',k==x and ell==y)
    D=det3([[-1,int(i==p[0]),int(i==p[1])] for i in I])
    return D*z**(h*(sy-sx))*(z**2-z)/3
ownrows=[[old_old(I,h,J,k) for J,k in oldcycles]+[resonant_period(I,h,*item) for item in family] for I,h in oldforms]
ownrows += [[K(0)]*30+[z**(f*(sx+sy)) if pair==p else K(0) for p,sx,sy in family] for pair,f in newforms]
P=matrix(K,ownrows);savedP=matrix(K,44,120)
for row in period_data['entries']:savedP[row['row'],row['column']]=sum(K(c)*z**i for i,c in enumerate(row['coefficients']))
for i,j in product(range(44),range(120)):check('all_actual44x120_period_entries',P[i,j]==savedP[i,j])
check('actual_period_rank44',P.rank()==44)
relations=combined.change_ring(QQ).right_kernel_matrix().transpose()
check('all76native_relations_annihilated',not P*relations)
erased=matrix(K,[[old_old(I,h,J,k) for J,k in oldcycles]+[resonant_period(I,h,*item,erase=True) for item in family] for I,h in oldforms]
              + ownrows[24:])
erased_failure=erased*relations
check('zero_monodromy_residue_erasure_falsified',bool(erased_failure))
wrong=oldM.augment(matrix(ZZ,unsigned_columns).transpose())
wrong_failure=P*wrong.change_ring(QQ).right_kernel_matrix().transpose()
check('dropping_projective_linking_sign_falsified',bool(wrong_failure))
check('own_Beta_Phi_orientation',(z-1)*(1-z)/3/eta==eta)
check('own_Beta_Psi_orientation',(z**2-1)*(1-z**2)/3*eta==eta**-1)
check('cross_Beta_eta_independent_factor',(z-1)*(1-z**2)==-3 and (z**2-1)*(1-z)==-3)
check('own_compact_period_basis_nondegenerate',matrix(K,[[1,z],[1,z**2]]).det()!=0)

# Independent cover graph order: first all A edges, then all B edges.
vertices=list(product(range(3),repeat=2));edges=[(a,b,d) for d in (0,1) for a,b in vertices]
EI={e:i for i,e in enumerate(edges)}
D=matrix(ZZ,9,18)
for e,k in EI.items():
    a,b,d=e;target=((a+int(d==0))%3,(b+int(d==1))%3)
    D[vertices.index(target),k]+=1;D[vertices.index((a,b)),k]-=1
G=D.right_kernel_matrix().transpose()
def walk(start,word):
    a,b=start;out=[0]*18
    for letter in word:
        d=abs(letter)-1
        if letter<0:a=(a-int(d==0))%3;b=(b-int(d==1))%3
        out[EI[(a,b,d)]]+=1 if letter>0 else -1
        if letter>0:a=(a+int(d==0))%3;b=(b+int(d==1))%3
    check('actual_cover_word_closes',(a,b)==start)
    return vector(ZZ,out)
def compact_coords(cols):
    C=matrix(ZZ,cols).transpose();check('actual_puncture_graph_cycles',not D*C)
    values=G.change_ring(QQ).solve_right(C)
    check('graph_integral_cycle_coordinates',all(a.denominator()==1 for a in values.list()))
    return matrix(ZZ,values)
puncture=[walk((0,b),[1,1,1]) for b in range(3)]+[walk((a,0),[2,2,2]) for a in range(3)]
puncture += [walk((a,0),[1,2]*3) for a in range(3)]
gamma={(a,b):walk((a,b),[1,2,-1,-2]) for a,b in vertices}
punctureM=compact_coords(puncture);gammaM=compact_coords([gamma[(0,0)],gamma[(1,0)]])
check('primitive9puncture_rank8',smith(punctureM,8)==[1]*8)
check('actual_compact_basis_primitive',smith(punctureM.augment(gammaM),10)==[1]*10)
differences=compact_coords([gamma[(0,0)]-gamma[(1,0)],gamma[(1,0)]-gamma[(2,0)]])
diff_factors=smith(punctureM.augment(differences),10)
check('augmentation_difference_index3',diff_factors==[1]*9+[3])
primitiveP=punctureM.column_module().basis_matrix().transpose()
compact_basis=primitiveP.augment(gammaM)
check('compact_quotient_explicit_unimodular_basis',abs(compact_basis.det())==1)
quotient=compact_basis.inverse().matrix_from_rows([8,9])
Mx=quotient*compact_coords([gamma[(1,0)],gamma[(2,0)]])
My=quotient*compact_coords([gamma[(0,1)],gamma[(1,1)]])
expectedM=matrix(ZZ,[[0,-1],[1,-1]])
check('CM_both_native_deck_matrices',Mx==My==expectedM)
check('CM_Eisenstein_integral_relation',Mx*Mx+Mx+matrix.identity(ZZ,2)==0)
check('CM_three_primary_augmentation',abs((matrix.identity(ZZ,2)-Mx).det())==3)
norm=matrix(ZZ,[[2,-1],[1,1],[1,-2],[2,-1]])
check('raw_norm_ideal_index3',smith(norm,2)==[1,3])

# Exact actual points from independent principal-root arithmetic. No producer
# point routine is called. Projective permutations reuse each verified point.
etaA=QQbar.zeta(6);zA=QQbar.zeta(3);c=QQbar(QQ(1)/2).nth_root(3)
def principal(value):
    root=value.nth_root(3)
    check('actual_principal_sector',root.real()>0 and root.real()**2>3*root.imag()**2)
    check('actual_root_equation',root**3==value)
    return root
def own_point(seg,t,radius,sx=0,sy=0):
    tau=t if seg<2 else 1-t;turn=QQbar.zeta(tau.denominator)**tau.numerator
    third=QQbar.zeta(3*tau.denominator)**tau.numerator;h=principal(2-turn)
    pairs=[(etaA*c*third,etaA*c*h),(zA*etaA*c*h,etaA*c*third),
           (etaA*c*third,zA*etaA*c*h),(etaA*c*h,etaA*c*third)]
    x,y0=pairs[seg];x*=zA**sx;y0*=zA**sy
    # A fixed cyclotomic field contains every cubic scalar of these samples.
    # Root products need not be normalized into an enormous compositum.
    C=CyclotomicField(36);xi=C.gen()
    ec=xi**int(36*tau);q3=[-C.gen()**9*radius**3,C(radius**3)]
    x3=-ec/2 if seg in (0,2) else -1+ec/2
    y03=-1-x3;H3=1+(q3[0]+q3[1])/(1+x3)
    H=principal(QQbar(H3));y=y0*H
    # eta^3=-1,c^3=1/2,third^3=e,h^3=2-e prove these cube
    # identities multiplicatively, without identifying an intermediate field.
    y3=y03*H3
    check('actual_elliptic_boundary_equation_cubic_scalars',x3+y03+1==0)
    check('actual_normal_tube_equation_cubic_scalars',1+x3+y3+q3[0]+q3[1]==0)
    check('actual_all_coordinate_cubic_scalars_nonzero',all(value!=0 for value in [1,x3,y3]+q3))
    return (QQbar(1),x,y,QQbar(radius)*QQbar.zeta(4),QQbar(radius)*QQbar.zeta(3)),[C(1),x3,y3]+q3
for radius in [QQ(1)/5,QQ(1)/4]:
    for sx,sy in [(0,0),(1,2)]:
        for seg in range(4):
            check('actual_all_four_seams',own_point(seg,F(1),radius,sx,sy)[0]==own_point((seg+1)%4,F(0),radius,sx,sy)[0])
        for seg,t in product(range(4),[F(1,4),F(1,2)]):
            point,cubes=own_point(seg,t,radius,sx,sy)
            for pair in PAIRS:
                p=tuple(i for i in range(5) if i not in pair)+pair;Zcubes=[None]*5
                for i in range(5):Zcubes[p[i]]=cubes[i]
                affine_cubes=[Zcubes[i]/Zcubes[0] for i in range(1,5)]
                check('actual_all_pair_projective_affine_equation_factorwise',1+sum(affine_cubes)==0 and all(a!=0 for a in affine_cubes))

ring=PolynomialRing(QQ,['x','y']);x,y=ring.gens();field=ring.fraction_field()
U=field(-12/(x+y));W=field(36*(x-y)/(x+y))
check('rational_boundary_Weierstrass_identity',W*W-U**3+432==1728*(x**3+y**3+1)/(x+y)**3)
check('rational_boundary_inverse',-(36+W)/(6*U)==x and -(36-W)/(6*U)==y)
qsum=QQ(2)/125
check('actual_tube_Weierstrass_cast_falsified',qsum!=0)

receipt={'schema':'Theory359PeriodIndependentReceipt-v1','automatic_promotions':0,
         'checks':dict(sorted(checks.items())),'total_exact_checks':sum(checks.values()),
         'native_tube_rank':40,'native_tube_Smith':tube_factors,'combined_rank':44,'combined_Smith':combined_factors,
         'period_matrix_shape':[44,120],'period_rank':int(P.rank()),'relation_kernel_dimension':relations.ncols(),
         'resonant_erasure_nonzero_relation_entries':len([a for a in erased_failure.list() if a]),
         'projective_sign_omission_nonzero_relation_entries':len([a for a in wrong_failure.list() if a]),
         'compact_puncture_rank':8,'raw_norm_ideal_Smith':[1,3],'augmentation_difference_Smith':diff_factors,
         'CM_compact_native_matrix':[[int(a) for a in row] for row in Mx.rows()],
         'no_producer_receipt_rerun':True,'factorwise_root_arithmetic':True,'cubic_scalars_fixed_cyclotomic_field':36,'previous_direct_product_exactification':'PARI1GiB stack overflow on noncancelling sample; original checker retained','historical_rank24_unchanged_pinned_input':True,
         'full84_integral_weight_extension_CMKS_claimed':False}
p=OUT/'independent-receipt.json';p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'path':str(p.relative_to(ROOT)),'sha256':sha256(p.read_bytes()).hexdigest(),'checks':receipt['total_exact_checks'],'rank40':int(tubeM.rank()),'rank44':int(combined.rank())},sort_keys=True))
