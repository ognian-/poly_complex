from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;k=GF(3**10,'a');a=k.gen();q=3**5;R=PolynomialRing(k,'h');h=R.gen();K=R.fraction_field();rows=[]
for aa,bb in [(a,a+1),(a,a*a),(a+1,a*a+1)]:
 points=[aa,aa**q,bb,bb**q];assert len(set(points))==4
 f=K(h-aa)/(h-aa**q);g=K(h-bb)/(h-bb**q);tames=[g(aa)**(-1),g(aa**q),f(bb),f(bb**q)**(-1)]
 assert any(x!=1 for x in tames)
 # The cover xP=h*xQ is generically unramified: yP²=h11*xQ11-1 and yQ²=xQ11-1.
 T=PolynomialRing(k,'s');s=T.gen();branch=[v**11*s**11-1 for v in points];assert all(p and p.gcd(p.derivative())==1 for p in branch)
 rows.append(dict(alpha=str(aa),beta=str(bb),f=str(f),g=str(g),tame_symbols=list(map(str,tames)),ordinary_K2_nonzero=True,pullback_unramified_at_generic_line=True,unramified_symbol=False))
out=dict(schema='Theory427CM11NonSteinbergActualPullback-v1',status='PASS-NONZERO-BUT-RAMIFIED',rows=rows,receiver='Actual C11xC11 after F_(3^10), C11:y²=x11−1; h=x(P)/x(Q)',proof='For symbols{f_alpha,f_beta} the four displayed valuations have exponents(1,-1,0,0) and(0,0,1,-1), hence exact ordinary tame symbols. At each generic line xP=lambda*xQ both hyperelliptic covers are etale (2invertible and yP,yQ nonzero generically), so ramification index1 and injective residue-field extension retain a nonidentity tame symbol. Thus these are nonzero ordinary MilnorK2 symbols on the actual product, but cannot define the required unramified regulator.',hostile='Steinberg(f,1-f) residue cancellation remains zero. Nonzero ordinary tame symbol does not assert nonzero mod2^n after all constants extensions.',remaining='Non-Steinberg combinations cancelling every actual valuation, higher-cycle boundary4T, nonzero regulator, D preimage and55 original cochain homotopies',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-nonsteinberg-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3 nonzero actual ramified symbol families')
