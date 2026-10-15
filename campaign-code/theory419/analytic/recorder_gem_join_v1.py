from sage.all import *
from pathlib import Path
import json,hashlib,importlib.util
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('pref','campaign-code/theory417/analytic/gamma_gem_prefix_v2.py');pref=importlib.util.module_from_spec(sp);sp.loader.exec_module(pref)
p=Path('campaign-code/theory419/integral-history/quota-gamma-completed-output-v1.json');x=json.loads(p.read_text());assert x['status']=='PASS'
bs={k:''.join(str(b)for i,b in sorted(v))for k,v in x['allocated'].items()};assert all(len(v)==12 for v in bs.values())
fair=json.load(open(D/'fair-gem-allocator-output-v1.json'));req=fair['cases'][0]['actual_prefix_request'];req=json.loads(json.dumps(req));req['prefixes']['G']=bs['A'];req['prefixes']['selection']=bs['B'];z=pref.evaluate(req)
raw=p.read_bytes();out=dict(schema='Theory419ActualRecorderGammaJoin-v1',status='PASS',recorder_donor=dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),actual_G_prefix=bs['A'],actual_selection_prefix=bs['B'],actual_Gamma_GEM_output=z,guard='G/selection come from the actual fixed117instruction finitequota recorder. The other16 named Vi/Xi prefixes come from the separately constructed fair allocator. Interval containment is unconditional for these literal values. A combined probability law additionally requires explicitly disjoint independent source streams; this join does not infer that from finite strings.',remaining=['Compile the countably fair scheduler into the native finite recorder model','One declared global iid source allocation and physical clock','Indefinitely refining selected-real limit'],automatic_promotions=0,native_composable=False)
(D/'recorder-gem-join-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual recorder-to-Gamma ports',bs,z['selection_decision'])
