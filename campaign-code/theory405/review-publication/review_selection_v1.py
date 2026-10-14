"""Review explicit root-selected revision and preserve original candidate history."""
from pathlib import Path
from hashlib import sha256
import argparse,json

ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
def pin(p):
    f=ROOT/p;b=f.read_bytes();return dict(path=str(f.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
def check(ref):
    actual=pin(ref['path']);assert actual['bytes']==ref['bytes'] and actual['sha256']==ref['sha256'],ref
def refs(x):
    if isinstance(x,dict):
        if set(('path','bytes','sha256'))<=set(x):yield x
        for y in x.values():yield from refs(y)
    elif isinstance(x,list):
        for y in x:yield from refs(y)
def resolve(ref):
    check(ref['manifest']);x=read(ref['manifest']['path'])
    for k in ref['json_pointer'].strip('/').split('/'):
        x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
    return x
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--selection',required=True);ap.add_argument('--output',default=D+'review-publication/current-selection-review-v1.json');a=ap.parse_args()
    selected=read(a.selection);rows=selected['records'];assert len(rows)==89
    assert [r['ordinal']for r in rows]==list(range(1,90))
    old=read(D+'root/selected-records-input-v1.json')['records']
    changes={}
    pins_checked=set()
    for prior,r in zip(old,rows):
        n=r['ordinal'];assert r['root_adjudicated']is True and type(r['automatic_promotions'])is int and r['automatic_promotions']==0
        assert not r['full_parent_closed'] and not r['native_composable'] and not r['semantic_executable'] and r['native_ports']==0
        assert r['original_completion_tests_pending'] and r['original_candidate']==prior['original_candidate']
        assert r['inherited_receiver_description']==prior['inherited_receiver_description']
        assert resolve(r['original_candidate'])['ordinal']==n
        assert resolve(r['opening_test_ref'])['ordinal']==n
        for p in refs(r):
            key=(p['path'],p['sha256'])
            if key not in pins_checked:check(p);pins_checked.add(key)
        changed=[k for k in set(r)|set(prior)if r.get(k)!=prior.get(k)]
        if changed:changes[str(n)]=sorted(changed)
    by={r['ordinal']:r for r in rows}
    for n in [23,29,76,78,88]:
        text=json.dumps({k:by[n][k]for k in ['guards','actual_receiver','remaining_operand','next_exact_test']})
        for forbidden in ['candidate is pending fresh period-basis review','rational4x16 Betti matrix and algebraic kernel, original compact directions and integral gluing remain missing','Named geometric rational marking only; no original Betti adapter','The original Pham adapter and general inverse construction remain pending']:
            assert forbidden not in text,(n,forbidden)
    for n in [4,73]:
        assert 'UCT' in by[n]['statement'] and 'positive' in by[n]['statement']
    for n in [40,44,56,63,75]:
        assert 'host reporting' in by[n]['statement'] and 'negative cell blank' in by[n]['statement']
    assert 'Shi-Sui' in by[20]['statement'] or 'Shi--Sui' in by[20]['statement']
    assert any('64' in s and '134' in s for s in by[89]['guards'])
    assert any('columns' in s for s in by[89]['guards'])
    assert any('same-campaign' in s for s in by[87]['guards'])
    serviceids={s for r in rows for s in r['callable_services']}
    assert len(serviceids)==5
    out=dict(schema='Theory405IndependentCurrentSelectionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,
      selected_records=pin(a.selection),previous_selection=pin(D+'root/selected-records-input-v1.json'),records=len(rows),unique_pin_checks=len(pins_checked),
      amended_fields_by_ordinal=changes,original_candidate_and_receiver_history_preserved=True,
      independently_detected_issues=['Earlier root selection repeated completed C/kernel/pencil debt in current guards despite its corrected remaining_operand.', 'Earlier receiver48 retained length2 and unreviewed wording after reviewed length4 execution.', 'Earlier CM19 and Hermitian receivers repeated old tested fibres and pre-half-map state.', 'Historical unspecified anti-divisor orientation cannot be decided by nonzero transverse C because C annihilates anti8.'],
      reviewed_required_qualifications=['Original marked C and restricted64 ideal adapter are admitted with nameddivisor/fullcompact134 residuals.', 'Recursive84 cycle portfolio does not equal84 expanded saturated ideals or complete specialized marking.', 'Q8 homology/cohomology variance uses explicit positive-degree dual/UCT adapter.', 'Corrected FiniteMachine v2 performs initialization transitions and integer arithmetic; rational reporting stays host-side.', '2609.34751 is Plateau; Schur/Porteous source attribution rejected without rewriting old evidence.', 'Hermitian M/2 and two-saturation are established only in the named rational plane; fullHom remains.', 'All five associated services remain separately callable under actual contracts; no native composition inferred.', 'Runtime87 same-campaign public checks remain mandatory closure dependencies.'],
      checked_service_ids=sorted(serviceids),late_image_basis_review=pin(D+'review-publication/integral-images-review-v1.json'),
      limitation='Selection and authority review only. Actual public activation, complete successor conservation and final clean remote state need separate receipts. Root alone admits mathematics.')
    p=ROOT/a.output;b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
    print(json.dumps(dict(status=out['status'],selected=a.selection,records=len(rows),pins=len(pins_checked),amended=len(changes))))
if __name__=='__main__':main()
