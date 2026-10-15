"""Serialize root's explicit reviewed415 choices; never infer promotion from search.

Requires the three mathematical reviews, separately authored runtime review,
explicit root mathematics and current qualifications. Original candidates and
all their evidence pins remain immutable. No global atlas or ledger is written.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,re

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory415/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
    p=Path(p);p=p.relative_to(R) if p.is_absolute() else p
    b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(x):
    z=pin(x['path'])
    assert z['bytes']==x['bytes'] and z['sha256']==x['sha256'],'Changed original evidence '+x['path']
    return z
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def freeze(p,j):
    b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
    assert not f.exists() or f.read_bytes()==b,'Immutable root output differs; use a new revision'
    if not f.exists():f.write_bytes(b)

def build(math_path,precedence_path,revision,late_admission=None,extra_admissions=(),outline_path=H+'publication-outline-v1.json'):
    assert re.fullmatch(re.escape(H+'mathematical-adjudication-v')+r'[1-9][0-9]*\.md',math_path)
    assert re.fullmatch(re.escape(H+'current-producer-precedence-v')+r'[1-9][0-9]*\.json',precedence_path)
    math=pin(math_path);precedence=read(precedence_path)
    assert precedence['root_adjudicated'] is True and precedence['automatic_promotions']==0
    reviews={
        'integral-history':D+'review-integral/advisory-packet-v1.json',
        'analytic':D+'review-analytic/advisory-packet-v1.json',
        'geometry':D+'review-geometry-marking/advisory-packet-v1.json',
        'root-marking':D+'review-geometry-marking/advisory-packet-v1.json',
        'root-runtime':D+'review-runtime/advisory-review-v1.json'}
    for lane,p in reviews.items():
        q=read(p);assert q['status'].startswith('PASS') and q['automatic_promotions']==0
        if lane=='root-runtime':assert q['independent_of_primary'] is True and q['root_adjudicated'] is False
    reviewrows={
        'integral-history':read(D+'review-integral/record-adjudications-v1.json')['rows'],
        'analytic':read(reviews['analytic'])['record_dispositions'],
        'geometry':read(D+'review-geometry-marking/per-record-review-v1.json')['records'],
        'root-marking':read(D+'review-geometry-marking/per-record-review-v1.json')['records']}
    oldpath='campaign-code/theory414/root/selected-records-input-v2.json'
    old={r['ordinal']:r for r in read(oldpath)['records']}
    assert re.fullmatch(re.escape(H+'publication-outline-v')+r'[1-9][0-9]*\.json',outline_path)
    outlines=read(outline_path);services=read(H+'record-service-associations-v1.json')['by_ordinal']
    specs={'integral-history':'integral-history','analytic':'analytic','geometry':'geometry','root-marking':'root/marking','root-runtime':'runtime'}
    late=None
    if late_admission:
        late=read(late_admission);assert late['root_adjudicated'] is True and late['automatic_promotions']==0
        for x in late['evidence']:checked(x)
    extras=[]
    for path in extra_admissions:
        value=read(path);assert value['root_adjudicated'] is True and value['adjudicated_by']=='root' and value['automatic_promotions']==0
        for x in value['evidence']:checked(x)
        extras.append((path,value))
    rows=[]
    for lane,folder in specs.items():
        p=D+folder+'/proposed-records-v1.json'
        for i,c in enumerate(read(p)['records']):
            n=c['ordinal'];prev=old[n]
            q=next((r for r in reviewrows.get(lane,[]) if r['ordinal']==n),None)
            if lane!='root-runtime':assert q is not None
            else:assert n==87
            statement=c['statement'];debt=c['remaining_operand'];nxt=c['next_exact_test']
            # Explicit root count correction; raw candidate text stays available.
            statement=re.sub(r'1296\s*positive off-diagonal entries',
                '1296 positive unordered off-diagonal positions (2592 ordered entries)',statement)
            guards=[x if isinstance(x,str) else 'Exact structured guard: '+json.dumps(x,sort_keys=True,separators=(',',':')) for x in c.get('guards',[])]
            if q:guards+=q.get('review_conditions',[])+q.get('qualifications',[])
            if lane=='root-runtime':guards+=read(reviews[lane])['conditions']
            evidence=[checked(x)for x in c.get('evidence',[])]+[math,pin(precedence_path),pin(reviews[lane])]
            for review in sorted(set(reviews.values())- {reviews['root-runtime']}):evidence.append(pin(review))
            if isinstance(c.get('proof'),dict):evidence.append(checked(c['proof']))
            for qualification in precedence['qualifications']:
                if n in qualification['consumer_test_ordinals']:
                    guards.extend([qualification['qualification'],
                        'Completed current input: '+qualification['completed_input'],
                        'Operative remaining boundary: '+qualification['remaining_boundary']])
                    evidence.extend(checked(x)for x in qualification['evidence'])
            if n in (12,59):
                statement+=' Root-adjudicated additional construction: the same whole-domain action is a star representation in an explicit equivalent graph Hilbert metric and has the retained decomposition H0^81; the original L2/PF/physical comparison remains.'
                nxt+=' Consume the completed changed-graph-metric existence and compare the explicit H0^81 decomposition with the original state, energy and generator.'
                evidence.append(pin(H+'cable-graph-metric-adjudication-v1.md'))
            authority='reviewed-scoped-written-result-with-selective-exact-reconstruction'
            if n==87:
                supplied=[]
                for name in ('native-composition-admission-v1.json','candidate-service-contracts-v1.json','publication-evidence-adoption-v1.json'):
                    a=read(H+name);assert a['root_adjudicated']is True and a['automatic_promotions']==0
                    supplied.append(pin(H+name))
                evidence+=supplied
                old_gate='Fresh independent runtime/router review, root admission and actual installed public CLI/policy-view validation remain publication gates.'
                assert debt.startswith(old_gate)
                debt=debt.replace(old_gate,'Fresh independent runtime/router review and the separate root component/service/evidence admissions are supplied. Actual installed public CLI/policy-view activation and validation remain publication gates.',1)
                guards.append('The named independent review records preadmission conditions. The exact separate root admissions are now supplied; no actual activated public execution is inferred before its own receipt.')
            if n==5:
                authority='reviewed-bounded-computational-attempt-no-new-vanishing'
                statement+=' Root authority: this is an unfinished bounded attempt, with no new matrix checkpoint, vanishing theorem or signed source-execution/completion credit.'
            if n==39:guards.append('The signed16/17 component remains a bounded unfinished attempt; the independently proved inverse-metric component has separate authority.')
            if late and n in late['consumer_test_ordinals']:
                statement+=' '+late['accepted_statement'];guards+=late['guards'];nxt+=' '+late['next_exact_test'];evidence+=[pin(late_admission)]+[checked(x)for x in late['evidence']]
            for path,extra in extras:
                if n in extra['consumer_test_ordinals']:
                    statement+=' '+extra['accepted_statement'];guards+=extra['guards'];nxt+=' '+extra['next_exact_test'];evidence+=[pin(path)]+[checked(x)for x in extra['evidence']]
            guards.append('Written, exact, interval-certified, diagnostic-numerical, separately callable and native authorities remain distinct. This scoped record has no native port; any native2/1 admission is separate. No formal kernel theorem or broad original predicate is inferred.')
            assert all(isinstance(x,str) and x for x in [statement,debt,nxt,c['actual_receiver']])
            rows.append(dict(schema='Theory415RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=outlines['titles'][str(n)],campaign='Theory415',lane=lane,integration_lane=lane,
                statement=statement,actual_receiver=c['actual_receiver'],inherited_receiver_description=c['actual_receiver'],guards=list(dict.fromkeys(guards)),remaining_operand=debt,next_exact_test=nxt,
                original_candidate_next_exact_test=c['next_exact_test'],original_candidate_remaining_operand=c['remaining_operand'],parents=c.get('parents',c.get('parent_commitment_ids',prev['parents'])),test_ordinals=[n],
                source_action_ordinals=list(dict.fromkeys(c.get('source_action_ordinals',c.get('source_ids',prev['source_action_ordinals'])))),consumes_record_ids=[prev['id']],
                evidence=list({x['path']:x for x in evidence}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],
                opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),
                authority_class=authority,record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',
                root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,
                no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,
                independent_review_depth='Exact independent depth and distinctions are retained in the named review; guarded peer joins are not independent reproofs.',
                callable_services=services.get(str(n),[]),callable_service_admission='Exact runtime contract and public registry admission are separate from this written association.',
                continuity_association_boundary='Original compound predicates remain. Completed local producers are inputs; watched edges do not discharge their consumers.'))
    rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
    destination=H+f'selected-records-input-v{revision}.json'
    freeze(destination,dict(schema='Theory415RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(precedence_path),pin(H+'historical-qualification-admission-v1.json')]+([pin(late_admission)]if late else [])+[pin(path)for path,_ in extras],publication_outline=pin(outline_path),fresh_reviews=[pin(p)for p in sorted(set(reviews.values()))]))
    return pin(destination)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--math',required=True);p.add_argument('--precedence',required=True);p.add_argument('--revision',type=int,required=True);p.add_argument('--late-admission');p.add_argument('--extra-admission',action='append',default=[]);p.add_argument('--outline',default=H+'publication-outline-v1.json');a=p.parse_args()
    assert a.revision>0
    print(json.dumps(build(a.math,a.precedence,a.revision,a.late_admission,a.extra_admission,a.outline),indent=2))
