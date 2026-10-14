"""Transport actual divisor classes by the literal reciprocal surface symmetry.

Old period matrices are necessary inputs to this new action comparison. Their
construction is reused read-only; no old output is regenerated or credited.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
source = Path('campaign-code/theory406/root/marking/compare_conic_marking_v1.py')
prefix = source.read_text().split('v=vector(B,')[0]
ns = {'__file__': str(source)}
exec(compile(prefix, str(source), 'exec'), ns)
C, B, M, periods = ns['C'], ns['B'], ns['M'], ns['matrices']
ii = C.gen(0)
rt2 = C(2).sqrt()
z3 = (2*C.pi()*ii/3).exp()
read = lambda p: json.loads(Path(p).read_text())
pin = lambda p: dict(path=str(p), bytes=Path(p).stat().st_size,
                     sha256=sha256(Path(p).read_bytes()).hexdigest())
cat = read('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves']
old = read('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
glue = read('campaign-code/theory408/root/marking/integral-gluing-output-v1.json')
mixed = read('campaign-code/theory408/root/marking/mixed-orbit-output-v2.json')
sym = ns['sym']
Q = PolynomialRing(QQ, 'w'); w = Q.gen()
gp = Q(cat[0]['field']['g_polynomial'])
roots = {0: AA.polynomial_root(gp, RIF(-62, -61)),
         1: AA.polynomial_root(gp, RIF(-9/10, -8/10))}
Q2 = PolynomialRing(QQ, names=('T','Z')); T,Z = Q2.gens()
P = T*Z*(T*T-Z*Z)*(T*T-4*Z*Z)
assert P(2*Z,T) == 8*P
J = Q2.ideal(P.derivative(T), P.derivative(Z))
H = P.derivative(T,T)*P.derivative(Z,Z)-P.derivative(T,Z)**2
hb = J.reduce(H); mon = hb.monomials()[0]
weights = [J.reduce(T**j*Z**(8-j)).monomial_coefficient(mon)/hb.monomial_coefficient(mon)
           for j in range(9)]
R = PolynomialRing(C, names=('t','u','z','V')); t,u,z,V = R.gens()
def rho(poly):
    return sum(C(weights[j])*poly.monomial_coefficient(t**j*z**(8-j)) for j in range(9))

selected = []
rows = []
for row in cat[:24]:
    candidate = vector(QQ, row['anti_coordinates'])
    if matrix(QQ, rows+[candidate]).rank() > len(rows):
        selected.append(row); rows.append(candidate)
assert len(rows) == 8
images = []; receipts = []
for row in selected:
    g = C(roots[row['field']['g_root_index']])
    c = -sage_eval(row['field']['c_equation'], locals={'g':g,'c':C(0)})
    env = dict(g=g,c=c,ii=ii,rt2=rt2,zz3=z3,t=t,u=u,z=z,V=V)
    q = sage_eval(row['ideal_generators'][0], locals=env)
    sheet = V-sage_eval(row['ideal_generators'][1], locals=env)
    A = q-u*u
    AH = 2*A.subs({t:z,z:t/2})
    BH = 2*rt2*sheet.subs({t:z,z:t/2})
    W = BH.derivative(t)*AH.derivative(z)-BH.derivative(z)*AH.derivative(t)
    target = {b: vector(C,[2*C.pi()*ii*25*rho((1 if b==1 else -AH)*t**a*z**(6-a-b)*W)
                           for a in range(4)]) for b in [1,3]}
    rhs = vector(B,[v.real() for v in target[1]]+[v.imag() for v in target[1]])
    coords = M.solve_right(rhs)
    integers=[]
    for value in coords:
        lo,hi=ceil(value.lower()),floor(value.upper())
        assert lo==hi
        integers.append(ZZ(lo))
    result=vector(ZZ,integers)
    assert all(v.contains_zero() for b in [1,3] for v in periods[b]*result-target[b])
    images.append(result)
    receipts.append(dict(index=row['index'],source_anti=list(map(int,row['anti_coordinates'])),
                         image_anti=list(map(int,result)),coordinate_intervals=list(map(str,coords)),
                         both_characters_checked=True))
HA = matrix(QQ,rows).inverse()*matrix(QQ,images)
GA = matrix(QQ,sym['anti_Gram'])
assert HA*HA==1 and HA*GA*HA.transpose()==GA
anti22 = matrix(QQ,[r+[0,0] for r in sym['anti_basis_original20']])
G = matrix(QQ,old['original22_Gram'])
N = matrix(QQ,glue['primitive_NS_original22'])
tau = matrix(QQ,glue['tauplus_conic_original22'])
lines = matrix(QQ,glue['branch_lines_original22'])
bp=vector(QQ,[0]*20+[1,0]); h=vector(QQ,[0]*20+[1,1])
diff=matrix(QQ,[tau[0]-tau[1],tau[1]-tau[2],tau[3]-tau[4],tau[4]-tau[5]])
basis=anti22.stack(diff).stack(lines).stack(matrix(QQ,[bp]))
assert basis.rank()==18
# h maps first tau-family to the opposite sheet, and fixes the second family.
# The six plus-sheet branch lines are permuted by a -> 2/a, with 0 <-> infinity.
target= (HA*anti22).stack(diagonal_matrix(QQ,[-1,-1,1,1])*diff)
target=target.stack(matrix(QQ,[lines[1],lines[0],bp,lines[4],lines[3],lines[2]]))
HN=N.solve_left(basis).inverse()*N.solve_left(target)
GN=matrix(QQ,glue['primitive_NS_Gram'])
assert HN*HN==1 and HN*GN*HN.transpose()==GN
assert all(v in ZZ for v in HN.list())
orbit=matrix(QQ,[r['original22'] for r in mixed['orbit']])
transported=N.solve_left(orbit)*HN*N
known=matrix(QQ,mixed['basis_original22'])
new=span(ZZ,list(known.rows())+list(transported.rows())).basis_matrix()
index=sqrt(abs((new*G*new.transpose()).det()/GN.det()))
enc=lambda m:[[str(v) for v in row] for row in m.rows()]
out=dict(schema='Theory409ReciprocalConicTransportProbe-v1',status='PASS',automatic_promotions=0,
         geometric_automorphism='(t,u,z,V)->(2z,sqrt2*u,t,2sqrt2*V)',
         primitive_NS_action=enc(HN),anti_action=enc(HA),period_comparisons=receipts,
         transported_original22=enc(transported),known_plus_reciprocal_basis=enc(new),
         old_equation_index=4,new_equation_index=str(index),
         required_geometric_verification='Forward polynomial ideals and exact original class relation must be supplied before any new equation service is admitted.',
         inputs=[pin(source),pin('campaign-code/theory408/root/marking/mixed-orbit-output-v2.json'),
                 pin('campaign-code/theory408/root/marking/integral-gluing-output-v1.json')])
(D/'reciprocal-symmetry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS reciprocal surface action; equation index',index,flush=True)
