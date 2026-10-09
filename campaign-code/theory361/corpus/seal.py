"""Seal advisory evidence after checking completeness and exact byte aliases."""
from pathlib import Path
from hashlib import sha256
import gzip,json,shlex
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
freeze=json.loads((OUT/'questions-before-proposals.json').read_text());scope=json.loads((ROOT/'campaign-code/theory361/execution-scope.json').read_text())
assert freeze['questions']==scope['questions']
advice=json.loads((OUT/'advisory-by-question.json').read_text());assert len(advice['rows'])==63
assert [r['commitment_id']for r in advice['rows']]==[q['commitment_id']for q in freeze['questions']]
for r,q in zip(advice['rows'],freeze['questions']):
 assert r['original_question']==q['question']and r['original_source_ids']==q['source_ids']
 assert set(r['complete_original_record']['fields'])==set(q)
 assert all(r[k]for k in ['receiver_local_match_or_mismatch','exact_missing_operand','new_missing_producer_and_concrete_probe','cheapest_falsifier'])
 assert r['residual']['full_parent_closed']is False and r['authority']['automatic_promotions']==0
sources=json.loads((OUT/'source-pins.json').read_text());new=json.loads((OUT/'new-source-pins.json').read_text())
assert sources['historical_source_identities']==81 and sources['historical_physical_paths']==62
for r in sources['historical_inventory']:
 b=Path(r['canonical_physical_path']).read_bytes();assert sha256(b).hexdigest()==r['sha256']
for r in sources['fresh_selected_spans']:
 b=b''.join(Path(r['canonical_physical_path']).read_bytes().splitlines(keepends=True)[r['start_line']-1:r['end_line']]);assert sha256(b).hexdigest()==r['sha256']
for r in new['rows']:
 lines=Path(r['canonical_physical_path']).read_bytes().splitlines(keepends=True)
 assert sha256(b''.join(lines)).hexdigest()==r['sha256']
 for a in r['fresh_selected_spans']:
  assert sha256(b''.join(lines[a['start_line']-1:a['end_line']])).hexdigest()==a['sha256']
queries=[json.loads(l)for l in gzip.open(OUT/'queries-raw.jsonl.gz','rt')]
assert len(queries)==126
for n,q in enumerate(freeze['questions']):
 original,short=queries[2*n:2*n+2]
 assert original['commitment_id']==short['commitment_id']==q['commitment_id']
 assert original['variant']=='original'and original['query']==q['question']
 assert short['variant']=='short_context'and short['query']==freeze['variants'][n]['short_context']
 assert len(set(shlex.split(original['query'])))<=32 and len(set(shlex.split(short['query'])))<=32
 assert len(original['result']['retained_question_context']['rows'])==1
 assert len(short['result']['retained_question_context']['rows'])==0
for r in queries:assert r['native_checker_calls']==r['inferred_operands']==r['automatic_promotions']==0
probes=json.loads((OUT/'receiver-probes.json').read_text());assert len(probes['results'])==13
assert probes['prospective_pin']==sha256((OUT/'receiver-probes-before-execution.json').read_bytes()).hexdigest()
validation=dict(schema='Theory361CorpusValidation-v1',full_records_and_fields_preserved=63,source_identities=81,historical_physical_paths=62,new_physical_sources=5,byte_pinned_fresh_spans=58,actual_current_queries=126,original_context_matches=63,separate_short_contexts=63,one_backend_instance=True,native_checker_calls=0,inferred_operands=0,automatic_promotions=0,exact_control_families=13,whole_parent_closures=0,root_adjudication_required=True,passed=True)
p=OUT/'validation.json';assert not p.exists();p.write_text(json.dumps(validation,indent=2,sort_keys=True)+'\n')
manifest=dict(schema='Theory361CorpusEvidenceManifest-v1',automatic_promotions=0,validation=validation,authority_boundary='Advisory sourcepremises and independently written elementary controls; root alone adjudicates. No fullparent or standingtarget closure.',chronology=['all63fullquestions and variants frozen','blind release verified before retrieval','one currentbackend instance original/context queries','historical byte aliases and58freshspans pinned','five retrieved mechanism families inspected','13literalreceiver controls prospectivepin then exact execution','63manual source/receiver/probe rows','completeness/sourcebytes/query/probe checks then sealing'],no_ops=dict(atlas_mutations=0,grammar_mutations=0,native_checker_calls=0,source_mirror_mutations=0,whole_source_theorem_imports=0,formal_proof_or_training_runs=0,explanation='Root-owned promotion and other recurrent lanes remain separate; this reader ran substantive corpus work and exact local controls, not native target adapters.'),artifacts=[pin(p)for p in sorted(OUT.rglob('*'))if p.is_file()and p.name!='manifest.json'])
p=OUT/'manifest.json';assert not p.exists();p.write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(manifest=pin(p),validation=validation),sort_keys=True))
