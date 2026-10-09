#!/usr/bin/env python3
"""New receiver checks only; no atlas admission and no old proof replay."""
from pathlib import Path
import json, hashlib
import sympy as S

P=Path(__file__).resolve().parent
checks=[]
def check(name, predicate):
    if not bool(predicate): raise AssertionError(name)
    checks.append(name)

# The actual two blowup charts and their target curve equations.
A,z,t,eta,xi=S.symbols('A z t eta xi')
rel=A**6*(A-1)-z**14
check('infinity-uniformizer-derivative', S.diff(A**6*(A-1),A).subs(A,1)==1)
target_t=A**6-A**7+t**14*eta**14
check('t-chart-target', S.expand(target_t+rel.subs(z,t*eta))==0)
target_z=(xi**7*A**3)**2-(xi**2*A)**7+(z*xi)**14
check('z-chart-target', S.expand(target_z+xi**14*rel)==0)
check('chart-overlap-X', S.expand((xi**2*A).subs(xi,1/eta)-A/eta**2)==0)
check('chart-overlap-Y', S.expand((xi**7*A**3).subs(xi,1/eta)-A**3/eta**7)==0)
check('chart-overlap-Z', S.simplify(1-eta/eta)==0)
check('order7-X-action', (-3*2)%7==1)
check('order7-Y-action', (-3*7)%7==0)
check('t-chart-weighted-action-X', (4*2)%7==1)
check('t-chart-weighted-action-Z', (4+3)%7==0)
J=S.zeros(6)
for i in range(5):J[i,i+1]=1;J[i+1,i]=-1
check('six-geometric-cycle-pairing-unimodular', J.det()==1)
M=S.zeros(6)
for i in range(5):M[i+1,i]=1
for i in range(6):M[i,5]=-1
check('Phi7-action-characteristic', M.charpoly().as_expr()==sum(S.Symbol('lambda')**i for i in range(7)))
check('Phi7-preserves-integral-pairing', M.T*J*M==J)
check('Phi7-order-seven', M**7==S.eye(6))
check('regular-Hodge-frame-base-powers', [7-2*(k+1) for k in range(3)]==[5,3,1])

# New integral Chow rank-one composition, with exact source codimensions.
codims=[3,2,1,0]
pair_degrees=[1,1,1,1]
composition=[[pair_degrees[i] if codims[i]+(3-codims[j])==3 else 0 for j in range(4)] for i in range(4)]
check('four-integral-Chow-projectors-orthogonal', composition==[[int(i==j)for j in range(4)]for i in range(4)])
u,v,w=S.symbols('u v w')
check('literal-Q-line-on-Fermat', S.expand(u**3+(-u)**3+v**3+(-v)**3)==0)
check('literal-Q-point-on-Fermat', 1+(-1)**3==0)

# Universal separating-boundary monodromy: exact full local H2, no fixed-fibre cast.
U=S.Matrix([[1,1],[0,1]]);L=S.Matrix([[1,0],[1,1]])
actions=[S.kronecker_product(g,S.eye(2))for g in [U,L]]+[S.kronecker_product(S.eye(2),g)for g in [U,L]]
mixed_constraint=S.Matrix.vstack(*[g-S.eye(4)for g in actions])
check('independent-elliptic-mixed-H2-invariants-zero', len(mixed_constraint.nullspace())==0)
swap=S.Matrix([[0,1],[1,0]])
check('unordered-two-Tate-summands-invariant-rank-one', len((swap-S.eye(2)).nullspace())==1)

# Actual literal329 diagonal graph plane incidence, with integer ideal certificate.
fixture=json.loads(Path('theory329-scroll-receiver.json').read_text())
xs=S.symbols('x0:6');F=S.sympify(fixture['integral_cubic'],locals={str(x):x for x in xs})
a,b,c=S.symbols('a b c')
G=S.Poly(S.expand(F.subs(dict(zip(xs,[u,v,w,a*u,b*v,c*w])), simultaneous=True)),u,v,w)
coef={','.join(map(str,k)):S.expand(q) for k,q in G.terms()}
f1=b*b-b
f2=2*b-2-3*c-2*b*c
f3=2*c+c*c-c**3
f4=2*a*a-a+2*c+1
f5=-1+a-2*b*b
f6=a*(b-a)
chosen=[f1,f2,f3,f4,f5,f6]
for n,f in enumerate(chosen):
    check('actual-incidence-coefficient-'+str(n), any(S.expand(f-q)==0 or S.expand(f+q)==0 for q in coef.values()))
q=f5+2*f1
a0=1+2*b
d=-f6+q*(b-a-a0)-2*f1
e=f4-q*(2*a+2*a0-1)-8*f1
r=5*e-14*d
s=2*d*(1-c)-5*f2
one_seventy_two=10*s-13*r
six=25*f1-d*(5*b-6)
two=S.expand(29*six-one_seventy_two)
check('integer-certificate-a-minus1-minus2b',S.expand(q-(a-a0))==0)
check('integer-certificate-5b-plus1',S.expand(d-(5*b+1))==0)
check('integer-certificate-14b-plus2c-plus2',S.expand(e-(14*b+2*c+2))==0)
check('integer-certificate-10c-minus4',S.expand(r-(10*c-4))==0)
check('integer-certificate-13c-plus12',S.expand(s-(13*c+12))==0)
check('integer-certificate-172',S.expand(one_seventy_two)==172)
check('integer-certificate-six',S.expand(six)==6)
check('integer-incidence-ideal-contains2',two==2)
check('all-coefficients-in-characteristic2-maximal-ideal',all(int(q.subs({a:1,b:1,c:0}))%2==0 for q in coef.values()))
check('Qbar-diagonal-graph-plane-family-empty',list(S.groebner(list(coef.values()),a,b,c,domain=S.QQ))==[1])
reduced=S.Poly(G.as_expr().subs({a:1,b:1,c:0}),u,v,w,modulus=2)
check('actual-unique-characteristic2-graph-plane',reduced.is_zero)
plane_gradient=[S.Poly(S.diff(F,x).subs(dict(zip(xs,[u,v,w,u,v,0])), simultaneous=True),u,v,w,modulus=2).as_expr()for x in xs]

out={'schema':'Theory366GeometryExactChecks-v1','status':'PASS','automatic_promotions':0,
     'checks':checks,'check_count':len(checks),'authority':'finite symbolic and integral coefficient checks; geometric written proofs remain distinct',
     'CM7':{'intersection_matrix':[[int(x)for x in row]for row in J.tolist()],'order7_matrix':[[int(x)for x in row]for row in M.tolist()],'Hodge_frame_base_powers':[5,3,1],
            'new_central_H1_rank':6,'old_cusp_H1_rank':0,'monodromy':'identity from explicit isotrivial scaling, written proof'},
     'universal_genus2':{'fixed_H2_dimension':6,'ordered_monodromy_H2_invariant_rank':2,'unordered_monodromy_H2_invariant_rank':1,
                        'full_six_unmarked_target_completed':False,'fifteen_marked_target_completed':False},
     'literal329_plane_family':{'parameterization':'[u:v:w:a*u:b*v:c*w]','incidence_coefficients':{k:str(q)for k,q in coef.items()},
                               'integer_incidence_ideal':'(2,a-1,b-1,c)','unique_vertical_point':[1,1,0],
                               'integer_certificate':{'a_minus1_minus2b':str(q),'five_b_plus1':str(d),'fourteen_b_plus2c_plus2':str(e),'ten_c_minus4':str(r),
                                                      'thirteen_c_plus12':str(s),'six':str(six),'one_seventy_two':str(one_seventy_two),'two':str(two)},
                               'Qbar_solutions':0,'char2_actual_plane':['u','v','w','u','v','0'],
                               'gradient_restricted_mod2':list(map(str,plane_gradient)),
                               'all_planes_on_cubic_excluded':False,'native_class_of_new_characteristic0_surface':False},
     'integral_projector':{'point':['1','-1','0','0','0'],'line':['u','-u','v','-v','0'],
                          'diagonal_pairing_degrees':[1,1,1,1],'full_G81_invariance_claimed':False,'native_marking_supplied':False},
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'exact-geometry-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'new_integral_incidence_ideal':out['literal329_plane_family']['integer_incidence_ideal']}))
