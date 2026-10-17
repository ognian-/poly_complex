from pathlib import Path
import json
from gamma_signed_v1 import evaluate
D=Path(__file__).parent
for a,x,T in [('3/2','1/2','128'),('2','1/8','256')]:
 z=dict(schema='Theory431GammaSignedRequest-v1',receiver='original-k1-r2-b3over4-Gamma-Thorin-signed-Hankel',alpha=a,x=x,cutoff=T)
 o=evaluate(z);name='gamma-development-'+a.replace('/','_')+'-v1.json';(D/name).write_text(json.dumps(o,indent=2)+'\n');print(name,o['density'],o['derivative'],flush=True)
