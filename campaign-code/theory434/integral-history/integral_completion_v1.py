"""Source10586 square-root completion guard on actual signed25 integral coboundary module."""
from sage.all import *
from pathlib import Path
import gzip,json
D=Path(__file__).resolve().parent;R=D.parents[2];p=json.loads(gzip.decompress((R/'campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz').read_bytes()));z=p['d2'];M=matrix(ZZ,*z['shape'],{(i,j):v for i,j,v in z['entries']},sparse=True);i=next(i for i in range(M.nrows())if M.row(i));v=M.row(i);g=gcd(v);assert g==1;j=next(j for j,x in enumerate(v)if x%2)
rows=[]
for m in[2,3,4,81]:
 half=vector(QQ,v)/m;integral=half.denominator()==1;assert not integral
 rows.append(dict(divisor=m,rational_filler_denominator=int(half.denominator()),integral_root_exists=False,witness_coordinate=j,witness_integral_value=int(v[j]),coefficient_guard='Target additive integralcochainmodule lacks surjective multiplication bym; adjoining formal rational roots changes coefficients.'))
assert vector(Integers(81),v)/Integers(81)(2)*2==vector(Integers(81),v)
out=dict(schema='Theory434Signed25IntegralCompletion-v1',status='PASS',source_coordinate=i,actual_coboundary_coordinates=[[j,int(x)]for j,x in enumerate(v)if x],coefficient_gcd=int(g),actual_primitive_direction=True,rows=rows,changed_mod81_square_root_exists=True,changed_mod2_square_root_rejected=True,source10586_adapter='Completion theorem permits extending arbitrary localmaps into a fixed target exactly when every target element has a square root. Actual additive signed25integralcochain target fails at the displayed primitive coboundary. Rationalization or mod81 makes this particular division possible but changes the requested integral target.',guard='This does not disprove all arithmeticPBW/modulelinear resolutions or construct original4cells. It rejects invoking target-preserving universal localmapcompletion on this actual integralmodule; actual group/presentation remains separately pending.',automatic_promotions=0)
(D/'integral-completion-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS signed25 primitive completion guard',i,'gcd',g,flush=True)
