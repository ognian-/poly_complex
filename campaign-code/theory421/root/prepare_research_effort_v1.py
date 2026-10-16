from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for activity,total,protected,names in [
 ('Actual native-octic restriction, compact support argument, character projection and branch matrix derivation',15,0,['octic-native-slice-derivation-v2.md','octic-native-slice-output-v2.json']),
 ('Marked polynomial-ideal recipe, exact rational coefficients and parameter correction',4,0,['octic_marked_recipe_v2.py','octic-marked-recipe-tests-v2.json']),
 ('Source-informed actual character differential bases, finite/infinite regularity and independent-rank proof',8,8,['ns-holomorphic-basis-derivation-v1.md','ns-holomorphic-basis-output-v1.json']),
 ('Retained Kummer coefficient-field extension and embedding investigation',3,2,['pencil-relative-extension-output-v3.json','pencil_relative_extension_v3.py']),
 ('Current mathematical producer comparisons and cross-lineage guard analysis',6,0,['consumer-mechanism-comparisons-v2.json','proposed-records-v2.json'])]:
 rows.append(dict(activity=activity,estimated_substantive_agent_minutes=total,protected_paper_execution_minutes=protected,uncertainty_minutes=total*.25,evidence=[pin(D/n)for n in names]))
x=dict(schema='Theory421RootEstimatedResearchEffort-v1',automatic_promotions=0,measurement='Coarse retrospective estimates of active mathematical work, not an instrumented clock. Approximately25 percent uncertainty. Independent review and subsequent root adjudication are separate.',rows=rows,total_substantive_agent_minutes=sum(r['estimated_substantive_agent_minutes']for r in rows),protected_paper_execution_minutes=sum(r['protected_paper_execution_minutes']for r in rows),excluded=['Opening, continuity serialization, publication and Git administration','Source reading alone','Sage or subprocess waits, including terminated expensive representations','Repeated consumer propagation','Peer author or reviewer work','Pre-source preliminary Kummer divisor reasoning'],source_read_pin=pin(D/'source-read-v1.json'))
x['source_share']=x['protected_paper_execution_minutes']/x['total_substantive_agent_minutes'];p=D/'research-effort-v1.json';assert not p.exists();p.write_text(json.dumps(x,indent=2)+'\n')
