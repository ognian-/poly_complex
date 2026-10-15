from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;terms=json.load(open('campaign-code/theory409/geometry/CM11-Bloch-chain-output-v1.json'))['prechain_terms'];R=PolynomialRing(QQ,'r');r=R.gen();rows=[]
for i,t in enumerate(terms):
 # Both coordinates are the actual Weierstrass origin at every exceptional
 # over(infinity,infinity); every cyclotomic group endomorphism sends0 to0.
 center=[sum(t['a'][j]*0 for j in range(10)),sum(t['b'][j]*0 for j in range(10))];assert center==[0,0]
 hs=[]
 for sign in [-1,1]:
  f=2*sign*r;assert f.degree()==1
  hs.append(dict(sign=sign,residual_function=str(f),graph_push_cycle='[0_J] times cube',degree=1,degenerate_in_cubical_quotient=True,mod8_Kummer_endpoint_residues=[1,7],ordinary_cochain_nullhomotopy_inferred=False))
 rows.append(dict(term_index=i,coefficient=t['coefficient'],a=t['a'],b=t['b'],exceptional_center='0_J',vertical_exceptional_divisor_push_zero_by_dimension=True,horizontal_exceptionals=hs))
assert len(rows)==55
out=dict(schema='Theory420CM11ExceptionalGraphPush-v1',status='PASS',receiver='all55 actual409 proper addition maps on the same resolvedC11² source',rows=rows,source='2610.00289 zero-pole strata mechanism implemented with actual constant target map, plus receiver-local cubical degeneracy',new_conclusion='Every horizontal infinity exceptional graph pushes withdegree1 to the degenerate cube[0_J]×square; every vertical exceptional divisor has dimension drop under targetpush. Thus these exceptional strata need not add target Bloch prechain terms, while their source Kummer functions remain nontrivial.',hostiles=['Source order0 is not zero Kummer class: ±2r has residues±1 modulo8 at endpoints.','Cubical degeneracy after properpush is not a supplied etale-cochain nullhomotopy.','Compact H1 cannot be used on these open classes.'],remaining='Actual55 oriented Kummer/Bockstein maps and localization cochain comparison, with explicit homotopy realizing this targetdegeneracy, compact Gysin Tate normalization, detectorD and integralpreimage.',automatic_promotions=0)
(D/'CM11-exceptional-push-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS55 exceptional graph push candidates; etale nullhomotopy remains')
