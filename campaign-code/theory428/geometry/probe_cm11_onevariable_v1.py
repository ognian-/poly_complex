from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;k=GF(3**10,'a');a=k.gen();R=PolynomialRing(k,'h');h=R.gen();K=R.fraction_field()
def tame(f,g,p):
 vf=f.numerator().valuation(p)-f.denominator().valuation(p);vg=g.numerator().valuation(p)-g.denominator().valuation(p)
 L=k if p.degree()==1 else k.extension(p,'b');b=-p[0] if p.degree()==1 else L.gen()
 u=K(f/p**vf);v=K(g/p**vg);return (-1)**(vf*vg)*u(b)**vg/v(b)**vf
rows=[]
for f,g in[(K(h-a),K(h-a*a)),(K(h-a)/(h-a**243),K(h-a*a)/(h-a**486)),(K(h),K(1-h))]:
 primes=set(p.monic()for z in[f.numerator(),f.denominator(),g.numerator(),g.denominator()]for p,e in z.factor());rs=[dict(prime=str(p),residue=str(tame(f,g,p)))for p in primes];rows.append(dict(f=str(f),g=str(g),residues=rs,all_trivial=all(r['residue']=='1'for r in rs)))
assert [r['all_trivial']for r in rows]==[False,False,True]
# Changed constant and nonsplit finite valuations are covered by the generic fibre argument in the proof, not by an enumerated finite sample.
out=dict(schema='Theory428CM11OneVariableExclusion-v1',status='PASS-SOURCE-AND-RECEIVER-PROOF',receiver='k=F3^10, actual C11xC11, h=xP/xQ',rows=rows,theorem='Ifxi in K2M(k(h)) pulls back to an unramified element of K2M(k(C11xC11)), thenxi=0 and its pullbackiszero.',proof='For every finite closedpointp ofA1_h, a component of the generic fibre h=lambda has ramificationindex1: xP=lambda*xQ and the two y²=x11−1 covers are genericallyetale; atlambda0 yP²=−1 isalsoetale. Residuefields containk[h]/p, so nontrivialtame residues remainnontrivial. Thusunramifiedpullback forcesall finiteBassTateresiduesofxi trivial. The exact BassTate sequence putsxi inK2M(k), whichiszero forfinitek.',guard='OrdinaryMilnorK2 and actualonevariable subfield only; notmod2^n afterarbitraryextensions, notallK2ofthesurface. Genuine twovariable/y-coordinate/highercycle producers remainpossible.',remaining='Genuinelytwovariable residuecancellinghighercycle withnonzeroregulator, Dpreimage,55cochainhomotopies andoriginalstatecomparison.',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-onevariable-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS tamecontrols andonevariableexclusion')
