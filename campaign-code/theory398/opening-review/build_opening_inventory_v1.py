#!/usr/bin/env python3
"""Advisory structural routing only; read pinned repository metadata, no corpus bodies."""
from pathlib import Path
from copy import deepcopy
from collections import Counter
import hashlib, importlib.util, json, sys
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
CACHE={}; PINS={}; CHECKS=[]
def need(ok,label):
    if not ok: raise AssertionError(label)
    CHECKS.append(label)
def load(path):
    if path not in CACHE: CACHE[path]=json.loads((ROOT/path).read_bytes())
    return CACHE[path]
def pin(path):
    path=str(path)
    if path not in PINS:
        b=(ROOT/path).read_bytes(); PINS[path]=dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return PINS[path]
def read(ref):
    need(pin(ref['path'])==ref,'exact pin: '+ref['path']);return load(ref['path'])
def ref(p,pointer):return dict(manifest=pin(p),json_pointer=pointer,full_record_preserved=True)
def local(n):return str((OUT/n).relative_to(ROOT))
def write(n,x):(OUT/n).write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
def spans(xs):
    out=[]
    for x in sorted(set(xs)):
        if out and out[-1][1]+1==x:out[-1][1]=x
        else:out.append([x,x])
    return out
COMMON=dict(root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,authority='Advisory structural inventory; no mathematical or source execution credit.')
mp='campaign-code/theory395-398/engineering/captures-v1/theory398/capture-manifest-v1.json'
M=load(mp); need(M['campaign']==398 and len(M['outputs'])==15,'actual fifteen-file Theory398 capture')
capref=M['outputs']['campaign-code/theory398/prep/predecessor-capture-v1.json']['preview']
C=read(capref); I=C['inputs']; need(C['repository_commit']==M['repository_commit'],'actual captured clean397 baseline')
D={k:read(I[k]) for k in ['portfolio','literal_and_supplemental_sources','current_coverage','current_root_roles','full_scope','operative_binding_view','local_debt_lifecycle','historical_contexts']}
P,F,V,H,Q,O,L,CTX=[D[k] for k in ['portfolio','literal_and_supplemental_sources','current_coverage','current_root_roles','full_scope','operative_binding_view','local_debt_lifecycle','historical_contexts']]
rp='campaign-code/theory397/root/reviewed-routing-input-v1.json'; OLD=load(rp)
selref=C['predecessor_root_inputs']['selected_records']; SELECTED=read(selref)
cref='campaign-code/theory397/continuity-review/advisory-packet-v3.json'; CONT=load(cref)
N=read(P['new_discovery_handoff']); INH=read(P['inherited_discovery_complete_consumers'])
source_addenda=CONT['source_action_addenda']; read(source_addenda)
need(P['current_root_qualified_records']==selref,'current selected v2 root qualifications')
need(P['source_followups']==I['literal_and_supplemental_sources'],'current literal source portfolio')
need(len(P['tests'])==len(SELECTED['records'])==74,'all74 current tests and source clauses')
pairs=[(r['commitment_id'],r['facet_id'])for r in V['rows']]; active=set(pairs)
completed=set(map(tuple,O['completed_local_pairs']))
need(len(pairs)==len(active)==2288 and active==set(map(tuple,O['operative_pairs'])),'2288 exact pending pair partition')
need(len(completed)==96 and completed.isdisjoint(active),'96 completed inputs disjoint from pending')
need(len({r['facet_id']for r in V['rows']})==555,'555 pending facets')
need(len(Q['questions'])==63 and len(CTX['contexts'])==5307,'63 parents and5307 preserved historical contexts')
activecontexts={i for r in V['rows']for i in r['all_context_indices']}
need(len(activecontexts)==5211,'5211 pending context occurrences')
need(all(not r['facet_closed'] and not r['broader_parent_closed']for r in V['rows']),'all projected rows pending without broad closure')
lanes=deepcopy(OLD['lanes']); oldpairset=set()
for lane,row in lanes.items():
    oldpairset.update(map(tuple,row['binding_pairs']))
    row['binding_pairs']=[p for p in row['binding_pairs']if tuple(p)in active]
    ix=[i for i,p in enumerate(pairs)if p in set(map(tuple,row['binding_pairs']))]
    row['binding_count']=len(ix);row['binding_row_intervals_inclusive']=spans(ix)
    row['historical_ownership_ref']=ref(rp,'/lanes/'+lane)
    row['binding_index_semantics']='Intervals use current projected array positions; historical binding_index retained within each pinned coverage row.'
removed=oldpairset-active
need(len(removed)==2 and removed<=completed,'only two root-completed bindings omitted from old routing')
need({p[1]for p in removed}=={'369-frontier-CM11-good-prime-saturated-stabilizer'},'omitted exact CM11 predicate only')
new_sources={'kerz-saito-2015-finitefield-chow-modulus':'geometry','gardella-tracial-amenability-2024':'root-cantor'}
for sid,lane in new_sources.items():lanes[lane]['supplemental_source_ids'].append(sid)
owners={}
for field,universe in [('test_ordinals',set(range(1,75))),('literal_source_action_ordinals',set(range(46))),('supplemental_source_ids',{s['id']for s in F['additional_source_followups']}),('binding_pairs',active)]:
    items=[(tuple(v)if isinstance(v,list)else v,lane)for lane,row in lanes.items()for v in row[field]]
    owners[field]=dict(items);need(len(items)==len(owners[field]) and set(owners[field])==universe,'complete disjoint ownership: '+field)
    for lane,row in OLD['lanes'].items():
        need(all(owners[field].get(tuple(v)if isinstance(v,list)else v)==lane for v in row[field]if field!='binding_pairs' or tuple(v)in active),'retained ownership: '+lane+':'+field)
need(len(F['source_actions'])==46 and len(F['additional_source_followups'])==25,'71 source obligations')
OLD_F=read(OLD['literal_and_supplemental_sources'])
need(F['source_actions']==OLD_F['source_actions'],'46 literal source array unchanged')
need(F['additional_source_followups'][:23]==OLD_F['additional_source_followups'],'23 supplement prefix unchanged')
testowner=owners['test_ordinals']; testrows=[]
for i,(t,r)in enumerate(zip(P['tests'],SELECTED['records'])):
    n=i+1;need(t['ordinal']==r['ordinal']==n and r['id']in t['consumes_record_ids'],'test identity '+str(n))
    need(t['actual_receiver']==r['actual_receiver'],'current receiver '+str(n))
    testrows.append(dict(ordinal=n,id=t['id'],primary_owner=testowner[n],actual_receiver=t['actual_receiver'],next_exact_test=t['next_exact_test'],current_guards=t['current_qualified_guards'],current_exact_residuals=t['current_exact_residuals'],source_action_ordinals=t['source_action_ordinals'],supplemental_source_ids=t.get('new_source_co_consumers',[]),full_test_ref=ref(I['portfolio']['path'],'/tests/'+str(i)),current_selected_record=ref(selref['path'],'/records/'+str(i)),current_qualification_refs=t['required_current_qualification_refs'],original_clause_ref=t['full_inherited_question_and_guards_ref'],status='pending-not-executed-by-inventory'))
source_rows=[]
for kind,items,field in [('literal',F['source_actions'],'literal_source_action_ordinals'),('supplemental',F['additional_source_followups'],'supplemental_source_ids')]:
    for i,s in enumerate(items):
        ident=s['source_action_ordinal']if kind=='literal' else s['id']; owner=owners[field][ident]
        consumers=set(s['candidate_successor_test_ordinals'])|{t['ordinal']for t in P['tests']if ident in t['source_action_ordinals'if kind=='literal' else 'new_source_co_consumers']}
        consumerlanes=sorted({testowner[n]for n in consumers})
        row=dict(kind=kind,id=ident,primary_owner=owner,current_test_ordinals=sorted(consumers),consumer_lanes=consumerlanes,co_consumer_lanes=sorted(set(consumerlanes)-{owner}),full_source_obligation_ref=ref(I['literal_and_supplemental_sources']['path'],('/source_actions/'if kind=='literal'else'/additional_source_followups/')+str(i)),current_qualified_consumer_refs=[dict(test_ordinal=n,owner=testowner[n],current_test=ref(I['portfolio']['path'],'/tests/'+str(n-1)),current_guards=ref(selref['path'],'/records/'+str(n-1)+'/guards'))for n in sorted(consumers)],status='pending-not-executed-by-inventory')
        if kind=='literal':row['current_source_addendum_ref']=ref(source_addenda['path'],'/rows/'+str(i))
        if ident=='insertion-tower-2609.36089v1':row['additional_guard_consumer_lanes']=['integral-history']
        source_rows.append(row)
write('source-obligations-v1.json',dict(COMMON,schema='Theory398SourceRoutingInventory-v1',literal_source_actions=source_rows[:46],additional_sources=source_rows[46:],counts=dict(literal=46,supplemental=25,total=71),source_bodies_read=0,source_reading_or_implementation_credit=0))
discrows=[];pairrows=[];pairset=set();inherited={(r['discovery_id'],r['consumer_test_ordinal'])for r in INH['rows']}
for qi,q in enumerate(N['questions']):
    consumers={o['ordinal']for o in q['current_qualified_consumer_operands']}
    need(consumers==set(q['tests']) and q['mandatory_successor_consumers'] is True,'discovery exact consumers '+q['id'])
    need(consumers=={t['ordinal']for t in P['tests']if any(a['id']==q['id']for a in t['additional_discovery_questions'])},'portfolio discovery consumers '+q['id'])
    lanevals=sorted({testowner[n]for n in consumers})
    discrows.append(dict(id=q['id'],consumer_test_ordinals=sorted(consumers),consumer_lanes=lanevals,full_current_question_ref=ref(P['new_discovery_handoff']['path'],'/questions/'+str(qi)),full_current_qualification_refs=[ref(P['new_discovery_handoff']['path'],'/questions/'+str(qi)+'/current_qualified_consumer_operands/'+str(j))for j in range(len(consumers))],status='pending-not-executed-by-inventory'))
    for j,o in enumerate(q['current_qualified_consumer_operands']):
        key=(q['id'],o['ordinal']);need(key not in pairset,'unique discovery consumer '+str(key));pairset.add(key)
        need(o['current_selected_record']['manifest']==selref and o['record_id']==SELECTED['records'][o['ordinal']-1]['id'],'current qualified discovery operand '+str(key))
        pairrows.append(dict(discovery_id=q['id'],consumer_test_ordinal=o['ordinal'],primary_owner=testowner[o['ordinal']],inherited_pair=key in inherited,current_qualified_operand_ref=ref(P['new_discovery_handoff']['path'],'/questions/'+str(qi)+'/current_qualified_consumer_operands/'+str(j)),current_guard_ref=o['current_guard_ref'],status='pending-not-executed-by-inventory'))
need(len(discrows)==51 and len(pairset)==287,'51 discovery groups and287 unique consumers')
need(len(inherited)==189 and inherited<=pairset,'189 inherited pairs are subset, not an additional universe')
need(inherited=={(q['discovery_id'],t['ordinal'])for t in P['tests']for q in t['inherited_discovery_consumer_followups']},'all189 inherited portfolio consumers preserved')
write('discovery-consumers-v1.json',dict(COMMON,schema='Theory398DiscoveryConsumerOwnership-v1',discoveries=discrows,consumer_pairs=pairrows,inherited_consumer_pairs_are_subset=True,inherited_pair_count=189,union_pair_count=287,association_is_not_execution=True,inputs=dict(full_handoff=P['new_discovery_handoff'],inherited_subset=P['inherited_discovery_complete_consumers'])))
registered={cid for t in P['tests']for cid in t['missing_registered_producer']['registered_commitment_ids']}
parentrows=[]
for i,q in enumerate(Q['questions']):
    indices=[j for j,r in enumerate(V['rows'])if r['commitment_id']==q['commitment_id']]
    primary={owners['binding_pairs'][pairs[j]]for j in indices};need(len(primary)==1,'one parent binding owner '+q['commitment_id'])
    parentrows.append(dict(commitment_id=q['commitment_id'],primary_owner=next(iter(primary)),pending_binding_count=len(indices),binding_row_intervals_inclusive=spans(indices),full_original_question_ref=q['full_question_ref'],original_completion_test=q['completion_test'],current_parent_ref=ref(I['full_scope']['path'],'/questions/'+str(i)),directly_registered_by_tests=q['commitment_id']in registered,status='pending',current_substantive_pass_required=True,inventory_is_substantive_attempt=False))
counts=dict(parents=63,facets=555,active_bindings=2288,completed_inputs=96,historical_contexts=5307,active_contexts=5211,tests=74,current_clauses=74,literal_sources=46,supplemental_sources=25,discovery_groups=51,discovery_consumer_pairs=287,inherited_discovery_consumer_pairs_subset=189,parents_without_direct_tests=sum(not x['directly_registered_by_tests']for x in parentrows))
write('routing-inventory-v1.json',dict(COMMON,schema='Theory398CompleteOpeningInventory-v1',current_counts=counts,tests=testrows,parents=parentrows,parents_not_directly_registered_by_tests=[x for x in parentrows if not x['directly_registered_by_tests']],complete74_clause_consumption=I['full_clause_consumption'],historical_contexts=I['historical_contexts'],current_coverage=I['current_coverage'],full_predecessor_investigation_coverage=C['opening_investigation_coverage'],completed_inputs=I['local_debt_lifecycle'],all71_source_obligations=pin(local('source-obligations-v1.json')),all287_discovery_consumers=pin(local('discovery-consumers-v1.json')),mirror_content_read=False,mathematical_or_source_execution_credit=0))
for lane,row in lanes.items():row['additional_accepted_scope']=dict(complete_inventory=pin(local('routing-inventory-v1.json')),discovery_consumer_ownership=pin(local('discovery-consumers-v1.json')),source_co_consumers=pin(local('source-obligations-v1.json')),mandatory_current_discovery_pairs=[dict(discovery_id=r['discovery_id'],consumer_test_ordinal=r['consumer_test_ordinal'])for r in pairrows if r['primary_owner']==lane],no_completion_or_execution_inferred=True)
routing=dict(COMMON,schema='Theory398CompleteOpeningRoutingCandidate-v1',campaign=398,baseline_commit=C['repository_commit'],reason='Preserve exact Theory397 ownership on the2288 pending pairs; consume96 completed inputs, all74 qualified tests, all71 sources, and all287 distinct current discovery-consumer pairs. The189 inherited pairs are a subset, never added again. Current receiver qualifications control; retained historical predicates remain literal.',lanes=lanes,expected_counts=dict(tests=74,literal_sources=46,supplemental_sources=25,bindings=2288),complete_counts=counts,complete_inventory=pin(local('routing-inventory-v1.json')),discovery_consumers=pin(local('discovery-consumers-v1.json')),source_obligations=pin(local('source-obligations-v1.json')),historical_ownership=pin(rp),complete_scope=I['full_scope'],portfolio=I['portfolio'],literal_and_supplemental_sources=I['literal_and_supplemental_sources'],current_coverage=I['current_coverage'],current_root_roles=I['current_root_roles'],selected_records=selref,local_debt_lifecycle=I['local_debt_lifecycle'],continuity_authority=P['root_continuity_decision'],current_guard_authority=pin('campaign-code/theory397/root/mathematical-adjudication-v2.md'),newly_assigned_supplements=[dict(id=s,primary_owner=o)for s,o in new_sources.items()],ownership_reassignments=[],completed_pairs_omitted=sorted(map(list,removed)),inventory_is_substantive_research=False)
write('routing-candidate-v1.json',routing)
# Exercise the actual opening renderer purely in memory, with advisory authority.
spec=importlib.util.spec_from_file_location('t398_opening_renderer',ROOT/'campaign-code/theory395-398/engineering/prepare_opening_v1.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
rendered,rendercounts=module.renderer.assignments(C,routing,P,F,V)
need(rendercounts==routing['expected_counts'],'actual renderer accepts complete advisory candidate')
need(Counter(t['ordinal']for a in rendered.values()for t in a['tests'])==Counter(range(1,75)),'actual renderer retains each74 full test once')
need(all(len(json.dumps(a,ensure_ascii=False,sort_keys=True,indent=2).encode())<1000000 for a in rendered.values()),'all rendered lane assignments below compact cap')
for lane,a in rendered.items():
    need(a['tests']==[t for t in P['tests']if testowner[t['ordinal']]==lane],'renderer full test dictionaries unchanged '+lane)
    need(a['binding_pairs']==[list(p)for p in pairs if owners['binding_pairs'][p]==lane],'renderer pair projection '+lane)
write('validation-v1.json',dict(COMMON,schema='Theory398OpeningInventoryValidation-v1',status='PASS-ADVISORY',checks=CHECKS,counts=counts,renderer=pin('campaign-code/theory395-398/engineering/prepare_opening_v1.py'),rendered_lane_counts={k:dict(tests=len(v['tests']),bindings=len(v['binding_pairs']),literal_sources=len(v['literal_source_action_ordinals']),supplemental_sources=len(v['supplemental_source_ids']))for k,v in rendered.items()},captured_manifest=pin(mp),captured_predecessor=capref,no_source_bodies_read=True,only_owned_directory_written=True))
files=['build_opening_inventory_v1.py','source-obligations-v1.json','discovery-consumers-v1.json','routing-inventory-v1.json','routing-candidate-v1.json','validation-v1.json']
write('advisory-packet-v1.json',dict(COMMON,schema='Theory398OpeningOwnershipAdvisory-v1',status='PASS-ADVISORY',candidate=pin(local('routing-candidate-v1.json')),counts=counts,findings=['Only exact root-completed CM11 bindings195 and1209 omitted; all remaining owners retained.','All51 discovery groups and287 distinct consumer pairs owned;189 inherited pairs are a subset.','Kerz-Saito assigned to geometry; Gardella assigned to root-cantor; all23 old supplement owners retained.','Historical binding_index gaps do not affect current renderer positions or exact pair identities.','All current receiver/guard qualifications preserved; no source body read and no research execution claimed.'],artifacts=[pin(local(f))for f in files],ownership_reassignments=0,source_execution_credit=0,mathematical_execution_credit=0))
write('seal-v1.json',dict(COMMON,schema='Theory398OpeningOwnershipSeal-v1',files=[pin(local(f))for f in files+['advisory-packet-v1.json']],only_owned_directory_written=True,git_operations=False))
print(json.dumps(dict(status='PASS-ADVISORY-SEALED',counts=counts,lanes={k:dict(tests=len(v['test_ordinals']),bindings=len(v['binding_pairs']),literal_sources=len(v['literal_source_action_ordinals']),supplements=len(v['supplemental_source_ids']))for k,v in lanes.items()},checks=len(CHECKS))))
