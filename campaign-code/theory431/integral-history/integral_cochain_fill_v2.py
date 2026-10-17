"""Actual source2610.02987 cohomological filling adapter on signed strand25."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];o=json.loads(gzip.decompress((R/'campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz').read_bytes()))
def unpack(a):return matrix(QQ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
d2,d3=unpack(o['d2']),unpack(o['d3']);assert d2*d3==0;norm=max(sum(abs(x)for x in col)for col in d2.columns());rows=[]
for seed in [5,11,23]:
 a=vector(QQ,[QQ((i*seed)%37-18)/7if i%13==0 else 0 for i in range(d2.nrows())]);f0=vector(QQ,[((i*seed)%17)-8 if i%11==0 else 0 for i in range(d2.ncols())]);f=f0+d2.T*a;target=d3.T*f;assert all(x in ZZ for x in target)
 # Source proof: pi(f)=delta pi(a), g=0, h=-pi(a), choose centered lift.
 ar=vector(QQ,[floor(x+QQ(1)/2)for x in a]);hlift=ar-a;assert max(abs(x)for x in hlift)<=QQ(1)/2
 tilde=f+d2.T*hlift;assert all(x in ZZ for x in tilde)and d3.T*tilde==target
 error=max(abs(x)for x in tilde-f);assert error<=norm/2
 wrong=vector(QQ,[floor(x+QQ(1)/2)for x in f]);wrongdelta=d3.T*wrong-target;assert wrongdelta!=0
 rows.append(dict(seed=seed,nonintegral_initial_coordinates=sum(x not in ZZ for x in f),target_nonzero=bool(target),integral_corrected=True,same_exact_coboundary=True,centered_lift_norm=str(max(abs(x)for x in hlift)),actual_correction_norm=str(error),source_bound=str(norm/2),naive_rounding_changed_coboundary_nonzeros=len(wrongdelta.nonzero_positions()),correction_sparse=[[i,str(x)]for i,x in enumerate(tilde-f)if x]));print('seed',seed,'nonintegral',rows[-1]['nonintegral_initial_coordinates'],'hostile',len(wrongdelta.nonzero_positions()),flush=True)
out=dict(schema='Theory431SourceIntegralCochainFill-v1',status='PASS',actual_receiver='Cochains Hom_Z(C_*(signed strand25),Q) in degree2 with marked integral bases',source='2610.02987 chainext.tex lines956-1029 Proposition integral cohomological fillings and its proof',source_application_executed=True,coefficient='Q subset R; integer target is explicitly a coboundary delta f0 overZ',rows=rows,variance='Cochain coboundaries are d2^T and d3^T; chain filler h and cochain filling are not conflated.',proof='For f=f0+delta a, pi(f)=delta pi(a), so the source proof has cohomology lift g=0 and centered h=-pi(a). Then f+delta h=f0+delta round(a) is integral with unchanged coboundary and correction norm<=||partial2||/2. Exact original matrices supply the norm.',guard='Three structured changed input families with explicit integral f0 witness. No general rational integral-fill decision solver, unknown lifting-volume estimate, uniformmodulelinear/coherent original diagonal or arithmetic4cell is claimed.',automatic_promotions=0)
(D/'integral-cochain-fill-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
