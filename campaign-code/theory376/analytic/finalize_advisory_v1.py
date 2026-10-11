"""Seal the owned advisory, preserving all consulted proof versions."""
from pathlib import Path
import json,gzip,hashlib,tarfile,io
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha(b)}
def put(n,x):
 (D/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
 return pin(D/n)

# Lossless archival removes duplicate intermediate text without dropping evidence.
raw=D/'inventory-full-v1.json'
if raw.exists():
 b=raw.read_bytes();original={'path':str(raw.relative_to(ROOT)),'bytes':len(b),'sha256':sha(b)}
 with (D/'inventory-full-v1.json.gz').open('wb')as f:
  with gzip.GzipFile(fileobj=f,mode='wb',filename='',mtime=0)as z:z.write(b)
 assert gzip.decompress((D/'inventory-full-v1.json.gz').read_bytes())==b
 raw.unlink()
else:
 b=gzip.decompress((D/'inventory-full-v1.json.gz').read_bytes())
 original={'path':str(raw.relative_to(ROOT)),'bytes':len(b),'sha256':sha(b)}
inv=json.loads(b)
assert original['sha256']=='cd0f28d0bbdc4e5d219294e5aea843ec2836c026b04be3db3d141790258cd300'
put('inventory-archive-v1.json',{'uncompressed_original':original,'lossless_archive':pin(D/'inventory-full-v1.json.gz'),'adapter_invocations':1})
scratch=sorted(set(D.glob('facet-read-*.txt'))|set(D.glob('semantic-read-*.txt'))|set(D.glob('semantic-contexts-*.json'))|set(D.glob('facet-texts-*.json')))
if scratch:
 members=[pin(p)for p in scratch]
 with (D/'reading-intermediates-v1.tar.gz').open('wb')as out:
  with gzip.GzipFile(fileobj=out,mode='wb',filename='',mtime=0)as gz:
   with tarfile.open(fileobj=gz,mode='w')as tf:
    for p in scratch:
     data=p.read_bytes();ti=tarfile.TarInfo(p.name);ti.size=len(data);ti.mtime=0;tf.addfile(ti,io.BytesIO(data))
 with tarfile.open(D/'reading-intermediates-v1.tar.gz','r:gz')as tf:
  for p in scratch:assert tf.extractfile(p.name).read()==p.read_bytes()
 for p in scratch:p.unlink()
 put('reading-intermediates-archive-v1.json',{'members':members,'lossless_archive':pin(D/'reading-intermediates-v1.tar.gz'),'role':'Exact reading projections; full original inventory is separately preserved.'})

facets=json.loads((D/'facet-passes-v1.json').read_text())
scoped=json.loads((D/'scoped-records-v1.json').read_text())
family={r['id']:r['proof']['path'] for r in scoped}
typed=[];pending=[]
for r in scoped:
 proof=r['proof']['path']
 fam=[k for k,v in json.loads((D/'probe-families-v1.json').read_text()).items()if v['proof']['path']==proof]
 fr=[f for f in facets if set(f['families'])&set(fam)]
 parents=sorted(set(p for f in fr for p in f['parents']))
 rr=dict(r,record_kind='scoped-result-candidate',parents=parents,watched_facet_ids=[f['facet_id']for f in fr],
  append_only_qualifications=[pin(D/'proof-qualifications-v1.md'),pin(D/'proof-qualifications-v2.md')],
  source_certification='Exact source-byte/span exposure only; full source theorem/dependency certification is not claimed.',
  remaining_operand=r['residual'],semantic_executable=False,formal_verification_claimed=False)
 typed.append(rr)
 pending.append({'id':r['id']+'-remaining-original-receiver','record_kind':'pending-question-candidate','parents':parents,
  'question':r['residual'],'watched_producer':r['id'],'guards':r['guard'],'evidence':[r['proof']],
  'original_parent_closed':False,'automatic_promotions':0})
put('typed-records-v1.json',typed);put('pending-companions-v1.json',pending)

# Re-exposure after feedback: read the actual pinned source bytes again and bind
# their precise spans to changed questions, without claiming full-paper verification.
sources=json.loads((D/'primary-exposure-v1.json').read_text())
af=[]
for row in sources:
 a=row.get('primary_anchor')
 if not a:continue
 p=ROOT/a['path'];data=p.read_bytes()
 assert sha(data)==a['sha256']
 lines=data.decode().splitlines()[a['start_line']-1:a['end_line']]
 af.append({'global_ordinal':row.get('global_ordinal'),'primary_anchor':a,
  'source_bytes_reverified':True,'span_read_after_feedback':True,'span_text':'\n'.join(lines),
  'receiver_feedback_proof':pin(D/'literal-source-and-receiver-probes-v1.md'),
  'authority':'Source mechanism exposure; original receiver hypotheses are adjudicated locally.'})
put('afterfeedback-primary-review-v1.json',{'spans':af,'full_source_certification':False,'automatic_promotions':0})

counts=json.loads((D/'coverage-check-v1.json').read_text())
assert counts['status']=='PASS'
coverage_paths=['binding-passes-v1.json.gz','facet-passes-v1.json','parent-passes-v1.json','source-action-passes-v1.json','coverage-check-v1.json']
advisory={
 'schema':'Theory376AnalyticAdvisory-v1','status':'sealed for fresh independent review; root adjudication pending',
 'baseline_commit':'0aaa59e885b83b812ab45ec901e9e44bdf51937e',
 'predecessor_scope':pin(ROOT/'planning/after-theory375/scope-v1.json'),
 'blind_gate':pin(ROOT/'campaign-code/theory376/blind/seal-v1.json'),
 'counts':counts['counts'],'scoped_candidates':pin(D/'typed-records-v1.json'),'pending_companions':pin(D/'pending-companions-v1.json'),
 'coverage':[pin(D/p)for p in coverage_paths],
 'full_original_inventory':pin(D/'inventory-archive-v1.json'),
 'completed_local_inputs':inv['completed_local_input_indices'],
 'completed_input_policy':'Eleven inherited local inputs are preserved as inputs; none is counted as a new ritual replay.',
 'context_hash_semantics':{'complete_context_refs':'Adapter literal full-context references and canonical hashes, unchanged.',
  'complete_context_canonical_sha256':'Hash of recursively decoded semantic projection; json.dumps(sort_keys=True,ensure_ascii=False,separators=(comma,colon)). This intentionally differs from Adapter literal hashes.',
  'literal_original_operative_row':'Exact copied Adapter original operative row.',
  'literal_current_context':'Exact copied Adapter current context.',
  'full_original_contexts':'Retained without loss in the compressed inventory, with decompressed SHA256 pinned.'},
 'frozen_trajectory':pin(D/'question-proposal-probe-feedback-v1.json'),
 'source_exposure':pin(D/'primary-exposure-v1.json'),'afterfeedback_primary':pin(D/'afterfeedback-primary-review-v1.json'),
 'source_authority':'Fresh primary spans and byte pins are exposure, not certification of all source statements or external proof dependencies.',
 'complete_candidate_exposure':pin(D/'complete-current-exposure-v1.json.gz'),
 'root_full_source_metadata_receipt':pin(ROOT/'campaign-code/theory376/root/metadata/receipt.json'),
 'root_full_written_receipt':pin(ROOT/'campaign-code/theory376/root/written-proposals/receipt-v1.json'),
 'queries':[pin(p)for p in sorted(D.glob('search-*.json'))],
 'append_only_qualifications':[pin(D/'proof-qualifications-v1.md'),pin(D/'proof-qualifications-v2.md')],
 'narrow_lifecycle_recommendations':{'whole_integrated_reset':'Literal t375 local improvement answered; exact CP scalar reset plus same-marginal entropy bound. Optimal entropy/completeLSI parent remains pending.',
  'inverseweighted_hostile_duplicates':'Literal finite Exp(1) operator-reapplication answered in qualifications-v2, including s=0 and both shifted legs; original infinite-mean family treated separately in fractional proof. Root may retire only that operand.',
  'broad_parents':'All seventeen broad original parents remain pending.'},
 'recurrent_lanes':pin(D/'recurrent-lanes-v1.json'),
 'trajectory_policy':'Root owns execution/evaluation/model-card; analytic traces are guarded proposal/probe/hostile inputs. No analytic training/holdout score claimed.',
 'math_authority':'Receiver-local written proofs and separately labelled exact computational checks/diagnostics; no Lean kernel claim.',
 'native_ports_created':0,'original_parent_closures':0,'automatic_promotions':0,
 'strongest_successor_frontier':['Optimal entropy-production beyond CP reset sharpness on the original reference.',
 'Original-law physical evaluator or native changed-cusp stochastic DAG with certified cost.',
 'Actual original81/E81/metric/core maps and general unbounded conditional entropy equality.',
 'Contact universal heat contractions and fixed-carrier state/period comparison.']}
put('advisory-v1.json',advisory)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
seal={'schema':'Theory376AnalyticSeal-v1','files':files,'advisory':pin(D/'advisory-v1.json'),
 'immutable_versions':True,'automatic_promotions':0,'root_only_promoter':True}
put('seal-v1.json',seal)
for r in files:
 assert pin(ROOT/r['path'])==r
print(json.dumps({'advisory':pin(D/'advisory-v1.json'),'seal':pin(D/'seal-v1.json'),'counts':counts['counts'],'file_count':len(files)},indent=2))
