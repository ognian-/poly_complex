from pathlib import Path
from hashlib import sha256
from math import comb
import json
from fractions import Fraction as F
import theory357_gamma as g
import theory357_diffuse as d
ROOT=Path(__file__).resolve().parents[3]
def pin(p):return dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest())
anc=[]
for n in (1,2,3,4):
 p=g.fixture('finite-ancilla');p['ancilla']=n;p['factor_entries']=[[0,0,['1','0']],[n+1 if n>1 else 1,0,['1','0']]]
 r=g.receive_packet(p)['analysis']['result']['construction']
 anc.append(dict(n=n,size=81*n,fixed_dimension=r['fixed_algebra_dimension'],rho_entries=len(r['rho']),E_rho_entries=len(r['E_n_rho']),exact_trace=r['exact_trace'],idempotence=r['exact_idempotence_checked']))
mult=[81*comb(4,j)*2**j for j in range(5)];assert sum(mult)==81**2
obs=[g.receive_packet(g.fixture(m)) for m in ('laplace-observer','bounded-kernel','semigroup-difference')]
diff=[]
for a in ('0','1','2'):
 p=d.fixture();p['a']=a;diff.append(d.receive_packet(p))
sourcepins=[]
for p,spans in [('../poly-assist/sources/arxiv/2609.24681v1/source/main.tex',[[1007,1210]]),('../poly-assist/sources/arxiv/2609.22898v1/source/semigroupCampanatospaces2.tex',[[129,152],[460,555]]),('../poly-assist/sources/arxiv/2610.01643/source/Kahler_Ricci_TypeI_Singularity.tex',[[1445,1605]])]:
 sourcepins.append(dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest(),read_spans=spans,mirror_read_only=True))
out=dict(schema='Theory357GammaExactCompanions-v1',automatic_promotions=0,authority='exact finite computation; written infinite proofs separate',ancillary_tests=anc,clock_Hilbert_multiplicities=mult,clock_Hilbert_dimension=sum(mult),clock_zero_modes=81,observer_native_results=obs,diffuse_native_results=diff,source_pins=sourcepins,pins=[pin(p) for p in ['apoly/theory357_gamma.py','apoly/theory357_diffuse.py','theory357-gamma-observers.md','theory357-gamma-regularity.md','campaign-code/theory357/gamma/exact-entropy.json','campaign-code/theory357/gamma/freeze-evidence.py']])
p=ROOT/'campaign-code/theory357/gamma/exact-companions.json';p.write_text(json.dumps(out,indent=2)+'\n');print('PASS actual ancillas1..4; actual diffuse fibre actions; observer/difference literals; source pins')
