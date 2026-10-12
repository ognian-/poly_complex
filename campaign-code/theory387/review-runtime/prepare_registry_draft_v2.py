"""Append-only proposed registry revision for the newly reviewed chain repair."""
from pathlib import Path
from hashlib import sha256
import json,sys,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
old=json.loads((D/'proposed-checked-service-registry-v1.json').read_bytes());new=copy.deepcopy(old)
row=next(r for r in new['services']if r['id']=='t387-integral-chain-metric');row['dependencies'].append(row['implementation']);row['implementation']=pin('campaign-code/theory387/root/chain_metric_service_v2.py');row['output_schema']='IntegralUnitChainMetricResult-v2';row['name']='Integral unit contraction, quotient metric and corrected chain section';row['evidence'] +=[pin('campaign-code/theory387/root/cross-review-derivations-v1.md'),pin('campaign-code/theory387/review-runtime/chain-v2-review-v1.json')]
row['guards'] +=['Corrected rational section is chain homotopic to the retained integral section; exact positive semidefinite energy penalty is returned.','No integrality or constrained energy optimality is claimed for the repaired section; zero-dimensional quotient is supported.']
assert len(new['services'])==134 and new['services'][:109]==old['services'][:109]
(D/'proposed-checked-service-registry-v2.json').write_text(json.dumps(new,indent=2,sort_keys=True)+'\n')
rows=[]
for role in ['positive','changed','hostile']:
 out,code=core.execute(row,qualified.strict_input(core.read_pin(row[role+'_example'])));p=D/'service-probes'/('t387-integral-chain-metric-v2-'+role+'.json');p.write_text(json.dumps(out,sort_keys=True)+'\n')
 assert (code==0 and out['status']=='checked')if role!='hostile'else(code==2 and out['status']=='guard-rejected')
 rows.append(dict(service=row['id'],case=role,input=row[role+'_example'],output=pin(str(p.relative_to(R))),returncode=code,status=out['status'],expected_outcome_met=True))
metadata=dict(schema='Theory387ProposedServiceRegistry-v2',status='PROPOSED-NOT-ADMITTED',registry=pin('campaign-code/theory387/review-runtime/proposed-checked-service-registry-v2.json'),previous_draft=pin('campaign-code/theory387/review-runtime/proposed-checked-service-registry-v1.json'),inherited_service_prefix_exact=True,inherited_services=109,new_services=25,total_services=134,new_service_ids=[r['id']for r in new['services'][109:]],changed_entry='t387-integral-chain-metric',changed_entry_validation=rows,independent_reconstruction=pin('campaign-code/theory387/review-runtime/chain-v2-review-v1.json'),root_adjudicated=False,automatic_promotions=0,unchanged_checks_retained=pin('campaign-code/theory387/review-runtime/service-audit-v3.json'),old_composition_still_uses_original_section_and_retained_defect=True,public_registry_load=False)
(D/'registry-proposal-metadata-v2.json').write_text(json.dumps(metadata,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',new_services=25,total_services=134,changed_entry_checks=3)))
