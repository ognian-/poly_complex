import json
from pathlib import Path
import theory360_complex_support as c
R=Path(__file__).resolve().parents[3]
p=c.fixture(65537);p['amplitudes']=['2/3','7/5','11/13'];p['displacement']=[2,1,0,2];p['time']='1/3'
for suffix,x in [('input',p),('output',c.construct(p))]:
 q=R/('campaign-code/theory360/root/complex-large-ancilla-'+suffix+'.json');assert not q.exists();q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
