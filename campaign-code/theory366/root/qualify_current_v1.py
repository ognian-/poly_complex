"""Append-only exact-address/current-overlay qualification; no proof revision."""
import json,hashlib,sys
from pathlib import Path
from copy import deepcopy
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
v1='theory366-source-context-manifest-v1.json';x=deepcopy(read(v1));corrections=[]
for i,row in enumerate(x['new_sources']):
 if 'primary'in row and'end_line'in row:
  n=len((R/row['primary']['path']).read_bytes().splitlines())
  if row['end_line']>n:
   corrections.append(dict(row=i,primary=row['primary'],old_end_line=row['end_line'],new_end_line=n,excerpt=row['excerpt'],reason='Actual frozen excerpt ends at EOF; bytes/selected mechanism unchanged'));row['end_line']=n
assert len(corrections)==1 and corrections[0]['old_end_line']==670 and corrections[0]['new_end_line']==660
oldatlas='atlas-deltas/theory366/atlas/manifest.json';newatlas='atlas-deltas/theory366/atlas/manifest-v2.json'
updates=dict(current_original_question_context='theory366-question-context-v1.json',current_root_adjudication='theory366-commitment-adjudication-v1.json',current_source_context='theory366-source-context-manifest-v2.json',current_portable_contracts='theory366-mechanism-contracts-v1.json')
qp='theory366-current-metadata-qualification-v1.json'
write(qp,dict(schema='Theory366CurrentMetadataQualification-v1',status='Root qualified exact address and current metadata',adjudicated_by='root',historical_source=pin(v1),source_address_corrections=corrections,historical_atlas=pin(oldatlas),current_overlay_corrections=updates,mathematical_proofs_changed=False,source_bytes_changed=False,native_services_changed=False,old_records_retained=True,automatic_promotions=0))
x.update(schema='Theory366AppendOnlySourceContext-v2',historical_same_campaign_manifest=pin(v1),root_address_qualification=pin(qp));write('theory366-source-context-manifest-v2.json',x)
cards=deepcopy(read('theory366-external-sourcecards-v1.json'));cards.update(schema='Theory366ReviewedExternalSourceCards-v2',historical_same_campaign_inventory=pin('theory366-external-sourcecards-v1.json'),selected_source_manifest=pin('theory366-source-context-manifest-v2.json'),root_address_qualification=pin(qp));write('theory366-external-sourcecards-v2.json',cards)
manifest=deepcopy(read(oldatlas));overlay=manifest['top_level_overlay']
overlay['historical_inherited_current_metadata']={k:deepcopy(overlay.get(k))for k in updates};overlay.update(updates,current_metadata_qualification=pin(qp))
actual=fast_materialize(oldatlas);actual.update(overlay);manifest['target_semantic_digest']=digest_value(actual);write(newatlas,manifest)
assert digest_value(fast_materialize(newatlas))==digest_value(actual)
pub=deepcopy(read('theory366-publication.json'));pub.update(schema='Theory366Publication-v2',historical_same_campaign_publication=pin('theory366-publication.json'),metadata_qualification=pin(qp),qualified_publisher=pin('campaign-code/theory366/root/qualify_current_v1.py'));pub['current']['atlas']=newatlas;write('theory366-publication-v2.json',pub)
sup=read('campaign-code/theory366/higher-history/advisory-final-supplement-v3.json')
proposal=dict(facet_id='t366-literal-general5-seam-reduction',author_alias='t366-general5-total-winding-seam-correction',parents=['compiler-general-five-fillers','compiler-general-seven-fillers','compiler-general-higher-fillers'],question=sup['new_accepted_question_for_root_registration'],tests=[sup['new_accepted_question_for_root_registration']],guards=deepcopy(sup['guards']),full_advisory_proposal_preserved=deepcopy(sup),watch_inputs=['campaign-code/theory366/higher-history/general-filler-lift-probe-proof-v1.md','theory366-publication-v2.json'],status='pending actual seam-correction producer; current264/144 negative preserved',automatic_promotions=0)
write('theory366-facet-proposal-addendum-v1.json',dict(schema='Theory366CompleteProposalConservationAddendum-v1',facets=[proposal],adjudicated_by='root',historical_book=pin('theory366-discovery-candidates-v1.json'),question_variant_registration='Additional complete accepted native author question/guards; original root generic variant retained verbatim',automatic_promotions=0))
print('PASS append-only source EOF/currentoverlay/full-general5-proposal qualification')
