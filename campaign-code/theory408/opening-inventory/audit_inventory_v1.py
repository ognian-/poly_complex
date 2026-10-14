"""Independent set/projection audit of the exact opening extraction; no research credit."""
import gzip,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent

def read(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 p=Path(p);p=p.relative_to(ROOT) if p.is_absolute() else p;b=(ROOT/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,v):
 (OUT/n).write_text(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return pin(OUT/n)
def pairs(o,k='rows'):
 return {(r['commitment_id'],r['facet_id']) for r in o[k]}
inv=read(str(OUT.relative_to(ROOT)/'inventory-v1.json'));lit=read(str(OUT.relative_to(ROOT)/'literal-mapping-v1.json.gz'))
p=read('campaign-code/theory407/root/successor-test-portfolio-v1.json');old=read('campaign-code/theory406/root/successor-test-portfolio-v1.json')
op=read('campaign-code/theory407/root/operative-successor-view-v1.json');life=read('campaign-code/theory407/root/local-debt-lifecycle-v1.json')
assert pairs(lit)==set(map(tuple,op['operative_pairs']))
assert set(map(tuple,lit['completed_input_pairs']))==pairs(life,'completed_bindings')==pairs(p,'completed_literal_inputs')
q=read(p['new_discovery_handoff']['path'])['questions'];oq=read(old['new_discovery_handoff']['path'])['questions']
qp={(r['id'],n) for r in q for n in r['tests']};oqp={(r['id'],n) for r in oq for n in r['tests']}
assert oqp<=qp and len(qp)==2529 and len(qp-oqp)==188
sq=read(p['source_consumer_probes']['path'])['rows'];osq=read(old['source_consumer_probes']['path'])['rows']
sp={(r['source_id'],r['consumer_test_ordinal']) for r in sq};osp={(r['source_id'],r['consumer_test_ordinal']) for r in osq}
assert osp<=sp and sp-osp=={('bms2-1802.03261v2-actual-root-PD',26),('bms2-1802.03261v2-actual-root-PD',27)}
allord=[];allowner=[];alld=[];alls=[]
for role,rp in inv['roles'].items():
 r=read(rp['path']);allord+=r['test_ordinals'];allowner+=r['owned_literal_binding_row_indices'];alld+=list(map(tuple,r['discovery_question_index_and_consumer_ordinal']));alls+=r['source_consumer_row_indices']
 for t in r['tests']:
  assert t['predecessor_literal_binding_row_indices']==[lit['rows'][i]['predecessor_array_index'] for i in t['literal_binding_row_indices']]
  assert all(f in p['tests'][t['ordinal']-1] for f in t['exact_remaining_clause_refs'])
assert sorted(allord)==list(range(1,90)) and sorted(allowner)==list(range(2299))
assert len(alld)==len(set(alld))==2529 and sorted(alls)==list(range(341))
# All copied evidence pins are exact and stable. Mirrored source bytes remain unread.
for rp in read(str(OUT.relative_to(ROOT)/'seal-v1.json'))['artifacts']:
 assert pin(rp['path'])==rp
qual=read(inv['complete_inputs']['mandatory_current_receiver_qualifications']['path'])['qualifications'];assert len(qual)==24
thorin=[r for r in qual if r['record_id'].startswith('t407-')];assert sorted(r['ordinal'] for r in thorin)==[8,13,14,41,49,64]
for r in thorin: assert 'epsilon' in r['current_statement'] and 'fixed bounded Laplace window' in r['current_statement']
dpp=next(r for r in q if r['id']=='t407-integral-indexed-DPP-ring-order');assert dpp['tests']==[56,61,72,75] and dpp['discovery_misbinding_qualification']
review=write('independent-opening-audit-v1.json',dict(schema='Theory408IndependentOpeningAudit-v1',status='PASS',baseline_commit=inv['baseline_commit'],inventory=pin(OUT/'inventory-v1.json'),counts=inv['counts'],role_counts=inv['role_counts'],current_qualifications=24,mandatory_thorin_ordinal_qualifications=[8,13,14,41,49,64],operative_projection_equals_lifecycle=True,old_binding_row_indices_newly_completed=[299,344,1263],original_stable_binding_ids_newly_completed=[2392,2391,2390],complete_context_and_variant_refs_preserved=True,all_discovery_and_source_consumer_pairs_assigned_once=True,inherited_discovery_pairs_retained=len(oqp),new_discovery_questions=len(q)-len(oq),new_discovery_pairs=len(qp-oqp),inherited_source_pairs_retained=len(osp),new_source_pairs=[list(x) for x in sorted(sp-osp)],DPP_original_and_secondary_questions_preserved=True,execution_index_warning='Role literal binding indices address the opening 2299-row literal map. Use predecessor indices or each full_binding/full_routing ref when reading the frozen 2302-row 407 manifests. Per-test full inherited clauses intentionally include completed inputs; use the lifecycle to distinguish inputs from pending tests.',stale_prepublication_wording='Test87 postactivation407 obligation is completed by frozen public validation; current trajectory work needs changed contracts/requests and equal actual checker budgets.',mathematical_execution_credit=0,source_reading_credit=0,automatic_promotions=0,root_adoption_required=True))
seal=write('final-seal-v1.json',dict(schema='Theory408OpeningInventoryFinalSeal-v1',status='PASS-SEALED-ADVISORY',baseline_commit=inv['baseline_commit'],inventory=pin(OUT/'inventory-v1.json'),independent_audit=review,artifacts=[pin(x) for x in sorted(OUT.iterdir()) if x.is_file() and x.name!='final-seal-v1.json'],automatic_promotions=0,root_adoption_required=True))
print(json.dumps(dict(audit=review,seal=seal),indent=2))
