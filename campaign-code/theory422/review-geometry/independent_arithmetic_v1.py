"""Independent exact challenges to polynomial, field and row-action assertions."""
from sage.all import *
from pathlib import Path
from collections import deque
import json, time
D=Path(__file__).parent; started=time.time(); results={}
R=PolynomialRing(QQ,'x');x=R.gen()
P=(x*x+3)*(x*x+3*x+3)**2
rad=P//P.gcd(P.derivative());Q=x**4+9
assert rad==(x*x+3)*(x*x+3*x+3)
assert (x**24-3**12)%rad==0 and (x**24-3**12)%Q==0
assert (x**12-3**6)%rad==0 and (x**12-3**6)%(x**6+27)==0
# Characteristic polynomial alone cannot imply the claimed return.
bad=companion_matrix(P)
assert bad.charpoly()==P and bad**24!=3**12*identity_matrix(QQ,6)
# A stronger hostile is itself an integral F/V crystal with the same P.
F0=matrix(ZZ,[[0,-3],[1,0]]);F1=matrix(ZZ,[[0,-3],[1,-3]])
extension=block_matrix(QQ,[[F1,identity_matrix(QQ,2)],[zero_matrix(QQ,2),F1]])
hostileF=block_diagonal_matrix(F0,extension);hostileV=3*hostileF.inverse()
assert hostileF.charpoly()==P and all(v in ZZ for v in hostileV.list())
assert hostileF*hostileV==3*identity_matrix(QQ,6)
assert hostileF**24!=3**12*identity_matrix(QQ,6)
normal=json.load(open('campaign-code/theory422/geometry/A5-transport-output-v5.json'))['normal_basis']
F3=GF(3);U=PolynomialRing(F3,'x')
F=GF(3**24,'a',modulus=U(normal['field_modulus']));a=F.gen()
c=sum((F(d)*a**i for i,d in enumerate(ZZ(normal['element_integer']).digits(3))),F(0))
rank=matrix(F3,[[F3((c**(3**i)).polynomial()[j]) for j in range(24)] for i in range(24)]).rank()
assert rank==24
results['scalar_returns']={'source_radical':str(rad),'A5_return_degree':24,'J7_return_degree':12,'normal_basis_rank':int(rank),'hostile_companion_same_charpoly_return_fails':True,'stronger_hostile_integral_FV_crystal_same_charpoly':{'F':[[int(v) for v in r] for r in hostileF.rows()],'V':[[int(v) for v in r] for r in hostileV.rows()],'FV_equals_3':True,'F24_scalar_return':False},'semisimplicity_required':True}
# Verify the existing exact basis reductions without treating them as all-precision matrices.
Z9=Zmod(9)
source=json.load(open('campaign-code/theory420/integral-history/as3-integral-cyclotomic-v1.json'))
Ps=matrix(Z9,source['O_basis_mod9'])
Ts=matrix(Z9,json.load(open('campaign-code/theory419/integral-history/as3-deck-v1.json'))['rows'][-1]['deck_mod9'])
B=matrix(Z9,json.load(open('campaign-code/theory421/geometry/target-O-action-output-v1.json'))['A5']['changed_precisions'][0]['sigma'])
out=json.load(open('campaign-code/theory422/geometry/A5-transport-output-v5.json'))
Pt=matrix(Z9,out['target_O_basis_mod9'])
small=matrix(Z9,[[0,-1],[1,-1]])
assert Ps.det()%3 and Pt.det()%3
assert Ts*Ps==Ps*block_diagonal_matrix([small]*3)
assert B*Pt==Pt*block_diagonal_matrix([small]*2)
for r in out['changed_O_maps']:
    X=matrix(Z9,r['original_matrix_mod9'])
    assert B*X==X*Ts and X.change_ring(F3).rank()==4
results['actual_O_basis']={'source_unit_determinant_mod3':int(Ps.det()%3),'target_unit_determinant_mod3':int(Pt.det()%3),'changed_maps_verified':2,'all_precision_numeric_matrix_claim':False}
slopes=PolynomialRing(QQ,'u');u=slopes.gen()
points=[(i,ZZ(a).valuation(3)) for i,a in enumerate((u**10+24*u**5+243).list()) if a]
assert points==[(0,5),(5,1),(10,0)]
results['C11']={'newton_vertices':points,'normalized_slopes':['4/5','1/5'],'rank_each':5,'ramified_quadratic_dimension_obstruction':True,'all_finite_unramified_extensions_only':True}
# Recompute the retained cubic and test actual field squareclasses.
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))
data=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'))
K=NumberField(R(cat['generators'][49]['coefficient_field']['g_polynomial'].replace('w','x')),'g')
g=K.gen();S=PolynomialRing(K,'u');u=S.gen()
coeff=[sage_eval(s,locals={'g':g}) for s in data['polynomial_coefficients']]
C=u**3+coeff[4]*u*u+coeff[2]*u+coeff[0]
delta=C.discriminant();N=-delta**3/C[0]
assert C.is_irreducible() and not delta.is_square() and not N.is_square()
results['pencil']={'K_degree':int(K.degree()),'cubic_irreducible':True,'delta_square':False,'norm_delta_over_u_square':False,'conclusion':'The other cubic roots are outside K(h); retained root2 inference additionally needs the inherited exact phase exclusions','root2_absolute_degree_candidates':[192,384]}
# Reconstruct the group and orbit from the original ROW convention.
catalog=json.load(open('campaign-code/theory417/root/marking/principal174-compilation-v1.json'))
action=json.load(open('campaign-code/theory416/root/marking/monodromy-group-probe-v1.json'))
G=matrix(ZZ,cat['primitive_NS_Gram']);C=matrix(ZZ,catalog['NS_class_matrix'])
if C.nrows()!=18:C=C.transpose()
M=[matrix(ZZ,r['NS18']) for r in action['generators']]
assert all(m*G*m.transpose()==G for m in M)
group={tuple(identity_matrix(ZZ,18).list())};queue=deque([identity_matrix(ZZ,18)])
while queue:
    a=queue.popleft()
    for m in M:
        b=a*m;key=tuple(b.list())
        if key not in group:group.add(key);queue.append(b)
assert len(group)==144
oldset={tuple(c) for c in C.columns()}
images={tuple(vector(ZZ,c)*matrix(ZZ,18,18,list(m))) for c in oldset for m in group}
hits=[sum(tuple(vector(ZZ,c)*m) in oldset for c in oldset) for m in M]
assert hits==[180,156,168] and len(images)==324 and len(images-oldset)==132
results['class_action']={'group_order':len(group),'input_class_count':len(oldset),'generator_closed_counts':hits,'orbit_count':len(images),'new_class_count':len(images-oldset),'equations_for_new_classes_supplied':False,'method':'Rows c*M; verified M*G*M^t=G, full 144 matrices enumerated independently'}
out={'status':'PASS','results':results,'automatic_promotions':0,'seconds':time.time()-started}
(D/'independent-arithmetic-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print(json.dumps(out,indent=2,default=int))
