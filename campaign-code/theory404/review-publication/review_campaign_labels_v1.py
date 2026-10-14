#!/usr/bin/env python3
"""Audit missed interpolated literal campaign labels without rewriting history."""
from pathlib import Path
from hashlib import sha256
import io,json,re,sys,tokenize
ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory404/'
sys.path.insert(0,str(ROOT/D/'publication-engineering'))
import inherited_logic_v1 as adapter
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def main():
 sites=[]
 for name,ref in adapter.SOURCES.items():
  source=adapter._raw(ref).decode()
  for token in tokenize.generate_tokens(io.StringIO(source).readline):
   if token.type==getattr(tokenize,'FSTRING_MIDDLE',-1)and re.search(r'(?i)(theory|t)(402|403|404)|(?<![0-9])(402|403|404)(?![0-9])',token.string):
    sites.append(dict(implementation=ref,line=token.start[0],literal=token.string,expected_campaign_literal=adapter._advance(token.string),token_type=tokenize.tok_name[token.type]))
 assert len(sites)==3
 assert {(s['implementation']['path'],s['line'])for s in sites}=={('campaign-code/theory403/publication-prep/publish_scoped_math_v1.py',151),('campaign-code/theory403/publication-prep/assemble_records_v1.py',67),('campaign-code/theory403/publication-prep/assemble_records_v1.py',71)}
 manifest=read('theory404-work-evidence-manifest-v1.json');selected=read(D+'root/selected-records-input-v2.json')['records'];by={r['id']:r for r in selected}
 works=[];seen=[]
 for ref in manifest['works']:
  assert pin(ref['path'])==ref
  n=int(re.fullmatch(r'work-([0-9]+)\.md',ref['path'])[1]);text=(ROOT/ref['path']).read_text();oldpath=f'evidence/Theory403-work-{n}-v1.json'
  assert '\nTheory403 root-adjudicated mathematical phase.\n'in text
  assert f'[evidence record]({oldpath})'in text
  evidence=read(oldpath);assert evidence['schema']=='Theory404WorkEvidence-v1'and evidence['work']==n and evidence['automatic_promotions']==0
  assert evidence['statements']==[by[r]['statement']for r in evidence['records']]
  assert evidence['remaining_operands']==[by[r]['remaining_operand']for r in evidence['records']]
  for r in evidence['records']:assert r.startswith('t404-');seen.append(r)
  assert pin(evidence['admission']['path'])==evidence['admission']
  works.append(dict(work=n,frozen_work=ref,frozen_evidence=pin(oldpath),actual_evidence_schema=evidence['schema'],record_ids=evidence['records'],proposed_corrected_view=f'campaign-code/theory404/work-views/work-{n}-v2.md',proposed_exact_evidence_alias=f'evidence/Theory404-work-{n}-v2.json'))
 assert [r['work']for r in works]==list(range(42254,42274))and set(seen)==set(by)
 cfg=read('theory404-search-current-v1.json');display=cfg['documentation_change'];assert display.startswith('Theory403 publishes 89 ')
 assert cfg['schema']=='Theory404CurrentSearch-v1'and cfg['documentation_revision']=='theory404-v1'
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory404-search-current-v1.json').read_bytes()
 result=dict(schema='Theory404IndependentCampaignLabelReview-v1',status='PASS-WITH-ADDITIVE-LABEL-CORRECTION-REQUIRED',automatic_promotions=0,independent_of_primary=True,prior_seal=pin(D+'review-publication/seal-v1.json'),adapter=pin(D+'publication-engineering/inherited_logic_v1.py'),python_tokenizer_version=sys.version.split()[0],pinned_implementation_sources_scanned=len(adapter.SOURCES),missed_campaign_literal_sites=sites,
  cause='The adapter transforms NUMBER, STRING, NAME and COMMENT tokens but omits FSTRING_MIDDLE emitted by the actual Python tokenizer. The interpolated literal segments therefore retain Theory403, while ordinary strings carrying schemas, record IDs, source paths and current authority identifiers transform to Theory404.',
  affected_work_count=20,affected_works=works,all_work_records_from_selected_theory404=True,all89_selected_record_ids_covered=True,all_evidence_statements_and_residuals_match_selected_records=True,
  affected_configuration_display=dict(configuration=pin('theory404-search-current-v1.json'),active_alias=pin('search-current.json'),json_pointer='/documentation_change',frozen_value=display,corrected_display_value=display.replace('Theory403 publishes ','Theory404 publishes ',1),schema_and_revision_already_correct=True),
  mathematical_authority_unchanged=True,native_or_service_execution_changed=False,prior_review_scope_qualification='The prior installation review checked installed selected rows, service prefix, active snapshot equality, and ledger preservation; it did not inspect these generated campaign display literals. Those checks remain valid. This additive audit explicitly covers the missed labels and basenames.',
  recommended_root_correction=['Preserve all frozen v1 work, evidence, manifest and configuration bytes and hashes.','Create20 corrected work views under campaign-code/theory404/work-views/ changing only the campaign heading and evidence hyperlink.','Create correctly named evidence/Theory404-work-N-v2.json aliases with byte-identical evidence content.','Publish a root-adjudicated exact old-to-corrected mapping, link it from current synthesis/frontier and successor annotations, and explicitly qualify the legacy config.documentation_change display.','Keep the operational config and reviewed mathematics unchanged; do not infer corrected authority from filename alone.','For successor engineering, add a versioned FSTRING_MIDDLE-aware adapter fixture and test the rendered literal strings, without rewriting the running pinned adapter.'],
  pending='Root additive correction and independent validation of its exact mapping; no frozen artifact was changed by this audit.')
 target=ROOT/D/'review-publication/campaign-label-review-v1.json';payload=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode();assert not target.exists();target.write_bytes(payload)
 print(json.dumps(dict(status=result['status'],source_sites=3,work_views=20,selected_records_covered=89,mathematical_authority_unchanged=True)))
if __name__=='__main__':main()
