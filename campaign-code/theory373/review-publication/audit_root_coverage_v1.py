"""Check root adopted all original-role corrective routes with exact bindings."""
from pathlib import Path
import sys,json,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT,OUT,read,pin,check_pin,digest,canonical
from audit_corrective_coverage_v1 import ref,walk

def main():
    c=read('campaign-code/theory373/root/complete-receiver-coverage-v1.json')
    inv=read('campaign-code/theory373/continuity-prep/generated/operative-inventory-v1.json')
    pairs={(r['commitment_id'],r['facet_id']) for r in inv['incidences'] if r['operative_assignment_required']}
    assert {(r['commitment_id'],r['facet_id']) for r in c['rows']}==pairs
    assert len(c['rows'])==len(pairs)==c['bindings']==1734
    assert c['root_adjudicated'] is c['scope_closure_authorized'] is c['all_original_contexts_preserved'] is True
    assert c['automatic_promotions']==0
    for p in [c['fresh_corrective_seal'],c['source_exposure_qualification']]:check_pin(p)
    lanes=collections.Counter();corrected=collections.Counter()
    for r in c['rows']:
        pair=(r['commitment_id'],r['facet_id']);lane=r['lane'];lanes[lane]+=1
        assert r['automatic_promotions']==0 and r['native_execution'] is r['full_parent_closed'] is False
        assert r['substantive_new_probe'] is True and r['root_verdict']
        for q in r.get('full_original_and_current_guard_refs',[]):ref(q)
        if lane=='geometry':
            p=ref(r['actual_prospective_and_feedback_pass'])
            assert (p['parent'],p['facet_id'])==pair
            assert p['native_receiver_map_fabricated'] is p['local_or_broad_parent_closed'] is False
            matches=[]
            for gr in r['root_literal_role_corrections']:
                g=ref(gr)
                matches.extend(b for b in g['bindings'] if (b['parent'],b['facet_id'])==pair)
                assert g['source_claims_promoted']==0 and g['all_native_producers_pending'] is True
            assert len(matches)==1
            b=matches[0]
            assert b['literal_original_guards']==p['literal_guards']
            assert b['current_context_hash']==p['current_context_hash']
            assert b['full_original_binding_hash']==p['full_original_binding_hash']
            corrected[lane]+=1
        elif lane=='analytic':
            p=ref(r['actual_prospective_and_feedback_pass'])
            assert p['binding']==list(pair) or p['binding']==dict(commitment_id=pair[0],facet_id=pair[1])
            assert p['broader_parent_closed'] is p['semantic_original_execution'] is False
            for q in r['root_literal_role_corrections']:
                ref(q);corrected[lane]+=1
        elif lane=='integral-history':
            x=ref(r['actual_corrective_pass'])
            assert (x['commitment_id'],x['facet_id'])==pair
            assessment=ref(r['receiver_assessment'])
            assert assessment==ref(x['substantive_assessment_ref'])
            assert assessment['binding_ordinal']==x['binding_ordinal']
        else:raise AssertionError(lane)
    assert dict(lanes)==dict(geometry=496,analytic=596,**{'integral-history':642})
    assert corrected['geometry']==496 and corrected['analytic']==19
    assert len(c['actions'])==c['source_actions']==46
    for a in c['actions']:
        assert a['automatic_promotions']==0 and a['original_action_closed'] is a['source_theorem_globally_verified'] is False
        ref(a['actual_literal_source_test'])
    # Source qualifications append to the immutable original source context.
    source=read('theory373-source-context-manifest-v2.json')
    assert source['parent']==pin('theory373-source-context-manifest-v1.json')
    assert source['actual_substantive_completion']==pin('campaign-code/theory373/root/complete-receiver-coverage-v1.json')
    assert source['mirrors_read_only'] is True and source['automatic_promotions']==0
    for k,v in source.items():
        if isinstance(v,dict) and {'path','bytes','sha256'}<=v.keys():check_pin(v)
        if isinstance(v,list):
            for q in v:check_pin(q)
    walk(c)
    result=dict(schema='Theory373IndependentRootCorrectiveIntegrationAudit-v1',status='PASS',
        operative_original_bindings=1734,lane_counts=dict(lanes),geometry_original_role_corrections=496,
        analytic_receiver_routing_corrections=19,integral_exact_corrective_assessments=642,literal_source_actions=46,
        all_adopted_routes_resolve=True,all_original_native_endpoints_pending=True,source_context_append_verified=True,
        root_scope_closure_authorized=True,automatic_promotions=0,
        coverage=pin('campaign-code/theory373/root/complete-receiver-coverage-v1.json'),
        source_context=pin('theory373-source-context-manifest-v2.json'),
        authority='Independent adopted-route/provenance audit; root mathematical adjudication is explicit and no candidate is automatically promoted')
    (OUT/'root-corrective-integration-audit-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
