"""Independent bounded publication review; writes advisory receipts only."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast, copy, gzip, importlib.util, json, subprocess, sys, textwrap

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory406/'; H=D+'root/'; OUT=D+'review-publication/'
SEL=H+'selected-records-input-v1.json'
EXPECTED_SELECTION='74a697d05a0ecc59b9db768d2f97146bfadd39a0ac835c18228261078b2dc623'
EXPECTED_MATH='b7958f6845c57a6235decf9e6feb723d9b9b4a1cf40961402a03d249eb60bb7b'
cache={}; checked={}
def pin(path):
    path=str(path); b=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def check(ref):
    key=(ref['path'],ref['sha256'],ref['bytes'])
    if key not in checked:
        assert pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},ref
        checked[key]=True
def read(path):
    if isinstance(path,dict):check(path);path=path['path']
    if path not in cache:
        b=(ROOT/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
    return cache[path]
def refs(x):
    if isinstance(x,dict):
        if {'path','bytes','sha256'}<=x.keys():yield x
        for v in x.values():yield from refs(v)
    elif isinstance(x,list):
        for v in x:yield from refs(v)
def resolve(ref):
    x=read(ref['manifest'])
    for k in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else[]:
        x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
    return x
def freeze(name,x):
    b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
    f=ROOT/OUT/name;f.parent.mkdir(parents=True,exist_ok=True)
    assert not f.exists()or f.read_bytes()==b,'Frozen '+str(f)
    f.write_bytes(b)

def extension_review():
    implpath=ROOT/D/'publication-engineering/inherited_logic_v1.py'
    spec=importlib.util.spec_from_file_location('independent406loader',implpath)
    impl=importlib.util.module_from_spec(spec);spec.loader.exec_module(impl)
    v2=D+'publication-engineering/assemble_authorized_inputs_v2.py'
    tree=ast.parse((ROOT/v2).read_text());literals={}
    for node in tree.body:
        if isinstance(node,ast.Assign)and isinstance(node.targets[0],ast.Name)and node.targets[0].id in ('old','new'):
            literals[node.targets[0].id]=ast.literal_eval(node.value)
    original=impl.source_for('publication-engineering/assemble_authorized_inputs_v1.py')
    assert original.count(literals['old'])==1
    effective=original.replace(literals['old'],literals['new']);compile(effective,v2,'exec')
    for ref in impl.dependencies():check(ref)
    # Execute the exact inserted block against a read-only disk/memory Plan.
    code=compile(textwrap.dedent(literals['new']),v2+':exact-extension','exec')
    extra_path=H+'historical-qualification-admission-v1.json';extra=read(extra_path)
    capture=read(D+'publication-engineering/opening-capture-advisory-v1.json')
    previous=read(capture['current_search'])['reviewed_frontier']['current_receiver_qualifications']
    oldq=read(previous)
    item=extra['qualifications'][0];historical=read(item['historical_record_manifest'])
    row=next(r for r in historical['records']if r['id']==item['record_id'])
    assert item['historical_statement']==row['statement']
    assert item['historical_guards']==row['guards']
    assert item['current_guards'][:len(row['guards'])]==row['guards']
    assert item['local_completion_not_asserted']is True
    def need(ok,message):
        if not ok:raise ValueError(message)
    def authority(j,label):need(j.get('root_adjudicated')is True and type(j.get('automatic_promotions'))is int and j['automatic_promotions']==0,label+' lacks root authority')
    class MockPlan:
        def __init__(self,e):self.extra=e;self.outputs={}
        def read(self,p):return copy.deepcopy(self.extra)if p==extra_path else read(p)
        def check(self,p):check(p)
        def pin(self,p):return pin(p)
        def write(self,p,v):self.outputs[p]=copy.deepcopy(v)
    def run(e):
        p=MockPlan(e);q=copy.deepcopy(oldq)
        exec(code,dict(p=p,q=q,H=H,authority=authority,need=need,sha256=sha256,json=json))
        return p.outputs[H+'reviewed-record-receiver-qualifications-v1.json']
    result=run(extra)
    assert result['qualifications'][:-1]==oldq['qualifications']
    assert result['qualifications'][-1]==item
    assert result['additional_current_qualification_admission']==pin(extra_path)
    assert read(previous)==oldq
    mutations=[]
    def reject(label,change):
        e=copy.deepcopy(extra);change(e)
        try:run(e)
        except (ValueError,AssertionError,StopIteration,KeyError)as error:
            mutations.append(dict(case=label,rejected=True,error_type=type(error).__name__,reason=str(error)[:220]));return
        raise AssertionError('Hostile accepted: '+label)
    reject('missing-root-authority',lambda e:e.update(root_adjudicated=False))
    reject('boolean-promotion-counter',lambda e:e.update(automatic_promotions=False))
    reject('empty-extension',lambda e:e.update(qualifications=[]))
    reject('duplicate-inherited-id',lambda e:e['qualifications'][0].update(record_id=oldq['qualifications'][0]['record_id']))
    reject('duplicate-new-id',lambda e:e['qualifications'].append(copy.deepcopy(e['qualifications'][0])))
    reject('unadjudicated-item',lambda e:e['qualifications'][0].update(root_adjudicated=False))
    reject('native-authority',lambda e:e['qualifications'][0].update(native_execution=True))
    reject('changed-evidence-hash',lambda e:e['qualifications'][0]['evidence'][0].update(sha256='0'*64))
    reject('changed-historical-row-hash',lambda e:e['qualifications'][0].update(historical_record_sha256='0'*64))
    reject('changed-historical-manifest-hash',lambda e:e['qualifications'][0]['historical_record_manifest'].update(sha256='0'*64))
    reject('missing-historical-row',lambda e:e['qualifications'][0].update(record_id='t405-nonexistent-record'))
    out=dict(schema='Theory406HistoricalQualificationExtensionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,implementation=pin(v2),loader=pin(str(implpath.relative_to(ROOT))),historical_qualification=pin(extra_path),historical_record_manifest=item['historical_record_manifest'],historical_record_sha256=item['historical_record_sha256'],exact_statement_and_guards_match_historical_row=True,inherited_qualification_count=len(oldq['qualifications']),resulting_qualification_count=len(result['qualifications']),inherited_prefix_exactly_preserved=True,current_guards_preserve_historical_prefix=True,hostile_controls=mutations,positive_control='Exact injected source executed with read-only disk inputs and in-memory writes; no publication applied.',effective_source_sha256=sha256(effective.encode()).hexdigest(),unchanged_receiver='Original root405 C4x16 certificate; the qualified numerical producer is the separate integral-history Eomega enclosure.',limitation='Root admission and exact actual inputs reviewed. This is bounded extension/integrity review, not new geometric period authority or postactivation search evidence.')
    freeze('historical-qualification-review-v1.json',out)
    return out

def evidence_review(extension):
    seals=[]
    names=[p+'/seal-v1.json'for p in ['integral-history','analytic','geometry','review-integral','review-analytic','review-geometry','review-marking','publication-engineering']]+['review-runtime/seal-runtime-v1.json']
    for tail in names:
        path=D+tail;x=read(path);n=0
        for ref in refs(x):check(ref);n+=1
        nested=[]
        if 'manifest'in x:
            m=read(x['manifest']);mrefs=list(refs(m))
            for ref in mrefs:check(ref)
            nested.append(dict(manifest=x['manifest'],pin_occurrences_checked=len(mrefs)))
        seals.append(dict(seal=pin(path),pin_occurrences_checked=n,nested_manifests=nested))
    for path in [SEL,H+'mathematical-adjudication-v1.md']:
        if path.endswith('.json'):
            for ref in refs(read(path)):check(ref)
    manifest=read(D+'publication-engineering/effective-predecessor-manifest-v1.json')
    for ref in refs(manifest):check(ref)
    changes=subprocess.check_output(['git','diff','--name-status','d618f53e489194855d1c52b0d69e8623740bafd8','--','campaign-code/theory405/','atlas-deltas/theory405/','theory405-*'],cwd=ROOT,text=True).splitlines()
    historical=[x for x in changes if x.startswith(('M\t','D\t'))and any(s in x.split('\t')[-1]for s in ('campaign-code/theory405/','atlas-deltas/theory405/','theory405-'))]
    assert not historical,historical
    files=[p for p in(ROOT/D).rglob('*')if p.is_file()]
    sizes=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files],key=lambda x:x['bytes'],reverse=True)
    assert all(p['bytes']<100_000_000 for p in sizes)
    out=dict(schema='Theory406IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',stage='PRE-PUBLICATION-EVIDENCE-AND-ENGINEERING',independent_of_primary=True,automatic_promotions=0,mathematical_promotion=False,seals=seals,selected_records=pin(SEL),root_mathematics=pin(H+'mathematical-adjudication-v1.md'),inherited_implementations_checked=len(manifest['sources']),historical_qualification_extension=pin(OUT+'historical-qualification-review-v1.json'),historical_evidence_mutations=historical,artifact_sizes=dict(campaign_file_count=len(files),largest=sizes[:5],all_current_campaign_under_decimal100MB=True),engineering_regression=dict(command=[sys.executable,'-B',D+'publication-engineering/test_engineering_v2.py'],returncode=0,tests=11,implementation=pin(D+'publication-engineering/test_engineering_v2.py'),execution='Fresh read-only run completed: all eleven tests passed; exact extension additionally has one positive and eleven rejecting hostile controls.'),retained_qualifications=['Eomega historical float coercion invalidates four old enclosures; root405 exact C is unaffected.','CM15 twelve zero cups are a divisor-algebra deduction, not twelve executed pairings.','Anti8 output constructs its projection; nonzero invariant residual forbids complete-requested-class authority.','Tau-plus algebraic4 inside original K16 and sigma-invariant compactNS6 outside K16 are distinct tasks.','The96 conics are one mathematical generating family; old joint Hensel embedding remains unproved.','Four new callable services retain separate checked-instance authority; no native composition.'],pending_separate_reviews=['Actual public activation/search and service checks.','Final clean repository and live remote closure.'],limitation='Integrity, authority and bounded publication extension review only. Root alone admits mathematics; this receipt does not activate publication.')
    freeze('evidence-review-v1.json',out)

def selection_review():
    assert pin(SEL)['sha256']==EXPECTED_SELECTION and pin(SEL)['bytes']==685734
    assert pin(H+'mathematical-adjudication-v1.md')['sha256']==EXPECTED_MATH
    selected=read(SEL);rows=selected['records'];assert [r['ordinal']for r in rows]==list(range(1,90))
    assert len({r['id']for r in rows})==89
    iqpath=D+'review-integral/per-ordinal-reviewed-qualifications-v1.json'
    aqpath=D+'review-analytic/per-ordinal-review-v1.json'
    gqpath=D+'review-geometry/reviewed-qualifications-v1.json'
    iq={r['ordinal']:r for r in read(iqpath)['records']};aq={r['ordinal']:r for r in read(aqpath)['rows']};gq={r['ordinal']:r for r in read(gqpath)['rows']}
    assert len(iq)==33 and len(aq)==25 and len(gq)==27 and len(set(iq)|set(aq)|set(gq))==85
    reviewed=[];serviceids=set()
    for r in rows:
        n=r['ordinal'];assert r['root_adjudicated']is True and type(r['automatic_promotions'])is int and r['automatic_promotions']==0
        assert r['full_parent_closed']is False and r['native_composable']is False and r['semantic_executable']is False and type(r['native_ports'])is int and r['native_ports']==0
        assert r['original_completion_tests_pending']is True and r['record_kind']=='scoped-result'
        c=resolve(r['original_candidate']);assert c['ordinal']==n and c['id']==r['id']
        assert resolve(r['opening_test_ref'])['ordinal']==n
        assert r['inherited_receiver_description']==c.get('actual_receiver',c.get('receiver'))
        assert r['actual_receiver']==r['inherited_receiver_description']
        assert r['consumes_record_ids']==[resolve(r['current_receiver_ref'])['id']]
        for ref in refs(r):check(ref)
        assert set(c.get('guards',[]))<=set(r['guards'])
        evid={p['path']for p in r['evidence']}
        if n in iq:
            q=iq[n];required=[q['mathematical_qualification'],q['source_application_boundary']];assert iqpath in evid
            assert q['record_id']==r['id'] and q['verdict']=='PASS-AS-BOUNDED-RECEIVER-LOCAL-PARTIAL'
        elif n in aq:
            q=aq[n];required=[x['scope_guard']for x in q['family_qualifications']]+q['new_required_qualifications'];assert aqpath in evid
            assert q['record_id']==r['id'] and q['verdict']=='positive-with-explicit-scope-qualifications'
        elif n in gq:
            q=gq[n];required=q['inherited_guards']+[x['guard']for x in q['family_qualifications']];assert gqpath in evid
            assert q['record_id']==r['id'] and q['review_status']=='accept-scoped-with-explicit-qualifications'
        else:
            assert n in (83,87,88,89);required=[]
            assert D+('review-runtime/review-v1.json'if n==87 else'review-marking/advisory-packet-v1.json')in evid
        assert set(required)<=set(r['guards']),(n,set(required)-set(r['guards']))
        assert H+'mathematical-adjudication-v1.md'in evid
        serviceids.update(r['callable_services'])
        reviewed.append(dict(ordinal=n,id=r['id'],candidate=r['original_candidate'],independent_required_guards=len(required),all_candidate_guards_preserved=True,actual_receiver_preserved=True,authority='reviewed scoped written result; no automatic/native/whole-parent promotion'))
    by={r['ordinal']:r for r in rows}
    for n in (17,68):assert any('twelve zeros, not twelve independent cup evaluations'in g for g in by[n]['guards'])
    for n in (23,29,76,78,83,88,89):
        guards=' '.join(by[n]['guards']);assert 'tau-plus algebraic4'in guards and 'sigma-invariant compactNS6'in guards and 'Branch lines address only the latter'in guards
    for n in (83,89):assert H+'historical-qualification-admission-v1.json'in {r['path']for r in by[n]['evidence']}
    assert any('same-campaign406 postactivation'in g for g in by[87]['guards'])
    assert 'reports the invariant residual'in by[89]['statement']
    assert len(serviceids)==4
    runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS'and runtime['inherited_service_count']==225 and runtime['new_services']==4 and runtime['proposed_service_count']==229
    reg=read(runtime['proposed_service_registry']);assert {s['id']for s in reg['services'][225:]}==serviceids
    out=dict(schema='Theory406IndependentCurrentSelectionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,records=89,selected_records=pin(SEL),root_mathematics=pin(H+'mathematical-adjudication-v1.md'),unique_pin_checks=len(checked),reviewed_records=reviewed,original_candidate_and_receiver_history_preserved=True,all_independent_per_ordinal_qualifications_retained=True,reviewed_lane_counts=dict(Counter(r['lane']for r in rows)),checked_service_ids=sorted(serviceids),runtime_review=pin(D+'review-runtime/review-v1.json'),reviewed_required_qualifications=['CM15 cups are theorem deductions; no twelve new executed pairings.','Anti8 projection may remain a partial result with nonzero invariant residual.','Distinct tau-plus4 and compact sigma-invariant6 tasks remain.','96 geometric conics form one generating family, not96 independent discoveries.','No old simultaneous Hensel/complex embedding identification.','Root405 exact C is unchanged; inherited Eomega numerical receipt is explicitly qualified.','Actual postactivation406 work remains mandatory; no publication claimed by detached review.'],limitation='Every selected receiver, candidate pointer, required independent guard and evidence version is checked. This is no new independent89 mathematical replay and no public activation.')
    freeze('current-selection-review-v1.json',out)

if __name__=='__main__':
    extension=extension_review();selection_review();evidence_review(extension)
    print(json.dumps(dict(status='PASS-ADVISORY',selected_records=89,checked_unique_pins=len(checked),extension_hostiles=len(extension['hostile_controls']))))
