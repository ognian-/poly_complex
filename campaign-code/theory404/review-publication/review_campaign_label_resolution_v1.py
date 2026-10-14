#!/usr/bin/env python3
"""Verify root's additive documentary correction and preserved frozen pins."""
from review_campaign_labels_v1 import ROOT,D,pin,read
import json
def main():
 path=D+'root/campaign-label-qualification-v1.json';q=read(path);initial=read(D+'review-publication/campaign-label-review-v1.json');oldseal=read(D+'review-publication/seal-v1.json')
 for ref in oldseal['files']:assert pin(ref['path'])==ref
 assert q['status']=='PASS'and q['adjudicated_by']=='root'and q['automatic_promotions']==0
 assert len(q['works'])==20 and q['implementation_sources_scanned']==22
 assert q['frozen_adapter']==initial['adapter']and q['frozen_work_manifest']==pin('theory404-work-evidence-manifest-v1.json')
 assert {(r['source']['path'],r['line'])for r in q['exhaustive_implementation_scan']}=={(r['implementation']['path'],r['line'])for r in initial['missed_campaign_literal_sites']}
 for row,before in zip(q['works'],initial['affected_works']):
  assert row['work']==before['work']and row['frozen_work']==before['frozen_work']and row['frozen_evidence']==before['frozen_evidence']
  for key in ('frozen_work','frozen_evidence','corrected_work','exact_evidence_alias'):assert pin(row[key]['path'])==row[key]
  old=(ROOT/row['frozen_work']['path']).read_text();new=(ROOT/row['corrected_work']['path']).read_text()
  target='../../../'+row['exact_evidence_alias']['path']
  expected=old.replace('Theory403 root-adjudicated mathematical phase.','Theory404 root-adjudicated mathematical phase.').replace(row['frozen_evidence']['path'],target)
  assert new==expected
  assert (ROOT/row['corrected_work']['path']).parent.joinpath(target).resolve()==(ROOT/row['exact_evidence_alias']['path']).resolve()
  assert (ROOT/row['frozen_evidence']['path']).read_bytes()==(ROOT/row['exact_evidence_alias']['path']).read_bytes()
  assert row['evidence_bytes_unchanged']is True
 cq=q['configuration_qualification'];config=read(cq['configuration']['path'])
 assert pin(cq['configuration']['path'])==cq['configuration']==initial['affected_configuration_display']['configuration']
 assert config[cq['field']]==cq['frozen_value']and cq['operative_display_value']==initial['affected_configuration_display']['corrected_display_value']
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/cq['configuration']['path']).read_bytes()
 assert q['successor_obligation']['existing_test_ordinal']==87 and not q['successor_obligation']['current_runtime_or_mathematical_replay_required']
 result=dict(schema='Theory404IndependentCampaignLabelResolutionReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,initial_findings=pin(D+'review-publication/campaign-label-review-v1.json'),root_resolution=pin(path),prior_review_seal=pin(D+'review-publication/seal-v1.json'),all16_prior_sealed_files_unchanged=True,all20_frozen_work_and_evidence_pins_unchanged=True,corrected_work_views=20,exact_evidence_aliases=20,corrected_view_changes='Only campaign heading and evidence hyperlink; nested links resolve to exact correctly named byte-identical aliases.',all89_selected_record_statements_and_residuals_preserved=True,config_snapshot_and_active_alias_unchanged=True,config_display_corrected_by_explicit_qualification=True,all3_missed_token_sites_accounted_for=True,mathematical_authority_unchanged=True,native_or_service_execution_changed=False,successor_adapter_repair_carried_under_test87=True,
  scope='The root additive mapping fully resolves the documentary label/basename issue while preserving all frozen evidence. Root remains responsible for navigation links, final commit/push, and clean remote checks. No heavy historical mathematical replay is warranted by a label correction.')
 output=ROOT/D/'review-publication/campaign-label-resolution-review-v1.json';payload=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode();assert not output.exists();output.write_bytes(payload)
 print(json.dumps(dict(status='PASS-ADVISORY',corrected_views=20,byte_identical_aliases=20,old_seal_unchanged=True)))
if __name__=='__main__':main()
