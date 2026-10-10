from pathlib import Path
from collections import defaultdict
import hashlib, json, gzip, re

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
LANE = ROOT/'campaign-code/theory372/integral-history'
def canon(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(path):
    path=Path(path); raw=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)), 'bytes':len(raw), 'sha256':hashlib.sha256(raw).hexdigest()}
def load(name):
    raw=(LANE/name).read_bytes()
    return json.loads(gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw)
def save(name,value):
    raw=canon(value)+b'\n'
    if name.endswith('.gz'):raw=gzip.compress(raw,mtime=0)
    (OUT/name).write_bytes(raw)
    return pin(OUT/name)

actions=load('all22-literal-source-action-passes-v1.json.gz')['rows']
freeze=load('before-constructor-question-freeze-v2.json')
by_id={r['id']:r for r in freeze['requests']}
correct=[]
paper_actions=defaultdict(list)
for ordinal, action in enumerate(actions):
    request=by_id['sourceaction.'+str(ordinal)]
    proposal=load('proposals/sourceaction.'+str(ordinal)+'.json.gz')
    assert proposal['request']==request
    ref=request['whole_literal_action_ref']
    assert ref['canonical_sha256']==hashlib.sha256(canon(action['literal_action'])).hexdigest()
    parent=action['commitment_id']
    positive='Native degree2 integral-preimage and lifting-volume component supplied; broad affine/native realization remains pending.' if ordinal==7 else 'No entire literal source action fulfilled by the new local mathematics.'
    correct.append({'source_action_global_ordinal':ordinal,'commitment_id':parent,'parent_local_action_index':action['action_index'],
                    'whole_literal_action_ref':ref,'correct_existing_proposal':pin(LANE/('proposals/sourceaction.'+str(ordinal)+'.json.gz')),
                    'correct_request_id':request['id'],'previous_v1_attached_request_id':action['actual_prospective']['request']['id'],
                    'v1_attachment_correct':action['actual_prospective']['request']['id']==request['id'],
                    'reviewed_local_component':positive,'literal_source_action_closed':False})
    source=action['literal_action']['full_root_retained_source_action']['action']
    for anchor in source.get('source_anchors',[]):
        match=re.search(r'arxiv/(\d{4}\.\d{5})',anchor['path'])
        if match and parent not in paper_actions[match[1]]:paper_actions[match[1]].append(parent)
save('corrected-source-action-query-bindings-v1.json', {'schema':'Theory372IntegralSkepticSourceActionBindingCorrection-v1',
     'original_pass_packet':pin(LANE/'all22-literal-source-action-passes-v1.json.gz'),
     'global_ordinals_distinct_from_parent_local_action_indices':True,'wrong_v1_bindings':21,'rows':correct,
     'unreachable_v1_local_fulfillment_flags':[7,17],'ordinal17_not_a_filling_action':True,
     'source_actions_closed':0,'automatic_promotions':0,'status':'Existing queries correctly linked; advisory correction for root publication'})

proof_papers=set()
for reading in load('source-readings-v1.json')['rows']:
    match=re.search(r'arxiv/(\d{4}\.\d{5})',reading['source_pin']['path'])
    if match:proof_papers.add(match[1])
groups=defaultdict(list)
snapshot=load('source-mechanism-snapshot-v1.json.gz')
physical=0
for sourcepin in snapshot['pins']:
    raw=(ROOT/sourcepin['path']).read_bytes()
    assert len(raw)==sourcepin['bytes'] and hashlib.sha256(raw).hexdigest()==sourcepin['sha256']
    for line_number,line in enumerate(raw.splitlines(),1):
        if not line.strip():continue
        record=json.loads(line);physical+=1
        groups[record['mechanism_id']].append({'file_pin':sourcepin,'line':line_number,
              'line_sha256':hashlib.sha256(line).hexdigest(),'record':record})
variants=[]; relevant=[]
for mechanism_id, occurrences in groups.items():
    first=occurrences[0]['record']
    changed=[occ for occ in occurrences[1:] if occ['record']!=first]
    if not changed:continue
    # Mechanism IDs are not guaranteed to contain their paper identifier.
    # Retain every paper reference in each complete variant, including anchors.
    papers=set(re.findall(r'\d{4}\.\d{5}',json.dumps([o['record'] for o in occurrences],ensure_ascii=False)))
    row={'mechanism_id':mechanism_id,'first_occurrence_selected_by_lane':occurrences[0],
         'all_nonidentical_later_occurrences':changed,
         'union_differing_fields':sorted({k for occ in changed for k in set(first)|set(occ['record']) if first.get(k)!=occ['record'].get(k)}),
         'paper_ids':sorted(papers),'selected_exact_source_papers':sorted(papers&proof_papers),
         'named_literal_source_action_parents':sorted({parent for paper in papers for parent in paper_actions.get(paper,[])})}
    variants.append(row)
    if papers & (proof_papers|set(paper_actions)):relevant.append(row)
save('complete-nonidentical-mechanism-variant-index-v1.json.gz',{
     'schema':'Theory372IntegralSkepticCompleteMechanismVariantIndex-v1','snapshot':pin(LANE/'source-mechanism-snapshot-v1.json.gz'),
     'physical_rows':physical,'distinct_ids':len(groups),'variant_ids':len(variants),
     'nonidentical_duplicate_rows':sum(len(r['all_nonidentical_later_occurrences'])for r in variants),
     'authority':'All occurrence guards/corrections/provenance retained. First occurrence is a ranking view, not automatic current authority.',
     'automatic_promotions':0,'rows':variants})
save('relevant-mechanism-variant-inspection-input-v1.json.gz',{
     'schema':'Theory372IntegralSkepticRelevantVariantInspectionInput-v1','selected_exact_source_papers':sorted(proof_papers),
     'named_literal_source_action_papers':dict(paper_actions),'relevant_variant_ids':len(relevant),'rows':relevant,'automatic_promotions':0})
print(json.dumps({'source_action_corrected_bindings':len(correct),'physical_rows':physical,'distinct_ids':len(groups),
      'nonidentical_variant_ids':len(variants),'relevant_variant_ids':len(relevant),
      'relevant_ids':[r['mechanism_id'] for r in relevant]}))
