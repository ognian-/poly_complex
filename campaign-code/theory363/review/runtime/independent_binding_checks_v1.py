"""Fresh operational comparison, using real current80 record guards, no constructors."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,time
from theory361_adjudication import records, query as historical_query
from theory363_live_search_current import _bindings, _retained361_frame
from theory361_live_search_current import Source as HistoricalSource, question_context
from theory359_live_search_current_v2 import clarify
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[3]
def pin(relative):return {'path':relative,'sha256':sha256((ROOT/relative).read_bytes()).hexdigest()}
rows,manifest=records();checks=[];start=time.monotonic()
for row in rows:
    binding=row['native_binding'];q=row['title']+' '+binding['profile']
    intent={k:binding[k] for k in ('input_sort','output_sort','interface')}
    old=historical_query(q,limit=16,**intent);new=_bindings(q,limit=16,**intent)
    assert old==new, row['id']
    retained={p['id'] for f in new['retained_family_profiles'] for p in f['profiles']}
    assert row['id'] in retained,row['id']
    assert new['registry_record_count']==80 and new['native_checker_calls']==0
    assert new['native_input_inferred_from_question'] is False and new['source_card_cast'] is False
    checks.append({'kind':'real whole registry binding value comparison','id':row['id'],'status':'PASS','retained_profiles':len(retained)})
    if len(checks)%20==0:print(json.dumps({'progress_bindings':len(checks),'elapsed':time.monotonic()-start}),flush=True)
controls=[('conflicting', 'input_sort: Theory357GammaReceiverInput input_sort: FictionalInput', {},'conflicting-declared-intent'),('invisible','Gamma',{'input_sort':'IndependentUnknownSort'},'declared-intent-not-visible'),('empty','',{},'empty-query-abstention'),('nolexical','qzvpkxtr',{},'bounded-no-lexical-match')]
for name,q,intent,status in controls:
    old=historical_query(q,limit=4,**intent);new=_bindings(q,limit=4,**intent);assert old==new and new['status']==status
    checks.append({'kind':'intent or bounded abstention','name':name,'status':'PASS'})
for q,limit,intent in [('q',True,{}),('q',0,{}),(['q'],4,{}),('q',4,{'input_sort':['bad']}),('q',4,{'interface':' bad '})]:
    for fn in (historical_query,_bindings):
        try:fn(q,limit=limit,**intent)
        except ValueError:pass
        else:raise AssertionError('malformed literal accepted')
checks.append({'kind':'five malformed query/intent pairs agree on rejection','status':'PASS'})
correction=json.loads((ROOT/'theory359-receiver-scope-clarification.json').read_text())['corrections'][0]
raw={'nested':[{'id':correction['node_id'],'receiver_scope':'original preserved scope'}],'extra':'independent ancestor fixture'}
class Parent:
    def query(self,question,*,limit):return raw
    inherited_attribute='delegated'
q=rows[-1]['title']; oldsource=HistoricalSource(Parent(),lambda:None)
oldframe=oldsource.query(q,limit=4)
newframe=clarify(deepcopy(raw));_retained361_frame(newframe,_bindings(q,limit=4),question_context(q))
assert oldframe==newframe and raw['nested'][0]['receiver_scope']=='original preserved scope'
checks.append({'kind':'actual old361 Source body frame value identity including recursive clarify and deepcopy','status':'PASS'})
receipt={'schema':'Theory363IndependentDirectBindingControls-v1','status':'PASS','automatic_promotions':0,'authority':'fresh actual records and operational adapter comparisons; no mathematical receiver execution','elapsed_seconds':time.monotonic()-start,'checks':checks,'registry_record_count':len(rows),'native_checker_calls':0,'parent_receiver_fixture_only_for_frame':True,'code_pins':[pin(p) for p in ['apoly/theory361_adjudication.py','apoly/theory359_binding_search.py','apoly/theory361_live_search_current.py','apoly/theory363_live_search_current.py']],'registry_manifest_pin':pin('adjudication/theory361/manifest.json'),'backend_activated':False}
(BASE/'independent-bindings-receipt-v1.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'bindings':len(rows),'elapsed':time.monotonic()-start}),flush=True)
