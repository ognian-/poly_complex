"""All-finite-degree initialized polynomial-encoder obstruction certificates."""
from pathlib import Path
import runpy,json
T=runpy.run_path('campaign-code/theory379/integral-history/initialized_tag_v1.py');D=Path(__file__).resolve().parent
rows=[]
for degree in [1,2,3,4,8]:
 n=2
 while 2**(n-2)<=2*degree:n+=1
 lengths=[]
 for nn in [n,n+1]:
  ss=list(range(2**nn,2**(nn+1),4));out=[]
  assert len(ss)>2*degree
  for s in ss:
   w=T['dec'](s,2);assert len(w)==nn and w[:2]==[0,0]
   z=T['step'](s,1,2,2,[[0],[1]]);assert z==(s//4+2**(nn-2),4);assert T['undo'](*z,2,2,[[0],[1]])==(s,1)
   out.append(dict(s=s,word=w,output=z))
  lengths.append(dict(length=nn,offset=2**(nn-2),valid_points=out,number_of_roots=len(ss),polynomial_degree_bound=2*degree))
 rows.append(dict(encoder_degree_bound=degree,lengths=lengths,nonzero_period=2**(n-2),conclusion='Both coordinate restrictions E_i(s,1) are constant; no encoder injective on all initialized valid tails.'))
out=dict(schema='Theory382InitializedPolynomialEncoderObstruction-v1',rows=rows,all_finite_degrees=True,source_formula='For binary deletion2, production0->[0],1->[1], prefix00 and initialized h1: T(s,1)=(s/4+2^(n-2),4), 2^n<=s<2^(n+1),s divisible4.',target='H_k(x,y)=(y,12k y^2-x); constant finite k',proof='For polynomial degree d choose two lengths with more than2d admissible s. Intertwining on these tails is a polynomial identity in s. First equation E1(s/4+C_n,4)=E2(s,1), comparing lengths forces E1(x,4) periodic and therefore constant; E2(s,1) constant. Second equation E2(s/4+C_n,4)=12k E2(s,1)^2-E1(s,1), comparing lengths forces E2(x,4) periodic and constant, hence E1(s,1) constant.',guard='Same two retained coordinates(s,h), all admitted initialized tails and all lengths. Extra length/state registers, piecewise/nonpolynomial encoders or a different target are not excluded.',real_floor_seam_conjugacy=False,automatic_promotions=0)
(D/'recorder-polynomial-obstruction-v1.json').write_text(json.dumps(out,indent=2));print([(r['encoder_degree_bound'],[len(z['valid_points'])for z in r['lengths']])for r in rows])
