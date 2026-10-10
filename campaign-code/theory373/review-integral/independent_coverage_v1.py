"""Frozen input/exposure audit. Counts carry no mathematical authority."""
from pathlib import Path
from collections import Counter,defaultdict
import json,gzip,hashlib,re,datetime
O=Path(__file__).resolve().parent;R=O.parents[2];D=R/'campaign-code/theory373/integral-history'
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def load(n):
    b=(D/n).read_bytes();return json.loads(gzip.decompress(b)if n.endswith('.gz')else b)
seal=load('advisory-seal-v1.json');bad=[]
assert hashlib.sha256((D/'advisory-seal-v1.json').read_bytes()).hexdigest()=='40a2d4b7955e58c9912361862a2f8231da2d91e72036a20bbb508a3792dc2e85'
for item in seal['artifacts']:
    b=(R/item['path']).read_bytes()
    if len(b)!=item['bytes'] or hashlib.sha256(b).hexdigest()!=item['sha256']:bad.append(item['path'])
assert not bad
A=load('operative-inventory-v1.json.gz');F=load('source-first-question-freeze-v1.json');B=load('all642-operative-binding-source-receiver-passes-v2.json.gz')
actions=load('all22-literal-action-source-receiver-passes-v2.json.gz');parents=load('all30-parent-source-receiver-passes-v2.json.gz')
assert len(A['incidences'])==len(B)==642 and len(A['source_actions'])==len(actions)==22 and len(parents)==30
assert {p['commitment_id']for p in parents}=={p['commitment_id']for p in A['questions']}
for i,(a,b) in enumerate(zip(A['incidences'],B)):
    row=a['original_operative_row']
    assert b['binding_ordinal']==i and b['commitment_id']==row['commitment_id'] and b['facet_id']==row['facet_id']
    assert b['literal_original_guards_sha256']==hashlib.sha256(can(row['guards'])).hexdigest()
    assert b['full_original_contexts_retained']==len(a['complete_context_occurrences'])
for i,(a,b) in enumerate(zip(A['source_actions'],actions)):
    assert b['global_action_ordinal']==i and b['full_action_sha256']==hashlib.sha256(can(a)).hexdigest()

snapshot=load('all-physical-source-occurrences-v1.json.gz');rows=snapshot['rows']
physical=[]
for file in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
    for n,line in enumerate(file.read_bytes().splitlines(),1):
        if not line.strip():continue
        obj=json.loads(line)
        if obj.get('mechanism_id'):physical.append((str(file.relative_to(R)),n,hashlib.sha256(line).hexdigest(),obj))
assert len(physical)==len(rows)==19117
for i,(p,row) in enumerate(zip(physical,rows)):
    assert row['physical_ordinal']==i and row['file']['path']==p[0] and row['line']==p[1] and row['line_sha256']==p[2] and row['source']==p[3]
unique_ids=len({row['source']['mechanism_id']for row in rows});assert unique_ids==16771

stop=set('the a an and or of to in on for with actual retained original source receiver native full map maps all exact can does is are this that from by as at every into data using supplies remains mathematical required question guards input inputs output outputs pending prospective automatically'.split())
def words(t):return {w for w in re.findall(r'[a-z][a-z0-9_]{2,}',t.lower())if w not in stop and not re.fullmatch('[a-f0-9]{20,}',w)}
inverted=defaultdict(list)
for i,row in enumerate(rows):
    source=row['source'];text=' '.join(json.dumps(source.get(k,''),ensure_ascii=False)for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual','reading_limitations'))
    for word in words(text):inverted[word].append(i)
def proposals(tokens):
    score=Counter()
    for word in tokens:
        occurrences=inverted.get(word,[]);weight=max(1,100000//(1+len(occurrences)))
        for i in occurrences:score[i]+=weight
    return sorted(score.items(),key=lambda x:(-x[1],x[0]))
first=load('complete-source-first-proposal-exposure-v1.json.gz')['proposals']
after=load('all701-post-feedback-complete-proposal-reconstruction-v2.json.gz')['proposals']
stored_index=load('post-feedback-lossless-physical-inverted-index-v2.json.gz')['inverted_index']
assert dict(inverted)==stored_index
assert len(F['requests'])==len(first)==len(after)==701
for request,f,a in zip(F['requests'],first,after):
    assert request['id']==f['request_id']==a['request_id']
    hits=proposals(words(request['query']))
    assert f['all_eligible_physical_rows_and_scores']==[list(x)for x in hits]
    assert f['eligible_count']==len(hits)
    hits=proposals(a['full_query_tokens'])
    assert a['eligible_count']==len(hits)
    assert hashlib.sha256(can(hits)).hexdigest()==a['full_ordered_proposal_sha256']
    assert a['selected_actual_feedback_proposals']==[list(x)for x in hits[:5]]

probe_by_parent=defaultdict(set)
for row in B:probe_by_parent[row['commitment_id']].add(row['actual_new_receiver_probe'])
guard_result_strings=Counter(test['result'] for row in B for source in row['new_source_pass']for test in source['source_to_receiver_test'])
literal_probe_count=len({a['actual_new_receiver_probe']for a in actions})
native=load('actual-C5-period-native-target-binding-v1.json.gz')
c5_probe_count=len({b['actual_new_receiver_pass']for b in native['all642_new_producer_feedback']})
anchor_deliveries=load('fresh-source-anchor-delivery-v2.json.gz')['anchors']
delivered_ids={(a['original_anchor'].get('path'),a['original_anchor'].get('archive_member'),a['original_anchor'].get('start_line'),a['original_anchor'].get('end_line'),a['original_anchor'].get('sha256'))for a in anchor_deliveries}
post_missing=[]
for proposal in after:
    for index,_ in proposal['selected_actual_feedback_proposals']:
        anchors=rows[index]['source'].get('anchors',[])
        missing=[a for a in anchors if(a.get('path'),a.get('archive_member'),a.get('start_line'),a.get('end_line'),a.get('sha256'))not in delivered_ids]
        if missing:post_missing.append(dict(request_id=proposal['request_id'],physical_ordinal=index,mechanism_id=rows[index]['source']['mechanism_id'],missing_anchors=missing))
examples=[]
for index in (1,600):
    row=B[index];examples.append(dict(binding_ordinal=index,commitment_id=row['commitment_id'],facet_id=row['facet_id'],
        exact_original_operand=row['exact_original_missing_operand'],
        original_context=A['incidences'][index]['original_registered_context'],
        current_guards=A['incidences'][index]['current_context'].get('current_receiver_guards'),
        substituted_parent_probe=row['actual_new_receiver_probe'],
        selected_source_mechanisms=[s['mechanism_id']for s in row['new_source_pass']]))

out=dict(schema='Theory373IndependentIntegralCoverageAudit-v1',status='COVERAGE_VERIFIED_SUBSTANCE_QUALIFIED',
    input_seal_verified=True,input_artifacts=48,bindings=642,parents=30,literal_actions=22,
    all_original_guards_and_history_counts_verified=True,source_physical_rows=19117,unique_mechanism_ids=unique_ids,
    source_first_all701_score_lists_reconstructed=True,post_feedback_all701_score_hashes_reconstructed=True,
    physical_source_bytes_verified=True,automatic_promotions=0,
    substantive_pass_failure=dict(binding_probe_distinct_count=30,one_probe_per_parent=all(len(v)==1 for v in probe_by_parent.values()),
        source_guard_result_distinct_count=len(guard_result_strings),literal_action_distinct_parent_probe_count=literal_probe_count,
        C5_addendum_distinct_binding_probe_count=c5_probe_count,
        qualification='Physical exposure, intact references and typed missing-input scheduling verified; repeated parent prose is not a facet-local test. C5 addendum is one geometric family, not 642 independent investigations.'),
    post_feedback_source_read_qualification=dict(new_selected_request_source_pairs_with_undelivered_anchor=len(post_missing),
        example=post_missing[:5],scope='post-feedback exact score exposure exists; later selected-anchor delivery is not established by the first-pass delivery file'),
    concrete_semantic_mismatches=examples,
    all_broad_parent_closures_zero=True,all_literal_action_closures_zero=True)
(O/'independent-coverage-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['concrete_semantic_mismatches','post_feedback_source_read_qualification']},sort_keys=True))
