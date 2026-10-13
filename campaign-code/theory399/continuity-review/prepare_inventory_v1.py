"""Fresh inventory and semantic audit, restricted to continuity advisory outputs."""
from common_v1 import *
from semantic_probes_v1 import load_semantic_profiles, qualification
from collections import Counter
S=read('campaign-code/theory399/execution-scope-v1.json')
B=read(S['complete_inputs']['current_coverage'])['rows'];Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows']
ID=read('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json')
SO=read('campaign-code/theory399/continuity-opening/source-obligations-v1.json')
P=load_semantic_profiles()
owned={};current={};findings=[]
for lane,tail,key in [('analytic','binding-handoff-v1.json','rows'),('geometry','binding-followups-v1.json.gz','rows'),('integral-history','complete-binding-handoff-v1.json.gz','rows')]:
    path='campaign-code/theory399/'+lane+'/'+tail
    rows=read(path)[key]; a=read(S['assignments'][lane]); actual={(r['commitment_id'],r['facet_id'])for r in rows}
    assert actual=={tuple(v)for v in a['binding_pairs']}
    for j,r in enumerate(rows):
        k=r['commitment_id'],r['facet_id'];assert k not in owned
        owned[k]=dict(lane=lane,primary_pass=ptr(path,'/'+key+'/'+str(j)))
    path='campaign-code/theory399/'+lane+'/per-test-results-v1.json';d=read(path);key='tests'if lane=='integral-history'else'records'
    for j,r in enumerate(d[key]):assert r['ordinal']not in current;current[r['ordinal']]=dict(lane=lane,full_record=ptr(path,'/'+key+'/'+str(j)),record=r)
assert set(owned)=={(r['commitment_id'],r['facet_id'])for r in B}
assert {(q['commitment_id'],q['facet_id'])for q in Q}==set(owned)
for q,b in zip(Q,B):assert q['binding_index']==b['binding_index']and q['all_historical_context_indices']==b['all_context_indices']
rows=[]
for lane,tail,key in [('analytic','discovery-consumer-results-v1.json','rows'),('geometry','discovery-consumer-passes-v1.json','records'),('integral-history','discovery-consumer-results-v1.json','rows')]:
    path='campaign-code/theory399/'+lane+'/'+tail
    for j,r in enumerate(read(path)[key]): rows.append(dict(pair=[r['discovery_id'],r['consumer_test_ordinal']],lane=lane,primary_pass=ptr(path,'/'+key+'/'+str(j))))
expected={(r['discovery_id'],r['consumer_test_ordinal']):r for r in ID['consumer_pairs']}
actual={tuple(r['pair'])for r in rows};assert len(actual)==len(rows);assert actual<=set(expected)
missing=[dict(discovery_id=d,consumer_test_ordinal=n,primary_owner=expected[(d,n)]['primary_owner'])for d,n in sorted(set(expected)-actual)]
assert {r['primary_owner']for r in missing}=={'root-cantor'}
# Freeze only the actual assigned fields, with no independent execution credit.
save('preliminary-coverage-audit-v1.json',dict(schema='Theory399FreshContinuityPreliminaryAudit-v1',scope=pin('campaign-code/theory399/execution-scope-v1.json'),counts=dict(bindings=len(owned),facets=len({f for c,f in owned}),parents=len({c for c,f in owned}),primary_tests=len(current),inherited_discovery_groups=len(ID['discoveries']),inherited_discovery_pairs=len(expected),primary_consumer_pairs=len(actual),root_consumer_pairs_awaiting_current_root_packet=len(missing),literal_sources=len(SO['literal_source_actions']),supplemental_sources=len(SO['additional_sources'])),all_binding_pairs_exact=True,all_context_indices_exact=True,all_literal_guards_pinned=True,missing_current_root_consumer_packets=missing,substantive_caution='Primary associations are neither separate experiments nor automatic full-predicate completions. The final additive manual interface probes must be integrated under current root qualifications.',root_adoption_required=True,automatic_promotions=0))
save('manual-semantic-profiles-v1.json',dict(schema='Theory399ManualDiscoveryMechanismProfiles-v1',profiles={d:P[d]for d in sorted({d['id']for d in ID['discoveries']})},all_original_discoveries=pin('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json'),shared_mathematical_families=len({p['profile_id']for p in P.values()}),independent_association_experiments=0,automatic_promotions=0))
# Cross-consumer questions absent from the analytic owned next-test array are explicit.
cross={
'actual-shifted-frobenius-tail-and-V-boundary':{56:'Can the actual tail SDR/F map be placed on the integral itinerary chain module without discarding its lattice, grading or negative cohomology?',66:'Can a proposed marked coefficient/cup retraction commute with shifted F and the h=0 V defect before any completed tensor identification?',73:'Can the actual arithmetic coefficient complex carry the tail/F/V comparison with unaugmented variance and higher forms retained?'},
'neumann-smoothed-positive-returns':{61:'Can the actual Work2 cable/vertex state map intertwine the smoothed Neumann return on a common closed core while retaining85marks and its dynamic mass?',67:'Can the original geometric cover scalar observation intertwine the Neumann return and actual PF conditional expectation on one complete domain?',74:'Can the original AF/arithmetic action carry these positive returns while preserving the exact state, unitality, simplicity guard and maximal operator domain?'},
'modular-noise-operator-domain-filter':{60:'Can an actual integral chain/cup observation carry this offdiagonal noise without losing its modular state and operator domain?',67:'Does the proposed geometric-cover observation land in the exact offdiagonal operator domain, beyond form H1 membership?'},
'infinite-reducing-corners-no-entropy-atom':{60:'Does the actual chain/metric projection reduce the infinite generator, or what initialized memory and entropy defect survives its compression?',63:'Can a full retained-history Fold observer preserve the corner conditional entropy without filling initially zero support or erasing hidden initialization?'},
'fixed-real-phase-full-saddle':{45:'At the actual coupled NPT amplitude critical point, compute the spatially varying phase mixed jump Hessian using1/lambda and the uniform epsilon remainder.'},
'nine-coupled-improving-gradients':{9:'Can the nine coupled improving directions be realized in the actual angular/spatial phase family, with unchanged generator and the original amplitude criticality equations?'},
'native-integer-gamma-and-two-carry':{44:'Can the exact HSI operation DAG lower the separately callable log approximation with shared arguments and legal branch guards?',53:'Can an original recorder relation implement the certified carry/quantile step on retained whole history and the original physical event map?',69:'Can any proposed arithmetic observer use the actual native source law through a declared state map, while completed40numerical pairings remain inputs and integral cycle equations stay distinct?'},
'same-initial-force-shear-uniqueness':{36:'Construct an initialized higher-dimensional original-force observer satisfying its true boundary/event data, or delimit an obstruction without dropping the unchanged initialization.'},
'compact-PB-121-over100-norm-buffer':{67:'Use the pre-unitary variational estimate for the actual source-cover/PB state with arbitrary divergent endpoint buffers; separately test generator domains and the original force clock.'},
'noncompact-dirichlet-AF-heat-receiver':{71:'Can an actual shifted AF heat/pole receiver map to the killed infinite-length interval while preserving multiplicity, state and zero-mode trace, or must the trace be explicitly changed?'},
'closed-integral-K3-product-period':{20:'Can the closed K3 period enter the eligible coupled moment/Floer response through an actual marked map, rather than special-function agreement?',21:'Can the closed period be transported across the actual conductor/collision family with original branch and global normalization?',22:'Can the pure closed K3 cycle be compared with the original mixed84/95 localization receiver without replacing its nonzero integral extension?',24:'Compute the period/polarization normalization inside the full compatible K3 object, retaining all Mukai/Ext components and multiplier12.'},
'first-charged-rank-ten-crossing':{71:'Continue the actual spectral projection through the rank-ten charged crossing and recompute the AF/heat comparison with unchanged domain and multiplicities.'},
'atomic-speed-cable-trace-clock':{68:'Can the actual arithmetic cycle/state observer map to the atomic-speed cable trace while preserving original field/cup markings and the physical clock?',72:'Can a signed or changed-mark positive update intertwine the atomic-speed trace while retaining all85constraints and the complete dynamic mass?'},
'changed-block-positive-time-graph-core':{67:'Can the actual original source-cover observation intertwine the changed block positive-time graph core with the fine generator, full PF state and original physical time?'}
}
new=[]
for lane,tail,key in [('analytic','discovery-handoff-v1.json','discoveries'),('geometry','discovery-feedback-v1.json','new_relations'),('integral-history','new-discoveries-and-consumers-v1.json','rows')]:
    path='campaign-code/theory399/'+lane+'/'+tail
    for j,r in enumerate(read(path)[key]):
        questions={}
        if lane=='analytic':
            own=r['owned_consumers'];ns=list(dict.fromkeys(own+r['cross_lineage_consumers']));assert len(own)==len(r['next_consumers_tests'])
            questions={str(n):[v]for n,v in zip(own,r['next_consumers_tests'])}
            extra=cross.get(r['id'].removeprefix('t399-analytic-'),{})
            assert set(extra)==set(r['cross_lineage_consumers']),(r['id'],extra,r['cross_lineage_consumers'])
            questions.update({str(n):[v]for n,v in extra.items()})
            guard=r['remaining_guards'];statement=r['statement']
        elif lane=='geometry':
            ns=r['test_ordinals'];assert len(ns)==len(r['concrete_successor_consumers'])
            questions={str(n):[v]for n,v in zip(ns,r['concrete_successor_consumers'])};guard=r['guards'];statement=r['relation']
        else:
            ns=[v['test_ordinal']for v in r['next_consumers']];questions={str(v['test_ordinal']):[v['question']]for v in r['next_consumers']};guard=r['guards'];statement=r.get('statement',r.get('result',r.get('new_result')))
        assert len(set(ns))==len(ns)
        new.append(dict(id=r['id'],lane=lane,consumer_test_ordinals=ns,full_record=ptr(path,'/'+key+'/'+str(j)),declared_questions_by_consumer=questions,original_questions_preserved=True,current_guard=guard,statement=statement,review_qualification_by_consumer={str(n):qualification(n)for n in ns if qualification(n)},historical_completed_operands_are_not_current_blockers=True,independent_consumer_experiment_credit=0,automatic_promotions=0))
save('primary-discovery-inventory-v1.json',dict(schema='Theory399PrimaryDiscoveryInventory-v1',new_primary_discoveries=new,count=len(new),consumer_pairs=sum(len(r['consumer_test_ordinals'])for r in new),analytic_cross_consumer_questions_explicit=True,automatic_promotions=0))
print(json.dumps(dict(bindings=len(owned),primary_discovery_pairs=len(actual),root_pairs_missing=len(missing),new_groups=len(new),new_pairs=sum(len(r['consumer_test_ordinals'])for r in new))))
