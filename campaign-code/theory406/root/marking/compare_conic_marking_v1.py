"""Certified coordinates of one actual conic; no arbitrary lattice isometry.

Existence and integrality of d=R-h in the literal anti8 are independent inputs.
Intervals isolate its unique integer vector; norm, symmetry and C provide controls.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,re
D=Path(__file__).parent; C=ComplexBallField(1024); B=RealBallField(1024); ii=C.gen(0)
def parse(s):
 m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
 if m:return C(B(m[1]))+ii*C(B(m[2]))
 return C(B(s))
def beta3(a,b,c):return B(a).gamma()*B(b).gamma()*B(c).gamma()/B(a+b+c).gamma()
res=json.load(open(D/'actual-conic-residue-v1.json'))
sym=json.load(open('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'))
anti=matrix(ZZ,sym['anti_basis_original20']); G=matrix(ZZ,sym['anti_Gram'])
W=PolynomialRing(QQ,'w');w=W.gen();poly=W(res['coefficient_field']['g_minpoly'])
ga=min(a for a in poly.roots(AA,multiplicities=False) if a>0)
K=NumberField(poly,'g'); g=K.gen();emb=K.hom([C(ga)],C,check=False)
z5=(2*C.pi()*ii/5).exp();z6=(2*C.pi()*ii/6).exp()
matrices={};targets={};transports=[]
for b in [1,3]:
 fn=D/('original-character-b'+str(b)+'-transport-v2.json')
 tr=json.load(open(fn));U=matrix(C,[[parse(s) for s in row]for row in tr['matrix']]);assert not U.det().contains_zero()
 phase=(C.pi()*ii*QQ(2-b)/6).exp()
 P1=matrix(C,4,20,lambda j,k:phase*beta3(QQ(j+1)/5,QQ(b+1)/6,QQ(1)/2)/30*(z5**((j+1)*(k//5+1))-z5**((j+1)*(k//5)))*(z6**((b+1)*(k%5+1))-z6**((b+1)*(k%5)))*(-2))
 Red=matrix(QQ,[[QQ(s)for s in row] for row in res['residue_to_character_matrices'][str(b)]])
 matrices[b]=matrix(C,Red)*U*P1*anti.transpose()
 vals=[r for r in res['conic_periods'] if r['b']==b]
 targets[b]=vector(C,[2*C.pi()*ii*emb(K(r['period_over_2pi_i']))for r in vals])
 transports.append(dict(path=str(fn),bytes=fn.stat().st_size,sha256=sha256(fn.read_bytes()).hexdigest()))
M=matrix(B,8,8,lambda i,j:matrices[1][i%4,j].real() if i<4 else matrices[1][i%4,j].imag())
v=vector(B,[x.real()for x in targets[1]]+[x.imag()for x in targets[1]])
assert not M.det().contains_zero()
coords=M.solve_right(v)
ints=[];isolated=True
for q in coords:
 lo=ceil(q.lower());hi=floor(q.upper())
 if lo!=hi:isolated=False
 ints.append(int(lo))
ival=vector(ZZ,ints)
checks=dict(unique_integer_in_each_interval=isolated,
 norm_minus_four=bool(ival*G*ival==-4),
 b1_residual_contains_zero=all(x.contains_zero()for x in matrices[1]*ival-targets[1]),
 independent_b3_residual_contains_zero=all(x.contains_zero()for x in matrices[3]*ival-targets[3]))
success=all(checks.values())
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
o=dict(schema='Theory406ActualConicOriginalMarking-v1',automatic_promotions=0,status='PASS' if success else 'FAILED-CANDIDATE-NO-PROMOTION',
 residue=pin(D/'actual-conic-residue-v1.json'),transports=transports,anti_lattice=pin('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'),
 determinant=str(M.det()),coordinate_intervals=list(map(str,coords)),candidate_anti_coordinates=ints,
 exact_original20=list(map(int,ival*anti)),exact_original16=list(map(int,ival*matrix(ZZ,sym['anti_basis_original16']))),
 candidate_norm=int(ival*G*ival),checks=checks,
 proof='Independent integral existence of this conic d=R-h in anti8 plus certified nonsingular period comparison and coordinate isolation. b3 is a separate character consistency control; the exact geometric-to-residue formula still requires independent review.',
 ordered_conic_index=3,complex_embedding=res['complex_embedding'],joint_eight_marking=False,historical_unspecified_orientation_resolved=False,full_compact_marking=False)
(D/'actual-conic-original-marking-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print(o['status'],'coords',ints,'norm',o['candidate_norm'],'checks',checks,flush=True)
