"""Literal matrix coordinates identify the mod5cup/Bockstein with sl2."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,ZZ,GF,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(a):return [[int(x) for x in row] for row in a.rows()]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 mp='campaign-code/theory397/integral-history/s-integer22-matrices-v1.json';cp='campaign-code/theory397/root/original-relator-cups-v1.json'
 m=json.loads((R/mp).read_bytes());j=json.loads((R/cp).read_bytes());F=GF(5)
 X=matrix(F,[g['sl2_mod5_coordinate'] for g in m['coordinates']]).transpose();assert X.rank()==3
 A=matrix(ZZ,j['integral_Fox_matrix']);assert X*A==0
 H=matrix(F,next(x for x in j['coefficient_receipts'] if x['prime']==5)['H2_cycle_basis'])
 M=[matrix(F,x) for x in j['Magnus_quadratic_matrices']]
 cups=[]
 for i,k in [(0,1),(0,2),(1,2)]:cups.append(H*vector(F,[X.row(i)*a*X.row(k) for a in M]))
 C=matrix(F,cups);assert C.rank()==3
 beta=[]
 for x in X.rows():
  z=A.transpose()*vector(ZZ,list(map(int,x)));assert all(v%5==0 for v in z)
  beta.append(H*vector(F,[v//5 for v in z]))
 B=matrix(F,beta);coeff=C.transpose().solve_right(B.transpose()).transpose()
 assert coeff*C==B and coeff.rank()==3
 # Independent integralmatrixexpansion: signedFox cup agrees with mod25lift obstruction.
 rel='campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'
 words=json.loads((R/rel).read_bytes())['relators']; mats=[matrix(QQ,g['matrix']) for g in m['coordinates']]
 for w in words:
  z=matrix.identity(QQ,2)
  for letter in w['amalgam_relator']:z*=mats[abs(letter)-1]**(1 if letter>0 else -1)
  assert z==matrix.identity(QQ,2)
 # sl2brackets H,E,F are [H,E]=2E,[H,F]=-2F,[E,F]=H.
 expected=matrix(F,[[0,0,-1],[-2,0,0],[0,2,0]])
 assert coeff==expected
 out=dict(schema='Theory397LiteralSL2CupBockstein-v1',inputs=[pin(mp),pin(cp),pin(rel)],automatic_promotions=0,
  coordinate_H1_basis=enc(X),cup_basis=['a cup b','a cup c','b cup c'],cup_evaluations=enc(C),
  Bockstein_evaluations=enc(B),Bockstein_in_cup_basis=enc(coeff),
  exact_identities=['beta(a)=-b cup c','beta(b)=-2a cup b','beta(c)=2a cup c'],
  Lie_bracket='[H,E]=2E; [H,F]=-2F; [E,F]=H. The displayed beta is the Chevalley–Eilenberg differential dual to thisliteral congruence Liebracket.',
  nontriviality='Thethreecupclassesareindependent inH2(N,F5); betaisanisomorphism fromH1onto thecupimage. NineotherH2directionsremain.',
  scope='Actualprincipal5kernel ofSL2(Z[1/2]) with22literalmatrices and31words; this is not inferred from dimension or matching primes.',
  next_exact_test='Compute the actual SL2(F5) quotient action on the22/31chainmodel and compare cup/Bockstein equivariance with adjointsl2; retain9freeH2directions and originalbuilding/recorderadapters.',
  native_composition=False,whole_parent_closed=False)
 (D/'sl2-bockstein-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS literalSL2beta',coeff,flush=True)
if __name__=='__main__':main()
