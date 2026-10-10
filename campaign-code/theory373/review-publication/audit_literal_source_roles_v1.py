"""Independent seal, literal-action, actual corpus-line and primary-span checks."""
from pathlib import Path
import sys,json,collections
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT,OUT,read,pin,check_pin,digest,canonical
from audit_corrective_coverage_v1 import ref,walk
H='campaign-code/theory373/review-publication/source-role-helper/'

def main():
    seal=read(H+'seal-v1.json')
    for p in seal['files']+seal['immutable_review_integral_inputs']:check_pin(p)
    assert seal['automatic_promotions']==seal['native_ports']==seal['original_completions']==0
    actions=read(H+'all46-original-literal-action-role-crosswalk-v1.json')
    original=read('campaign-code/theory373/continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
    assert len(actions['rows'])==len(original)==46
    assert [r['global_original_action_ordinal'] for r in actions['rows']]==list(range(46))
    lanes=collections.Counter();primary=set();critical=set()
    for i,r in enumerate(actions['rows']):
        lanes[r['review_lane']]+=1
        assert ref(r['full_original_literal_action_ref'])==original[i]
        assert r['commitment_id']==original[i]['commitment_id']
        assert r['literal_record_canonical_equality'] is True
        assert r['actual_original_action_closed'] is r['native_producer_inferred'] is False
        assert r['automatic_promotions']==0
        s=ref(r['bounded_source_specific_test_ref']);test=r['bounded_source_specific_test']
        field={'geometry':'investigation','analytic':'new_review_probe','integral':'manual_receiver_local_mathematics'}[r['review_lane']]
        assert test['assessment']==s[field]
        for k,v in test.items():
            if k=='assessment':continue
            actual=s.get('exact_missing_actual_input') if k=='missing' and r['review_lane']=='analytic' else s[k]
            assert v==actual,(i,k)
        for kind in ['verified_literal_primary_pins','helper_independent_critical_primary_subspans']:
            for a in r[kind]:
                p=check_pin(a['physical_source']);text=(ROOT/p['path']).read_text().splitlines()
                lo,hi=a['start_line'],a['end_line'];assert 1<=lo<=hi<=len(text)
                assert digest('\n'.join(text[lo-1:hi]).encode())==a['span_sha256']
                assert a['status']=='actual_primary_bytes_digest_and_range_verified'
                (primary if kind=='verified_literal_primary_pins' else critical).add((p['path'],lo,hi))
    cards=read(H+'all24-later-selected-canonical-source-contracts-v2.json')
    pairs=read(H+'all2919-postfeedback-request-source-qualifications-v1.json.gz')['rows']
    assert len(cards['rows'])==24
    ordinals=set()
    for r in cards['rows']:
        source=ref(r['full_canonical_source_occurrence_ref'])
        assert r['full_literal_source_contract']==source['source']
        lp=r['actual_corpus_line_pin'];check_pin(lp['manifest'])
        line=(ROOT/lp['manifest']['path']).read_bytes().splitlines()[lp['one_based_line']-1]
        assert digest(line)==lp['line_sha256']==source['line_sha256']
        assert json.loads(line)==source['source']
        assert r['automatic_promotions']==0
        expected=[i for i,p in enumerate(pairs) if p['physical_ordinal']==source['physical_ordinal']]
        assert r['exact_request_source_pair_ordinals']==expected
        assert ordinals.isdisjoint(expected);ordinals.update(expected)
    assert ordinals==set(range(2919))
    walk(actions);walk(cards)
    result=dict(schema='Theory373IndependentLiteralSourceRoleAudit-v1',status='PASS',
        exact_original_literal_actions=46,lanes=dict(lanes),later_exact_physical_source_contracts=24,
        later_pairs_covered_by_actual_contracts=2919,unique_original_literal_primary_spans=len(primary),
        critical_primary_subspans=len(critical),helper_seal_files_verified=len(seal['files']),
        sealed_review_integral_inputs_unchanged=len(seal['immutable_review_integral_inputs']),
        original_action_record_equality=True,corpus_line_and_full_contract_equality=True,
        mathematical_source_scope='The 46 fresh source-specific tests retain their explicit bounded authority. Matching source bytes and corpus cards never promote applicability.',
        helper_seal=pin(H+'seal-v1.json'),action_crosswalk=pin(H+'all46-original-literal-action-role-crosswalk-v1.json'),
        full_later_contracts=pin(H+'all24-later-selected-canonical-source-contracts-v2.json'),automatic_promotions=0)
    (OUT/'literal-source-role-audit-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
