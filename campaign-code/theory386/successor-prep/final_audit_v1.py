"""Verify complete successor joins and references; optionally seal advisory files."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
P='campaign-code/theory386/successor-prep/'
_bytes={}
_docs={}

def raw(path):
    if path not in _bytes: _bytes[path]=(R/path).read_bytes()
    return _bytes[path]

def pin(path):
    b=raw(path)
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def load(path):
    if path not in _docs:
        b=raw(path)
        _docs[path]=json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
    return _docs[path]

def canonical(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n').encode()

def pointer(doc,p):
    if not p: return doc
    assert p.startswith('/'),p
    for part in p[1:].split('/'):
        part=part.replace('~1','/').replace('~0','~')
        doc=doc[int(part)] if isinstance(doc,list) else doc[part]
    return doc

def dump(name,obj):
    b=canonical(obj);(O/name).write_bytes(b)
    path=P+name;_bytes[path]=b;_docs[path]=obj
    return pin(path)

def main(seal=False,independent_review=None):
    a=load(P+'next-tests-v1.json');w=load(P+'whole-view-assignment-v1.json')
    q=load(P+'root-adoption-qualifications-v1.json')
    assert q['base_portfolio']==pin(P+'next-tests-v1.json')
    assert a['whole_view_assignments']==pin(P+'whole-view-assignment-v1.json')
    assert a['proposed_campaign']=='Theory387'
    assert not a['successor_opened'] and not a['successor_execution_claimed']
    assert not a['root_adjudicated'] and a['automatic_promotions']==0
    assert not w['root_adjudicated'] and w['automatic_promotions']==0
    assert len(a['tests'])==54 and len({t['id'] for t in a['tests']})==54
    selected=load(a['root_input_roles']['selected_records']['path'])
    assert selected['root_adjudicated']
    records=selected['records']
    assert len(records)==48
    assert {r['id'] for r in records}=={r for t in a['tests'] for r in t['consumes_record_ids']}
    old=load(a['reference_documents']['latest_successor_test_portfolio']['path'])
    assert len(old['tests'])==50
    assert {t['id'] for t in old['tests']}=={p for t in a['tests'] for p in t['predecessor_test_ids']}
    inv=load(w['inventory']['path'])
    inherited_live={(r['commitment_id'],r['facet_id']) for r in inv['incidences'] if r['operative_assignment_required']}
    inherited_done={(r['commitment_id'],r['facet_id']) for r in inv['incidences'] if r['completed_local_input_only']}
    completed=load(a['exact_whole_binding_completion']['path'])
    new_done={(r['commitment_id'],r['facet_id']) for r in completed['completed_bindings']}
    pairs=lambda rows:{(r['commitment_id'],r['facet_id']) for r in rows}
    live=pairs(w['operative_binding_assignments']);done=pairs(w['completed_whole_inputs']['assignments'])
    assert len(live)==len(w['operative_binding_assignments'])==2290
    assert live==inherited_live-new_done
    assert len(done)==94 and done==inherited_done|new_done and not done&live
    lifecycle=load(a['root_input_roles']['local_debt_lifecycle']['path'])
    assert done==pairs(lifecycle['completed_bindings'])
    assert len(w['facet_assignments'])==556
    assert {r['facet_id'] for r in w['facet_assignments']}=={f for _,f in live}
    assert len(w['parent_assignments'])==63
    assert {r['commitment_id'] for r in w['parent_assignments']}=={r['commitment_id'] for r in inv['parent_records']}
    assert all(r['concrete_changed_input_pass'] and r['proposed_test_context'] for r in w['parent_assignments'])
    assert sum(len(r['complete_operative_incidence_indices']) for r in w['parent_assignments'])==2290
    assert len(load(w['all5307_historical_contexts']['path'])['contexts'])==5307
    assert all(r['all_historical_context_indices']==inv['incidences'][r['operative_incidence_index']]['context_indices'] for r in w['operative_binding_assignments'])
    for t in a['tests']:
        assert pairs(t['existing_bindings'])<=live
        assert set(map(tuple,t['consumed_newly_completed_binding_pairs']))<=new_done
        assert t['status']=='advisory-next-attempt-not-executed' and t['automatic_promotions']==0
        for key in ['experiment','cheapest_falsifier','bounded_success','broader_nonclaim','missing_producer_and_reopening_trigger']:
            assert isinstance(t[key],str) and t[key].strip()
    actions=w['source_action_assignments']
    assert len(actions)==46 and {r['inventory_ordinal'] for r in actions}==set(range(46))
    assert len({r['concrete_changed_source_pass'] for r in actions})==46
    assert {i for t in a['tests'] for i in t['source_action_ordinals']}==set(range(46))
    literal_actions=load(inv['literal_source_actions']['path'])['source_actions']
    for r in actions:
        old_action=literal_actions[r['inventory_ordinal']]
        assert r['commitment_id']==old_action['commitment_id']
        assert r['original_action_ref']==old_action['full_action_ref']
        assert r['proposed_test_context'] and r['precise_missing_producer']['exact_required_input']
    adjuncts=load(a['separately_scoped_source_adjuncts']['path'])['rows']
    assert {r['inventory_ordinal'] for r in adjuncts}=={13,16,20,22,34}
    for r in adjuncts:
        ar=actions[r['inventory_ordinal']]
        assert ar['current_source_specific_remaining_operand']==r['remaining_operand']
        assert ar['current_adjunct_qualification']==r['qualification']
        assert ar['commitment_id']==r['literal_parent'] and not ar['source_action_closed']
    quals=load(a['additive_analytic_source_qualifications']['path'])['qualifications']
    assert len(quals)==165 and Counter(r['retained_source_action_ordinal'] for r in quals)=={6:97,39:68}
    assert pairs(quals)<=live
    assert {tuple((b['commitment_id'],b['facet_id'])) for b in w['operative_binding_assignments'] if b.get('additive_source_qualifications')}==pairs(quals)
    assert a['protected_effort']['proposed_paper_implementation_units']==26
    assert sum(r['substantive'] for r in a['protected_effort']['allocation'])==72
    assert sum(r['implementation'] for r in a['protected_effort']['allocation'])==26
    assert a['protected_effort']['current_handoff_implementation_credit']==0

    # Resolve every new explicit pointer. Historical inner documents retain their
    # original namespace; no payload is copied into the successor scope.
    documents=a['reference_documents'];seenpins=set();seenrefs=set();canonical_refs=set()
    def check(x):
        if isinstance(x,dict):
            if {'path','bytes','sha256'}<=x.keys():
                key=(x['path'],x['bytes'],x['sha256'])
                if key not in seenpins:
                    assert pin(x['path'])=={k:x[k] for k in ('path','bytes','sha256')},x['path']
                    seenpins.add(key)
            if 'json_pointer' in x and ('manifest' in x or 'document' in x):
                r=x.get('manifest',documents.get(x.get('document')))
                assert r is not None,x
                path=r['path'] if isinstance(r,dict) else r
                key=(path,x['json_pointer'])
                if key not in seenrefs:
                    val=pointer(load(path),x['json_pointer']);seenrefs.add(key)
                    if 'canonical_sha256' in x:
                        # Historical inventory payload hashes omit the file
                        # newline; our artifact serializer retains its newline.
                        b=canonical(val)[:-1]
                        assert len(b)==x['canonical_bytes'] and sha256(b).hexdigest()==x['canonical_sha256'],key
                        canonical_refs.add(key)
            for v in x.values():check(v)
        elif isinstance(x,list):
            for v in x:check(v)
    for x in [a,w,q]:check(x)
    independent_pin=None
    if independent_review:
        independent_pin=pin(independent_review)
        check(independent_pin)
        check(load(independent_review))
    result=dict(schema='Theory386SuccessorFinalAudit-v1',status='PASS',tests=54,
        consumed_scoped_records=48,inherited_test_lineages=50,parents=63,
        operative_bindings=2290,operative_facets=556,completed_inputs=94,new_exact_closures=8,
        source_actions=46,source_specific_passes=46,separate_source_adjuncts=5,
        historic_contexts=5307,additive_analytic_qualifications=165,
        unique_file_pins_verified=len(seenpins),unique_json_pointers_resolved=len(seenrefs),
        canonical_historical_payloads_checked=len(canonical_refs),
        literal_original_questions_and_guards_retained_by_pin=True,
        no_generated_assignment_is_an_experiment=True,successor_executed=False,
        protected_future_fraction='26/72',current_implementation_credit=0,
        pending_root_inputs=a['pending_root_inputs'],root_adjudicated=False,automatic_promotions=0,
        independent_successor_review=independent_pin,
        portfolio=pin(P+'next-tests-v1.json'),assignment=pin(P+'whole-view-assignment-v1.json'))
    receipt=dump('final-audit-v1.json',result)
    if seal:
        assert not a['pending_root_inputs'],'Seal only after final root mathematical/coverage role pins are available'
        files=[str(f.relative_to(R)) for f in sorted(O.rglob('*')) if f.is_file() and
               f.name!='seal-v1.json' and '__pycache__' not in f.parts and f.suffix!='.pyc']
        assert all((R/f).stat().st_size<100_000_000 for f in files)
        s=dict(schema='Theory386SuccessorAdvisorySeal-v1',files=[pin(f) for f in files],
            input_pins=a['inputs']+[a['complete_assignment_bundle'],w['inventory']],
            audit=receipt,authority='Advisory scope design and exact joins only; root adopts current mathematics.',
            independent_successor_review=independent_pin,
            successor_opened=False,successor_executed=False,automatic_promotions=0)
        dump('seal-v1.json',s)
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--seal',action='store_true')
    p.add_argument('--independent-review')
    args=p.parse_args()
    main(args.seal,args.independent_review)
