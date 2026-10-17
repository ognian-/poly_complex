"""Explicit root source-to-current-record associations and execution classification."""
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory429/root');P=D.parent/'publication-engineering'
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
# These lists are root-authored associations, not similarity or automatic transfer.
root=[['t429-root-original-quaternion-polarized-carrier'],['t429-root-original-quaternion-polarized-carrier'],['t429-root-original-quaternion-polarized-carrier'],['t429-root-original-H3-integral-MHS-obstruction'],['t429-root-original-quaternion-polarized-carrier'],['t429-root-octic-plane-cups-and-distinct-actions']]
analytic=[['period'],['af'],['entropy','npt'],['entropy'],['gamma'],['pd'],['period'],['bits']]
integ=[['unit'],['metric'],['choice'],['q8'],['postnikov'],['thin']]
geo=[['octic'],['conductor-resolution'],['conductor-resolution'],['theta'],['theta'],['moment'],['moment-homotopy'],['cm19'],['cm11']]
records={}
for role,rows in [('root',root),('analytic',analytic),('integral-history',integ),('geometry',geo)]:
 for i,ids in enumerate(rows):records[f'{role}:{i}']=ids if role=='root'else['t429-'+('integral'if role=='integral-history'else role)+'-'+x for x in ids]
assert len(records)==29
sel=P/'root-inputs-v3/selected-records-input.json';ids={r['id']for r in json.loads(sel.read_text())['records']};assert all(set(v)<=ids for v in records.values())
a=dict(schema='Theory429SourceNormalizationAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,implementation=pin(P/'prepare_source_inputs_v1.py'),configuration=pin(P/'campaign_config_v1.py'),selection=pin(sel),aliases=json.loads((D/'source-identity-proposal-v1.json').read_text())['aliases'],application_records=records,application_execution={k:k!='integral-history:5'for k in records},identity_reasoning=pin(D/'source-identity-proposal-v1.json'),mathematical_adjudication=pin(D/'mathematical-adjudication-v1.json'),receiver_qualifications=pin(D/'receiver-qualifications-v3.json'),source_effort_boundary='29applicationassociations,28receiverimplementationapplications,not29newpapersorindependentfamilies. Thintransportcomparisonreceives0newimplementationcredit. Root/geometryMilne andVillaflor aliasesretainonepaperidentity. Allconsumerjoinsandreading/admin/peerreusecredit0.',root_reasoning='Root checked sourcehypotheses andactualreceiverarguments against the three independentmathreviews. Exactcoefficient/domain/variance/sign/normalization boundaries are retained. Source-sourceassociation is notnativeexecution or a generaltheoremtransfer.')
p=D/'source-normalization-admission-v1.json';assert not p.exists();p.write_text(json.dumps(a,indent=2)+'\n');print('Explicit29sourceapplicationrecords;28implementationclassifications,thincomparisononly.')
