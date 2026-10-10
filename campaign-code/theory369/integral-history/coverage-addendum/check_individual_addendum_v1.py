"""Conservation/pin checker; not a mathematical semantic-coverage theorem."""
from pathlib import Path
import hashlib,json,functools
O=Path(__file__).resolve().parent;B=O.parent
@functools.lru_cache(maxsize=None)
def raw(p):return Path(p).read_bytes()
def checkpin(p):
 b=raw(p['path']);assert len(b)==p['bytes'],p['path']
 assert hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
 return b
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
a=json.loads((O/'advisory-addendum-v1.json').read_text())
facets=json.loads(checkpin(a['individual_facet_feedback']))['records']
bindings=json.loads(checkpin(a['operative_parent_facet_feedback']))['records']
actions=json.loads(checkpin(a['source_action_feedback']))['records']
producers=json.loads(checkpin(a['required_producer_registry']))['records']
inc=json.loads((B/'assigned-operative-incidences-v1.json').read_text())
ss=json.loads((O/'individual-source-hypotheses-v1.json').read_text())
assert len(facets)==137 and len(set(x['facet_id'] for x in facets))==137
assert len(bindings)==420 and len({(b['parent'],b['facet_id']) for b in bindings})==420
assert { (b['parent'],b['facet_id']) for b in bindings }=={(b['commitment_id'],b['facet_id']) for b in inc}
assert len(set(b['parent'] for b in bindings))==30
assert len(actions)==22 and len(producers)==137
assert len(set(f['new_individual_source_hypothesis_investigation'] for f in facets))==137
assert len(set(f['question_proposal_probe_feedback']['probe'] for f in facets))==137
assert len(set(f['question_proposal_probe_feedback']['proposal'] for f in facets))==137
assert len(set(f['question_proposal_probe_feedback']['feedback'] for f in facets))==137
assert all(f['automatic_promotions']==0 and f['broader_facet_and_parent_remain_pending'] for f in facets)
assert all(not b['parent_closure_authorized'] and not b['original_native_parent_bridge_executed'] for b in bindings)
assert a['broad_original_constructors_not_executed_count']==137
for i,b in enumerate(bindings):
 assert b['full_original_operative_incidence']==inc[i]
 assert b['individual_substantive_facet_pass_ref']['sha256']==a['individual_facet_feedback']['sha256']
 j=int(b['individual_substantive_facet_pass_ref']['json_pointer'].split('/')[-1])
 assert facets[j]['facet_id']==b['facet_id']
 assert b['specific_new_probe']==facets[j]['question_proposal_probe_feedback']['probe']
old=json.loads((B/'advisory-v1.json').read_text())
oldpins=[]
for p in list(a['old_packet_preserved'].values())+old['coverage']+[old['proof']]:
 checkpin(p);oldpins.append(p)
def historical_pins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}.issubset(x):yield x
  for v in x.values():yield from historical_pins(v)
 elif isinstance(x,list):
  for v in x:yield from historical_pins(v)
historical_pin_count=0
for p in historical_pins(old):checkpin(p);historical_pin_count+=1
# Verify whole source-card files, exact line pins and complete retained record,
# without declaring unread primary text to have been read.
sourcecardfiles=set();anchorpaths=set()
for i,(f,s) in enumerate(zip(facets,ss)):
 z=s['selected_full_original_source']; file=z['file'];b=checkpin(file)
 sourcecardfiles.add(file['path']);line=b.splitlines()[z['line']-1]
 assert hashlib.sha256(line).hexdigest()==z['line_sha256']
 assert json.loads(line)==z['source']
 assert f['selected_mechanism_id']==z['source'].get('mechanism_id')
 checkpin(f['fresh_source_retrieval_receipt'])
 for p in f['actual_pinned_new_mathematical_inputs']:checkpin(p)
 for anchor in z['source'].get('anchors',[]):
  p=anchor.get('path');h=anchor.get('sha256')
  if p and h:
   assert hashlib.sha256(raw(p)).hexdigest()==h,(i,p)
   anchorpaths.add(p)
for p in json.loads(checkpin(a['native_source_pins']))['sources']:checkpin(p)
checkpin(a['mathematical_qualification'])
for p in a['new_input_pins'].values():checkpin(p)
for i,f in enumerate(facets):
 checkpin(f['guarded_successor_missing_producer_ref'])
 assert producers[i]['id'].endswith(f['facet_id'])
 assert producers[i]['registration_authority'].startswith('private campaign-local')
assert all(p.stat().st_size<100_000_000 for p in O.iterdir() if p.is_file())
receipt={'schema':'Theory369IndividualCoverageConservationCheck-v1','status':'PASS',
 'automatic_promotions':0,'baseline':'7db0dad2','distinct_individual_source_comparisons':137,
 'distinct_individual_probes':137,'operative_parent_facet_bindings':420,'parents':30,
 'accepted_source_actions_retained':22,'full_source_card_files_verified':len(sourcecardfiles),
 'physical_source_anchor_files_digest_verified':len(anchorpaths),
 'old_advisory_pins_unchanged':oldpins,'all_files_below100MB':True,
 'all_nested_prior_advisory_artifact_pins_verified':historical_pin_count,
 'genuinely_uncovered_individual_investigations':[],
 'broad_original_native_constructors_remain_pending':137,
 'mathematical_authority_boundary':'This validates exact refs, distinct handwritten passes, source pins and conservation; it is NOT a theorem that counts imply mathematical relevance, source theorem certification, native integration or parent closure.'}
(O/'individual-addendum-check-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
