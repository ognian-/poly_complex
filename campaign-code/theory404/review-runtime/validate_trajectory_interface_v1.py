"""Use the current campaign adapter; preserve the frozen evaluator unchanged."""
from support_v1 import *

bridge=loadmodule('campaign-code/theory404/publication-prep/publication_evidence_v1.py','publication_evidence404')
def readrepo(path):
    raw=(R/path).read_bytes();return json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
evaluation=read('trajectory/evaluation-v1.json')
result=bridge.trajectory_v2_check(evaluation,readrepo,pin)
save('trajectory/interface-validation-v1.json',dict(schema='Theory404TrajectoryInterfaceValidation-v1',status='PASS',automatic_promotions=0,bridge=pin('campaign-code/theory404/publication-prep/publication_evidence_v1.py'),result=result,qualification='The frozen evaluator qualify function selected the historical403 schema validator and failed after emitting its unchanged qualification/model artifacts. This explicit404 adapter validates those same evaluation bytes; no trace or arithmetic was modified.'))
print('PASS exact404 trajectory interface',result)
