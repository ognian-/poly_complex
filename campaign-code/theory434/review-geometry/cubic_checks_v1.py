from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
raw=json.load(open('campaign-code/theory433/geometry/cubic-regular-chart-output-v1.json'));out=json.load(open('campaign-code/theory434/geometry/cubic-boundary-flat-output-v1.json'))
A=PolynomialRing(QQ,8,'a');AF=A.fraction_field();N=matrix(AF,[[AF(s)for s in r]for r in raw['basis_matrix']]);B=PolynomialRing(QQ,2,names=('s','b'));s,b=B.gens();BF=B.fraction_field();pt=[b,0,0,0,s-QQ(1)/3,0,0,-1];T=PolynomialRing(BF,6,'x',order='degrevlex');mons=list(T.monomials_of_degree(2));nn=matrix(BF,[[c.numerator()(*pt)/c.denominator()(*pt)for c in r]for r in N]);I=T.ideal([sum(c*m for c,m in zip(r,mons))for r in nn]);G=[T(f)for f in out['groebner_basis']]
assert all(f.lc()==1 for f in G)
inputden=lcm(B(c.denominator())for row in nn for c in row);assert inputden(0,0)
assert all(f.reduce(G)==0 for f in I.gens())
# Receiver independent algebra routine reconstructs ideal membership lifts and denominators.
lifts=[f.lift(I)for f in G];assert all(sum(a*b for a,b in zip(row,I.gens()))==f for row,f in zip(lifts,G))
ld=lcm(B(c.denominator())for row in lifts for pol in row for c in pol.coefficients());assert ld(0,0)
for i in range(len(G)):
 for j in range(i):
  L=lcm(G[i].lm(),G[j].lm());S=(L//G[i].lm())*G[i]-(L//G[j].lm())*G[j]
  assert S.reduce(G)==0
(D/'cubic-checks-output-v1.json').write_text(json.dumps({'authority':'independent frozen-basis Buchberger, membership and denominator checks','six_monic_basis_elements':len(G),'input_denominator_at_base':str(inputden(0,0)),'lift_denominator_at_base_nonzero':True,'all_S_pairs_zero':True,'all_original_generators_reduce_zero':True,'scope':'actual two-parameter open neighborhood only','automatic_promotions':0},indent=2)+'\n');print('PASS six monic GB, all15S-pairs, original membership lifts and unit denominators')
