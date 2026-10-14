from pathlib import Path
import json,hashlib
D=Path(__file__).parent
paths=['campaign-code/theory408/integral-history/gcd_recorder_v1.py','campaign-code/theory408/integral-history/gcd_machine_v1.py','campaign-code/theory407/integral-history/radix_geometry_v1.py','campaign-code/theory407/integral-history/rational_pair_machine_v1.py','campaign-code/theory403/root-cantor/integer_filter_v1.py','campaign-code/theory398/root/marked-flux-metric-v1.json']
def ref(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
m={'schema':'Theory408ReviewedGCDDependencies-v1','files':[ref(p)for p in paths]};mf=D/'gcd-dependencies-v1.json';mf.write_text(json.dumps(m,indent=2)+'\n');sha=ref(mf)['sha256']
s=Path('campaign-code/theory407/review-integral/rational_recorder_reviewed_v1.py').read_text().replace('recorder-dependencies-v1.json','gcd-dependencies-v1.json').replace("MANIFEST_SHA='e1b96921822873cc89856d9ee852bad60291d00a727766fb56286a3b51a43884'",f"MANIFEST_SHA='{sha}'").replace("folder=ROOT/'campaign-code/theory407/integral-history'","folder=ROOT/'campaign-code/theory408/integral-history'").replace('theory407_reviewed_literal_recorder','theory408_reviewed_gcd_recorder').replace("folder/'rational_recorder_v1.py'","folder/'gcd_recorder_v1.py'").replace('exact positive-denominator pairs remain unreduced','one selected positive-denominator pair is normalized on the actual tape').replace('literal seven-rule rational-pair recorder','literal seven-rule selected-GCD recorder')
# Resolve the repository before any imported file relies on a relative path.
s=s.replace('module=load_receiver();os.chdir(ROOT)','os.chdir(ROOT);module=load_receiver()')
(D/'gcd_recorder_reviewed_v1.py').write_text(s)
print(sha)
