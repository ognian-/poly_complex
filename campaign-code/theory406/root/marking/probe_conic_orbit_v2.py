"""Actual geometric automorphisms of the fixed surface, not a lattice search."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,runpy
D=Path(__file__).parent
# The already certified comparison computes matrices and the common chosen embedding.
ns=runpy.run_path(str(D/'compare_conic_marking_v1.py'))
C=ns['C'];Bf=ns['B'];ii=ns['ii'];emb=ns['emb'];K=ns['K'];g=K.gen();M=ns['M'];G=ns['G'];anti=ns['anti'];matrices=ns['matrices']
old=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'));s=old['ordered_sections'][3]
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'));W0=PolynomialRing(QQ,'w');cp=PolynomialRing(K,'c')(s['selected_c_factor']);c=-cp[0];v={'g':g,'c':c}
for key,rule in models[s['model']]['coordinates'].items():v[key]=W0(rule['g_polynomial'])(g)*c**rule['c_power']
Q=PolynomialRing(QQ,names=('t','z'));t,z=Q.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z);J=Q.ideal([P.derivative(t),P.derivative(z)])
Hb=P.derivative(t,2)*P.derivative(z,2)-P.derivative(t,z)**2;hb=J.reduce(Hb);mon=hb.monomials()[0]
weights=[]
for j in range(9):
 red=J.reduce(t**j*z**(8-j));rat=red.monomial_coefficient(mon)/hb.monomial_coefficient(mon);assert red==rat*hb;weights.append(rat)
# Exact homogeneous automorphism identities. Complex constants enter as square roots.
assert P(2*z,t)==8*P and P(-t,z)==-P
R=PolynomialRing(C,names=('t','z'));t,z=R.gens();rt2=C(2).sqrt();z3=(2*C.pi()*ii/3).exp()
A0=emb(v['a'])*t*t+emb(v['b'])*t*z+emb(c)*z*z
B0=emb(v['d'])*t**3+emb(v['e'])*t*t*z+emb(v['f'])*t*z*z+emb(g)*z**3
def sigma(A,B):return z3**2*A,B
def gg(A,B):return -A(-t,z),-ii*B(-t,z)
def hh(A,B):return 2*A(z,t/2),2*rt2*B(z,t/2)
def ratio(p):return sum(C(weights[j])*p.monomial_coefficient(t**j*z**(8-j)) for j in range(9))
rows=[];seen=set();Minv=M.inverse()
for modelid in [0,1]:
 model=models[modelid];poly=W0(model['g_polynomial']);roots=sorted(poly.roots(QQbar,multiplicities=False),key=lambda q:(q.real(),q.imag()))
 for rootindex,root in enumerate(roots):
  gv=C(root)
  if modelid==0:
   cv=PolynomialRing(C,'G')([C(q)for q in (-cp[0]).polynomial().list()])(gv)
  else:cv=C((root*root).nth_root(3))
  vals={'g':gv,'c':cv}
  for key,rule in model['coordinates'].items():vals[key]=PolynomialRing(C,'G')(W0(rule['g_polynomial']).list())(gv)*cv**rule['c_power']
  baseA=vals['a']*t*t+vals['b']*t*z+cv*z*z
  baseB=vals['d']*t**3+vals['e']*t*t*z+vals['f']*t*z*z+gv*z**3
  assert all(q.contains_zero()for q in (baseB*baseB-baseA**3-t*z*(t*t-z*z)*(t*t-4*z*z)).coefficients())
  for hpower in [0,1]:
   for gpower in range(4):
    for spower in range(3):
     A,B=baseA,baseB
     for _ in range(hpower):A,B=hh(A,B)
     for _ in range(gpower):A,B=gg(A,B)
     for _ in range(spower):A,B=sigma(A,B)
     W=B.derivative(t)*A.derivative(z)-B.derivative(z)*A.derivative(t)
     targets={b:vector(C,[2*C.pi()*ii*25*ratio((1 if b==1 else -A)*t**a*z**(6-a-b)*W) for a in range(4)])for b in [1,3]}
     rhs=vector(Bf,[x.real()for x in targets[1]]+[x.imag()for x in targets[1]])
     co=Minv*rhs;ints=[]
     for q in co:
      lo=ceil(q.lower());hi=floor(q.upper());assert lo==hi
      ints.append(ZZ(lo))
     vv=vector(ZZ,ints);assert vv*G*vv==-4
     assert all(x.contains_zero()for b in[1,3]for x in matrices[b]*vv-targets[b])
     if tuple(ints)in seen:continue
     seen.add(tuple(ints))
     rows.append(dict(seed=dict(model=modelid,root_index=rootindex,g_polynomial=str(poly),g_isolating_rectangle=str(root.interval(CIF)),c_choice='literal selected linear factor'if modelid==0 else'principal algebraic cube root of g²'),word=dict(h=hpower,g=gpower,sigma=spower,application_order='h then g then sigma'),anti_coordinates=list(map(int,vv)),original16=list(map(int,vv*matrix(ZZ,ns['sym']['anti_basis_original16']))),period_coordinate_intervals=list(map(str,co)),norm=-4,both_characters_verified=True))
 print('MODEL',modelid,'distinct actual conic classes',len(rows),'rank',matrix(ZZ,[r['anti_coordinates']for r in rows]).rank(),flush=True)
V=matrix(ZZ,[r['anti_coordinates']for r in rows]);smith=list(V.smith_form()[0].diagonal());rank=V.rank();index=prod(abs(a)for a in smith if a)
L=V.row_module();basis=matrix(ZZ,L.basis());change=V.solve_left(basis) if False else None
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory406ActualConicGeometricOrbit-v2',automatic_promotions=0,status='PASS',base_comparison=pin(D/'actual-conic-original-marking-v1.json'),
 automorphisms=dict(sigma='(t,u,z,V)->(t,zeta3*u,z,V)',g='(t,u,z,V)->(-t,i*u,z,-i*V)',h='(t,u,z,V)->(2*z,sqrt2*u,t,2*sqrt2*V)'),
 coefficient_embedding='Each seed g is an exact algebraic root selected by its isolating rectangle; c is the literal linear factor (model0) or principal algebraic cube root of g² (model1). i positive imaginary, sqrt2 positive, zeta3=exp(2pi i/3). All roots realized in one complex algebraic closure.',
 equations='Each actual image is (u²+A_word(t,z),V-B_word(t,z)); sigma:(A,B)->(zeta3² A,B); g:(A,B)->(-A(-t,z),-i B(-t,z)); h:(A,B)->(2A(z,t/2),2sqrt2 B(z,t/2)).',
 cycles=rows,orbit_count=len(rows),marked_anti_rank=int(rank),Smith=list(map(int,smith)),span_index=int(index),full_anti8_integrally_generated=rank==8 and index==1,
 span_basis=[list(map(int,r))for r in basis.rows()],all_norms_minus_four=True,all_both_characters_verified=True,
 named_old_eight_joint_embedding_identified=False,full_compact_NS_identified=False,
 authority='Certified coordinates of actual geometric images, conditional only on independent review of the common residue/Pham normalization. No guessed lattice isometry.',
 residual='Compare the historical eight Hensel-labelled branches with this common complex embedding; determine remaining invariant NS and compact gluing.')
(D/'actual-conic-orbit-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual conic orbit',len(rows),'rank',rank,'Smith',smith,'index',index,flush=True)
