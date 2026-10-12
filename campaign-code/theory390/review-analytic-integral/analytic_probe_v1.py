"""Changed/hostile probes of newly supplied analytic checkers."""
from pathlib import Path
import json,sys,os
from sage.all import QQ
D=Path(__file__).parent
os.chdir(D.resolve().parents[2])
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory390/analytic'))
import physical_v1 as P
import checks_v1 as C
out={}
x={'schema':'Theory390GeometricCylinder-v1','cut':'4/9','order':13,'event':'bit0=1,bit2=0','conditional_cut':'5/11'}
r=P.run(x)
assert QQ(r['covariance_bits01'][1])<0
assert QQ(r['event_mass'][1])<QQ(20)/81
assert QQ(r['conditional_unused_bit1'][1])<QQ(4)/9
assert 0<QQ(r['conditional_cdf_at_cut']['F_event'][0])<QQ(r['conditional_cdf_at_cut']['F_event'][1])<1
out['geometric_changed_order_and_CDF']=r
try:P.run(x|{'cut':'1/2'})
except ValueError:out['wrong_geometric_cut_rejected']=True
else:raise AssertionError('wrong cut accepted')
heis=C.heisenberg({'schema':'Theory390CentralHermiteTransfer-v1','n':3,'central':3,'label':2,'hermite':1,'time':'2/7','signature':'positive'})
assert heis['source']['labels']==[6,15,24] and heis['source_time']=='2/63'
out['changed_central_transfer']=heis
out['automatic_promotions']=0
(D/'analytic-probe-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:(v if type(v)is bool else v.get('status')) for k,v in out.items() if k!='automatic_promotions'}))
