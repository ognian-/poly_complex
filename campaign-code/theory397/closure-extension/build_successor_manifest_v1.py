from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent

def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
plan=json.loads((HERE/'candidate-plan-v1.json').read_bytes())
roles={'assemble_authorized_inputs_v2.py':('serializer','publication-engineering/assemble_authorized_inputs_v1.py','publication-engineering/assemble_authorized_inputs_v2.py'),'preflight_v5.py':('preflight','publication-prep/preflight_v4.py','publication-prep/preflight_v5.py'),'finalize_continuity_v7.py':('continuity','publication-prep/finalize_continuity_v6.py','publication-prep/finalize_continuity_v7.py'),'publish_scoped_math_v10.py':('publisher','publication-prep/publish_scoped_math_v9.py','publication-prep/publish_scoped_math_v10.py'),'assemble_records_v12.py':('assembler','publication-prep/assemble_records_v11.py','publication-prep/assemble_records_v12.py'),'run_publication_v15.py':('runner','publication-prep/run_publication_v14.py','publication-prep/run_publication_v15.py'),'finish_campaign_v7.py':('closure','closure-prep/finish_campaign_v5.py','closure-prep/finish_campaign_v7.py')}
rows=[]
for row in plan['outputs']:
 name,old,new=roles[Path(row['candidate']['path']).name]
 rows.append(dict(row,role=name,previous_destination_relative=old,successor_destination_relative=new))
manifest=dict(schema='Theory398ExactClosureSuccessorSources-v1',campaign=398,previous_campaign=397,automatic_promotions=0,authoritative_writes_performed=False,previous_transition=pin('campaign-code/theory397/successor-engine-v3/transition_actual_closure_v1.py'),candidate_plan=pin('campaign-code/theory397/closure-extension/candidate-plan-v1.json'),controls=pin('campaign-code/theory397/closure-extension/controls-v1.json'),exact_closure_helper=pin('campaign-code/theory397/closure-extension/whole_binding_closure_v1.py'),receipt_helper=pin('campaign-code/theory397/publication-engineering/closure_receipt_views_v1.py'),code_roles=rows)
(HERE/'successor-sources-v1.json').write_text(json.dumps(manifest,indent=2)+'\n')
