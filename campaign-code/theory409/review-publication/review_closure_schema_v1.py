"""Check exact zero-closure projection and current partition; no closure action."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from review_selection_v1 import R,D,O,read,pin,need,write
sys.path.insert(0,str(R/D/'publication-engineering'))
from review_count_view_v2 import review_count_view
from whole_binding_closure_v1 import exact_partition


def main():
    review_path=O+'local-binding-review-v2.json'
    original=read(review_path);original_ref=pin(review_path)
    opening_ref=original['opening_operative_view'];selected_ref=original['selected_records']
    cases=[]
    def reject(label, operation):
        try:operation()
        except (ValueError,AssertionError,KeyError,TypeError) as exc:
            cases.append(dict(case=label,status='PASS',result='REJECTED',reason=str(exc)))
        else:raise AssertionError('Hostile fixture accepted: '+label)
    def fixture(changes=None,opening_change=None):
        candidate=deepcopy(original);opening=deepcopy(read(opening_ref['path']))
        if changes:changes(candidate)
        if opening_change:opening_change(opening)
        objects={review_path:candidate,opening_ref['path']:opening,selected_ref['path']:read(selected_ref['path'])}
        def fixture_pin(path):
            if path not in objects:return pin(path)
            raw=json.dumps(objects[path],sort_keys=True).encode()
            return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
        oref,sref=fixture_pin(opening_ref['path']),fixture_pin(selected_ref['path'])
        candidate['opening_operative_view']=oref;candidate['selected_records']=sref
        return review_count_view(candidate,fixture_pin(review_path),oref,sref,objects.__getitem__,fixture_pin)
    view,projection=review_count_view(original,original_ref,opening_ref,selected_ref,read,pin)
    need(view['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX' and view['new_producers']==[], 'Zero-discharge metadata view')
    need({k:v for k,v in view.items() if k!='recommendation'}=={k:v for k,v in original.items() if k!='recommendation'}, 'Unexpected projection change')
    cases.append(dict(case='actual-sealed-review-projection',status='PASS',result='ONLY-RECOMMENDATION-METADATA-DIFFERS'))
    changes=[('nonzero-closure','new_whole_binding_closures',1),('boolean-closure','new_whole_binding_closures',False),('accepted-binding','accepted_bindings',[dict(commitment_id='x',facet_id='y')]),('nonempty-bindings','bindings',[dict(commitment_id='x',facet_id='y')]),('closure-record','record_ids',['x']),('hidden-producer','new_producers',['x']),('false-producer-list','new_producers',False),('promotion','automatic_promotions',1),('boolean-promotion','automatic_promotions',False),('nonindependent','independent_of_primary',False),('parent-closure','broad_parent_closures',1),('boolean-parent','broad_parent_closures',False),('prefix-flag','completed_prefix_exactly_preserved',False),('rewrite-history','do_not_rewrite_historical_record_or_contexts',False),('erase-reopening','preserve_completed_binding_as_input_and_reopen_after_dependency_change',False),('old-count','old_completed_inputs',132),('completed-count','total_completed_inputs',132),('pending-count','pending_bindings',2298),('schema','schema','Unknown'),('status','status','PENDING'),('recommendation','recommendation','ACCEPT-ALL')]
    for label,key,value in changes:reject(label,lambda key=key,value=value:fixture(lambda x:x.update({key:value})))
    reject('overlap',lambda:fixture(opening_change=lambda x:x['operative_pairs'].append(x['completed_local_pairs'][0])))
    reject('dropped-pending',lambda:fixture(opening_change=lambda x:x['operative_pairs'].pop()))
    reject('duplicate-completed',lambda:fixture(opening_change=lambda x:x['completed_local_pairs'].append(x['completed_local_pairs'][0])))
    reject('opening-promotion',lambda:fixture(opening_change=lambda x:x.update(automatic_promotions=1)))
    reject('review-pin',lambda:review_count_view(original,dict(original_ref,sha256='0'*64),opening_ref,selected_ref,read,pin))
    reject('selected-pin',lambda:review_count_view(original,original_ref,opening_ref,dict(selected_ref,sha256='0'*64),read,pin))
    reject('unsealed-object',lambda:review_count_view(dict(original,independent_of_primary=False),original_ref,opening_ref,selected_ref,read,pin))
    scope=read(D+'root/execution-scope-v1.json');roles=read(D+'root/input-versions-v1.json')['inputs'];con=read(D+'root/continuity-conservation-v1.json')
    input_refs=[scope['local_debt_lifecycle'],roles['local_debt_lifecycle'],opening_ref,con['operative_view'],pin(D+'root/local-binding-completion-v1.json'),roles['residual_decisions']]
    for ref in input_refs:need(pin(ref['path'])==ref,'Changed partition input')
    old,lifecycle,opening,successor,local,residual=[read(ref['path']) for ref in input_refs]
    arguments=[old,lifecycle,opening,successor,local,view,residual]
    partition=exact_partition(*arguments)
    need(partition==dict(parents=63,facets=562,bindings=2299,completed_inputs=131,new_whole_binding_closures=0),'Exact current partition')
    cases.append(dict(case='actual-current-partition',status='PASS',result=partition))
    def partition_fixture(change):
        values=deepcopy(arguments);change(values);return exact_partition(*values)
    reject('rewrite-completed-evidence',lambda:partition_fixture(lambda a:a[1]['completed_bindings'][0].update(unapproved=True)))
    reject('successor-drops-pending',lambda:partition_fixture(lambda a:a[3]['operative_pairs'].pop()))
    reject('root-parent-closure',lambda:partition_fixture(lambda a:a[4].update(full_parent_closed=True)))
    def unreviewed(a):
        parent,facet=a[2]['operative_pairs'][0];row=dict(commitment_id=parent,facet_id=facet,record_ids=['unreviewed'])
        a[1]['completed_bindings'].append(row);a[4].update(completed_bindings=[row],new_whole_binding_closures=1,record_ids=['unreviewed'])
    reject('unreviewed-new-closure',lambda:partition_fixture(unreviewed))
    need(pin(review_path)==original_ref,'Frozen review mutated')
    result=dict(schema='Theory409IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,original_review=original_ref,selected_records=selected_ref,helper=pin(D+'publication-engineering/review_count_view_v2.py'),exact_partition_helper=pin(D+'publication-engineering/whole_binding_closure_v1.py'),finalizer=pin(D+'publication-engineering/finish_campaign_v4.py'),independent_test_implementation=pin(O+'review_closure_schema_v1.py'),inputs=input_refs,actual_partition=partition,projection=projection,test_count=len(cases),hostile_rejections=sum(r['result']=='REJECTED' for r in cases),cases=cases,original_review_bytes_unchanged=True,only_metadata_changes=['recommendation'],scope='Independent count-view compatibility and exact actual partition. No campaign finalizer, remote check or whole-binding promotion was executed.',semantics='The empty new_producers list means no witnesses for newly closed whole bindings; all89 scoped producers and their residual consumers remain.')
    out=write('closure-schema-review-v1.json',result)
    print(json.dumps(dict(status='PASS-ADVISORY',tests=len(cases),review=out)))


if __name__=='__main__':main()
