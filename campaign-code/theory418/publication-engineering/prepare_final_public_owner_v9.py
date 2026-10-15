"""Stage retained engine and exact contract-backed response metadata projection."""
from pathlib import Path
from hashlib import sha256
import json,ast,difflib
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;installed=E/'finish_campaign_v7.py';base=E/'proposed-helpers-v8/publication-engineering/finish_campaign_v7.py';s=base.read_text();needle=' native_bridge(read,pin,evidence_adoption,runtime,native_review,capture)'
new=""" # One sealed corrected-Mellin response omits native_source_port. Its exact
 # checked contract says false. Project only this absent metadata field after
 # checking the raw response pin; all arithmetic/output bytes remain unchanged.
 probes=read(native_review['native_probes']['path'])
 targets=[p for p in probes['probes'] if p['service']=='t418-corrected-noninteger-mellin-checked-v1']
 need(len(targets)==1,'Exact corrected Mellin native-boundary observation required')
 target=targets[0]['actual_response']
 contracts=read(evidence_adoption['roles']['root_contracts']['path'])
 declared=[s for s in contracts['services'] if s['id']=='t418-corrected-noninteger-mellin-checked-v1']
 need(len(declared)==1 and declared[0]['native_source_port']is False and declared[0]['native_composable']is False,'Corrected Mellin contract cannot grant native authority')
 def native_response_metadata_view(path):
  value=read(path)
  if path!=target['path']:return value
  need(pin(path)==target,'Raw corrected Mellin response changed')
  need(value.get('schema')=='Theory418NonintegerMellinResponse-v1' and value.get('certificate_version')==2 and value.get('native_composable')is False,'Unrecognized corrected Mellin response metadata')
  if 'native_source_port'in value:
   need(value['native_source_port']is False,'Mellin response contradicts nonnative contract');return value
  return dict(value,native_source_port=False)
 native_bridge(native_response_metadata_view,pin,evidence_adoption,runtime,native_review,capture)"""
assert s.count(needle)==1;s=s.replace(needle,new);ast.parse(s);p=E/'proposed-helpers-v9/publication-engineering/finish_campaign_v7.py';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
(E/'publication-helper-stage-diff-v9.patch').write_text(''.join(difflib.unified_diff(installed.read_text().splitlines(True),s.splitlines(True),fromfile=str(installed.relative_to(R)),tofile=str(p.relative_to(R)))));(E/'publication-helper-stage-map-v9.json').write_text(json.dumps(dict(schema='Theory418FinalPublicMetadataHelperStage-v9',files=[dict(staged=pin(p),destination=str(installed.relative_to(R)),installed_before=pin(installed))],supersedes_uninstalled_stage_v8=True,changes=['Actual fresh public receipt owner','Exact inherited PrincipalProduct417 component projection','One absent response field projected from exact nonnative corrected-Mellin contract after raw digest check'],all_sealed_research_bytes_unchanged=True,publication_evidence_adoption_unchanged=True,root_adjudicated=False,automatic_promotions=0),indent=2)+'\n');(E/'install_qualified_helpers_v9.py').write_text((E/'install_qualified_helpers_v2.py').read_text().replace('publication-helper-stage-map-v2.json','publication-helper-stage-map-v9.json'));print(json.dumps(pin(p)))
