"""Original-marked tauplus/gminus conic differences via actual CI periods."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,re
D=Path(__file__).parent; CB=ComplexBallField(1024); RB=RealBallField(1024); ii=CB.gen(0)
def parse(s):
 m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
 return CB(RB(m[1]))+ii*CB(RB(m[2])) if m else CB(RB(s))
base=CyclotomicField(12,'zeta12'); zz=base.gen();T=PolynomialRing(base,'bb');bb=T.gen();L=base.extension(bb**3-3,'b');K=L.absolute_field('k');toL,fromL=K.structure();b=fromL(L.gen());imag=fromL(L(zz**3));z3=fromL(L(zz**4))
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);F=y**6+u**6-P
J=R.ideal([F.derivative(q)for q in R.gens()]);Hess=matrix(R,[[F.derivative(q,r)for r in R.gens()]for q in R.gens()]).det();hb=J.reduce(Hess);mon=hb.monomials()[0];hc=hb.monomial_coefficient(mon)
rows=[];values=[]
for fam in range(2):
 for k in range(3):
  c=(-K(1) if fam==0 else -b/3)*z3**k
  alpha=imag/c/(1 if fam==0 else 3)
  B=alpha*u*(t*t+(-2 if fam==0 else 2)*z*z)
  f1=c*u*u-t*z;f2=y**3-B;g2=y**3+B
  g1,rem=(F-f2*g2).quo_rem(f1);assert rem==0 and f1*g1+f2*g2==F
  Jac=matrix(R,[[v.derivative(q)for q in R.gens()]for v in [f1,g1,f2,g2]]).det()
  vals=[]
  for a in range(4):
   red=J.reduce(3*y*y*t**a*z**(6-a)*Jac);rat=red.monomial_coefficient(mon)/hc;assert red==rat*hb
   vals.append(K(625)/3*rat)
  rows.append(dict(family=fam,sigma_index=k,c=str(c),alpha=str(alpha),ideal=[str(f1),'V-('+str(B)+')'],periods_over_2pi_i=list(map(str,vals))))
  values.append(vals)
  print('residue',fam,k,flush=True)
X=PolynomialRing(QQ,'x');x=X.gen();f=prod(x-j for j in range(5));alpha=QQ(-1)/3;Red=[]
for a in range(4):
 q=(x-2)**a;r=(q/alpha*f.derivative().inverse_mod(f))%f;p,rem=(q-alpha*r*f.derivative()).quo_rem(f);assert rem==0;p-=r.derivative();assert p.degree()<=3;Red.append([alpha/2*p[j]for j in range(4)])
sym=json.load(open('campaign-code/theory405/root/marking/original-symmetry-lattice-v1.json'))
sec=json.load(open('campaign-code/theory405/root/marking/original-second-symmetry-v1.json'))
old=json.load(open('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json'))
plus=matrix(ZZ,sym['invariant_basis_original16']);gg=matrix(ZZ,sec['integral_action_in_tau_invariant_basis'])
A=(gg+identity_matrix(ZZ,8)).right_kernel().basis_matrix()*plus
assert A.nrows()==4
K16=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles']);G=matrix(ZZ,old['intersection_Gram']);A20=A*K16;AG=A20*G*A20.transpose()
per=json.load(open('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json'))
PP=matrix(CB,[[parse(v)for v in row]for row in per['literal_four_by_sixteen_periods']]);M0=matrix(CB,Red)*PP*A.transpose()
zemb=(2*CB.pi()*ii/12).exp();bemb=CB(RB(3)**(QQ(1)/3))
def emb(q):
 return sum((sum((CB(a)*zemb**j for j,a in enumerate(v.list())),CB(0)))*bemb**k for k,v in enumerate(toL(K(q)).list()))
Diff=matrix(ZZ,[[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,1,-1,0],[0,0,0,0,1,-1]])
VV=Diff*matrix(K,values);targets=matrix(CB,4,4,lambda j,k:2*CB.pi()*ii*emb(VV[k,j]))
Mr=matrix(RB,[list(map(lambda x:x.real(),r))for r in M0.rows()]+[list(map(lambda x:x.imag(),r))for r in M0.rows()])
Yr=matrix(RB,[list(map(lambda x:x.real(),r))for r in targets.rows()]+[list(map(lambda x:x.imag(),r))for r in targets.rows()])
from itertools import combinations
chosen=None
for ix in combinations(range(8),4):
 mm=Mr.matrix_from_rows(ix)
 if not mm.det().contains_zero():chosen=ix;break
assert chosen is not None
coords=mm.solve_right(Yr.matrix_from_rows(chosen));ints=[]
for q in coords.list():
 lo=ceil(q.lower());hi=floor(q.upper());assert lo==hi,(lo,hi,str(q));ints.append(ZZ(lo))
C=matrix(ZZ,4,4,ints).transpose();actual=C*A;actual20=C*A20
expected=matrix(ZZ,[[ -8,4,0,0],[4,-8,0,0],[0,0,-8,4],[0,0,4,-8]])
assert actual20*G*actual20.transpose()==expected
assert all(q.contains_zero()for q in (M0*C.transpose()-targets).list())
assert matrix(QQ,sec['original16_transcendental_projector'])*actual.transpose()==zero_matrix(QQ,16,4)
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory407OriginalTauPlusConicMarking-v1',status='PASS',automatic_promotions=0,conics=rows,source_method='Ordinary sextic degree3 cover;1812.03964v5 Theorem1.2; actual b0 residue with625/3 factor.',embedding='zeta12=exp(2pi*i/12), b=positive real cube root3', absolute_field_polynomial=str(K.polynomial()), absolute_generator_in_relative=str(toL(K.gen())),residue_to_omega=enc(matrix(QQ,Red)),primitive_basis_original16=enc(A),primitive_basis_original20=enc(A20),primitive_Gram=enc(AG),primitive_determinant=str(AG.det()),difference_matrix=enc(Diff),difference_coordinates_primitive=enc(C),difference_original16=enc(actual),difference_original20=enc(actual20),difference_Gram=enc(expected),integral_span_index=str(abs(C.det())),selected_real_rows=list(chosen),comparison_determinant=str(mm.det()),coordinate_intervals=enc(coords),all_period_residuals_contain_zero=True,proof_premise='Actual integral conic differences lift to affine primitive tauplus/gminus lattice; certified separating periods isolate exactintegercoordinates. Requires independent review.',inputs=[pin('campaign-code/theory407/geometry/tauplus-conics-output-v1.json'),pin('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json'),pin('campaign-code/theory405/root/marking/original-second-symmetry-v1.json')])
(D/'tauplus-conic-marking-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',C,'index',C.det(),flush=True)
