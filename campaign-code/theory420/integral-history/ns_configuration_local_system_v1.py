"""Actual fullNS cover intersection supplies a configuration local coefficientoracle."""
from sage.all import *
from pathlib import Path
from random import Random
import json,gzip,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz');z=json.load(gzip.open(p,'rt'));J=matrix(ZZ,z['cover']['intersection']);L=matrix(ZZ,z['anti_H1_rows']);assert J.nrows()==98 and J.det()==1 and L*J*L.T==matrix(ZZ,z['anti_intersection'])
r=json.load(open('campaign-code/theory419/integral-history/ns-prym-heisenberg-v1.json'));a,b=[vector(ZZ,v)for v in r['ambient_H1_marks']];assert a*J*b==2
class Local:
 def __init__(self,prime):
  if type(prime)is not int or prime<3 or not is_prime(prime):raise ValueError('oddprimefieldrequired')
  self.p=prime;self.n=98
 def el(self,k,x):
  if type(k)is not int or len(x)!=self.n or any(type(v)is not int for v in x):raise ValueError('genuineintegercentraland98actualmarkcoordinates')
  return(k%self.p,tuple(v%self.p for v in x))
 def mul(self,u,v):
  k,x=u;l,y=v;return((k+l+int(vector(ZZ,x)*J*vector(ZZ,y)))%self.p,tuple((s+t)%self.p for s,t in zip(x,y)))
 def inv(self,u):return((-u[0])%self.p,tuple(-x%self.p for x in u[1]))
 def act(self,g,basis):return self.mul(g,basis)
rows=[];rng=Random(42089)
for prime in [5,7]:
 H=Local(prime);zero=H.el(0,[0]*98);aa=H.el(0,list(map(int,a)));bb=H.el(0,list(map(int,b)));comm=H.mul(H.mul(H.mul(aa,bb),H.inv(aa)),H.inv(bb));assert comm==H.el(4,[0]*98)
 for _ in range(70):
  u,v,w=[H.el(rng.randrange(-7,8),[rng.randrange(-2,3)for i in range(98)])for _ in range(3)]
  assert H.mul(H.mul(u,v),w)==H.mul(u,H.mul(v,w))
  assert H.act(H.mul(u,v),w)==H.act(u,H.act(v,w)) and H.act(H.inv(u),H.act(u,w))==w
 rows.append(dict(prime=prime,regular_module_rank=str(prime**99),selected_pair_commutator=comm[0],group_and_regular_action_checks=70,central_generator_action_nontrivial=True))
assert rows[0]['selected_pair_commutator']!=2
hostile=0
for f in [lambda:Local(2),lambda:Local(9),lambda:Local(5).el(0,[0]*97),lambda:Local(5).el(True,[0]*98)]:
 try:f()
 except ValueError:hostile+=1
 else:raise AssertionError('guard')
out=dict(schema='Theory420ActualNSConfigurationLocalSystem-v1',status='PASS-SOURCE-SCOPED-ACTUAL-GEOMETRIC-LOCAL-COEFFICIENT',automatic_promotions=0,source='Blanchet2401.04477v3 Proposition1, equations2and3; bodyreadfromfrozen419HTML beforeimplementation.',actual_surface='Removeoneopendiskfromactualrootgenus49NScompactcover, retaining98markedH1cycles andcupJ. Forn>=2 composeB_n(surface)→Heis(Z,J)→Heis(Fp,J) withtheleftregularrepresentationoverZ.',input=dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),definition='Heis(Fp,J)={(k,x)} with(k,x)(l,y)=(k+l+xJy,x+y). W=Z[Heis(Fp,J)], rankp^99. BasisactionL_g e_h=e_(gh) isrepresented byexactlabeloracle; largematrixnotmaterialized.',rows=rows,hostile_rejections=hostile,selected_anti_pair=r['actual_anti_basis_pair'],cover_intersection=2,Heisenberg_commutator=4,not_Prym_half_pairing=True,source_variance='ThecoverchaincomplexisrightZ[Heis] andW isleftmodule; localchains tensoroverZ[Heis].SourceBMcompressiontheoremrequires theactualribbonthickening andn>=2; ordinaryconfigurationhomotopy isnotidentified.',remaining='Compute actualtwistedconfigurationchains/tethersandBMhomology for thisreceiver; originalV/K/L/16signs/84/175maps aredistinct. Newlocalcoefficient exists onactualNSpuncturedsurface, but nointegralidentificationwithoriginalWork2, or nativefinite-size matrixport.')
(D/'ns-configuration-local-system-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualNS configlocalcoefficient, factor4, primes5,7')
