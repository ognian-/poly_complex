"""Exact algebraic DAG plus certified nonzero minor for a new principal section.

The upper rank bound is geometric (Picard injectivity on the pinned K3), not
deduced from floating point residuals. This distinction is retained in output.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from scipy.linalg import qr

D = Path(__file__).parent
catp = 'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
sp = 'campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'
shp = 'campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'
cat, old, sh = [json.load(open(p)) for p in (catp, sp, shp)]
cs = cat['generators']; A = matrix(ZZ, old['NS_class_matrix'])
G = matrix(ZZ, cat['primitive_NS_Gram']); h = vector(ZZ, sh['hyperplane_NS_coordinates'])
relation = vector(ZZ, 192); relation[0] = relation[41] = 1
relation[35] = relation[45] = -1
assert relation*A == 0
assert relation not in matrix(ZZ, old['relation_basis']).row_module()
support = [0, 41, 29, 39]
assert A[29]+A[35] == 2*h and A[39]+A[45] == 2*h
assert sum((A[i] for i in support), vector(ZZ, 18)) == 4*h
assert h*G*h == 2 and [A[i]*G*h for i in support] == [2]*4

Q = PolynomialRing(QQ, 'w'); w = Q.gen()
p = Q(sage_eval(cs[0]['coefficient_field']['g_polynomial'], locals={'w':w}))
g0 = QQbar(AA.polynomial_root(p, RIF(-62,-61)))
g2 = QQbar.polynomial_root(p, CIF(RIF('-.461','-.459'),RIF('-.142','-.141')))
g3 = g2.conjugate()
# Each root is retained as an exact algebraic number. No primitive compositum.
algebraics = [g0,g2,g3,QQbar(I),QQbar.zeta(3)]
C = PolynomialRing(QQ, ['g0','g2','g3','ii','zz3'])
cg0,cg2,cg3,ci,cz = C.gens()
J = C.ideal([p(cg0),p(cg2),p(cg3),ci**2+1,cz**2+cz+1])
S = PolynomialRing(C, ['t','u','z','V']); t,u,z,V = S.gens()
root_symbols = {0:cg0,2:cg2,3:cg3}

def reduced(f):
    return S({e:J.reduce(a) for e,a in f.dict().items()})

equations = {}
for index in support+[35,45]:
    f = cs[index]['coefficient_field']; g = root_symbols[f['g_root_index']]
    c = -sage_eval(f['c_equation'], locals={'g':g,'c':C(0)})
    env = dict(g=g,c=c,ii=ci,zz3=cz,t=t,u=u,z=z,V=V)
    q,b = [reduced(S(sage_eval(s,locals=env))) for s in cs[index]['ideal_generators']]
    assert q.monomial_coefficient(u*u)==1 and b.monomial_coefficient(V)==1
    equations[index]=(q,b)
    print('symbolic equations',index,flush=True)

monomials = [t**a*u**b*z**(4-a-b) for a in range(5) for b in range(5-a)]+[V*t,V*u,V*z]
rows=[]; row_labels=[]
for index in support:
    q,b=equations[index]; Q0=u*u-q; B=V-b; remainders=[]
    for monomial in monomials:
        f=monomial(V=B); nf=S(0)
        for e,a in f.dict().items():
            et,eu,ez,ev=e; assert ev==0
            nf+=a*t**et*z**ez*u**(eu%2)*Q0**(eu//2)
        remainders.append(reduced(nf))
    exps=sorted(set(e for f in remainders for e in f.exponents()))
    for e in exps:
        rows.append([f.monomial_coefficient(S.monomial(*e)) for f in remainders])
        row_labels.append({'catalog_index':index,'remainder_monomial':list(map(int,e))})
    print('restriction rows',index,len(exps),flush=True)

precision=512
BIF=ComplexIntervalField(precision)
values=[BIF(a) for a in algebraics]
interval_rows=[[BIF(a(*values)) for a in row] for row in rows]
approx=np.array([[complex(a.center()) for a in row] for row in interval_rows])
# Pivot choices are heuristic only; the subsequent interval proof is exact.
_,_,rp=qr(approx.T,pivoting=True,mode='economic')
chosen_rows=list(map(int,rp[:17]))
_,_,cp=qr(approx[chosen_rows,:],pivoting=True,mode='economic')
chosen_columns=list(map(int,cp[:17]))
N=[[interval_rows[i][j] for j in chosen_columns] for i in chosen_rows]
swaps=0; pivots=[]; det=BIF(1)
for j in range(17):
    possible=[i for i in range(j,17) if not N[i][j].contains_zero()]
    assert possible, ('unresolved interval pivot',j)
    pivot=max(possible,key=lambda i:abs(complex(N[i][j].center())))
    if pivot!=j:
        N[j],N[pivot]=N[pivot],N[j];swaps+=1
    a=N[j][j]; pivots.append(str(a));det*=a
    for i in range(j+1,17):
        ratio=N[i][j]/a
        for k in range(j+1,17):N[i][k]-=ratio*N[j][k]
        N[i][j]=BIF(0)
if swaps%2:det=-det
assert not det.contains_zero()
omitted=next(j for j in range(18) if j not in chosen_columns)
selected=[[str(a) for a in rows[i]] for i in chosen_rows]

def pin(p):
    b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())

output={
 'schema':'Theory416InverseSectionCofactor-v1','status':'CERTIFIED_MINOR_WITH_GEOMETRIC_UPPER_BOUND',
 'automatic_promotions':0,'native_composable':False,
 'inputs':[pin(p) for p in (catp,sp,shp,__file__)],
 'first_origin':'Internal inverse-section question; source-independent cofactor implementation.',
 'relation':list(map(int,relation)),'effective_support':support,
 'ordinary_quartic_and_V_linear_basis':list(map(str,monomials)),
 'coefficient_ring':str(C),'coefficient_relations':list(map(str,J.gens())),
 'algebraic_places':[
  {'symbol':str(s),'exact_descriptor':str(a),'certified_interval':str(v)}
  for s,a,v in zip(C.gens(),algebraics,values)],
 'restriction_matrix_dimensions':[len(rows),18],
 'restriction_matrix':[[str(a) for a in row] for row in rows],
 'row_labels':row_labels,'selected_row_indices':chosen_rows,
 'certified_minor_column_indices':chosen_columns,'cofactor_nonzero_index':omitted,
 'certified_minor':{'precision_bits':precision,'determinant_interval':str(det),'zero_excluded':True,'pivots':pivots},
 'exact_numerator_DAG':{
  'matrix':selected,'coefficient_j':'(-1)^j det(matrix with column j removed), j=0,...,17',
  'numerator':'sum_j coefficient_j * ordinary_quartic_and_V_linear_basis[j]',
  'coefficient_specialization':'Evaluate the five symbols at the exact retained algebraic places, not at arbitrary roots.'},
 'exact_denominator_DAG':{'product':[str(equations[i][0]) for i in [35,45]],'catalog_projection_indices':[35,45]},
 'proof_obligations_discharged_by_written_argument':[
  'Actual pinned NS relation on the smooth complex K3 and Picard injectivity give O(E)=O(4H).',
  'The complete 18-dimensional weighted section space has a one-dimensional kernel under restriction to E, since H0(O)=C.',
  'Certified nonzero minor gives selected-row rank17. Cofactors give the same full restriction kernel.',
  'Four distinct prime conics have total H-degree8; the nonzero section of4H has exactly these components with multiplicity1, including infinity.',
  'Denominator has the two previously proved sheet pairs. Subtracting its divisor gives the displayed missing relation.'],
 'limits':['No expanded primitive coefficient field is computed.','No claim that all174 relation functions have been instantiated.','No original312 construction or global marking follows.','Written geometric upper bound is essential; no numerical residual is promoted to an algebraic identity.']}
(D/'inverse-section-cofactor-v1.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({'status':output['status'],'rows':len(rows),'minor_zero_excluded':True,'nonzero_cofactor_index':omitted}),flush=True)
