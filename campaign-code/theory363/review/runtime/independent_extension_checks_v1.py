"""Actual continuation extension guards on isolated review-owned fixture sources."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import json
from continuation_search_extension import verify_extension, extension_pins, question_context, ExternalSourceCards
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[3]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def relative(p):return str(p.relative_to(ROOT))
checks=[]
def rejected(name,fn,part):
    try:fn()
    except ValueError as e:assert part in str(e),(name,str(e));checks.append({'name':name,'status':'PASS','rejection':str(e)})
    else:raise AssertionError(name+' accepted')
with TemporaryDirectory(prefix='extension-',dir=BASE) as temporary:
    directory=Path(temporary);primary=directory/'primary';primary.write_bytes(b'exact fixture source')
    backend=directory/'backend.py';manifest=directory/'manifest.json';parent=directory/'parent.json';parent.write_text('{}\n')
    draft="EXTENSION_SHA='PENDING'\nRETAINED = 1\n"
    obj={'pins':[{'path':relative(primary),'sha256':sha(primary)}],'parent_manifests':[{'path':relative(parent),'sha256':sha(parent)}],'automatic_promotions':0,'new_native_rules':0,'reviewed_unactivated_backend':{'path':relative(backend),'sha256':sha256(draft.encode()).hexdigest()}}
    def seal():
        manifest.write_text(json.dumps(obj,sort_keys=True)+'\n');expected=sha(manifest)
        backend.write_text(draft.replace("EXTENSION_SHA='PENDING'","EXTENSION_SHA='"+expected+"'"));return expected
    expected=seal();verify_extension(relative(manifest),expected,relative(backend))
    pins=extension_pins(relative(manifest),relative(backend));assert pins[relative(primary)]==sha(primary) and pins[relative(manifest)]==expected and pins[relative(backend)]==sha(backend)
    checks.append({'name':'actual verifier accepts sole digest activation and exact explicit pin closure','status':'PASS'})
    rejected('unactivated PENDING never authorizes',lambda:verify_extension(relative(manifest),'PENDING',relative(backend)),'unreviewed')
    backend.write_text(backend.read_text()+'RETAINED = 2\n')
    rejected('other backend bytes cannot change under sole activation',lambda:verify_extension(relative(manifest),expected,relative(backend)),'beyond reviewed')
    expected=seal();active="EXTENSION_SHA='"+expected+"'";backend.write_text(backend.read_text()+active+'\n')
    rejected('duplicate active digest literal rejected',lambda:verify_extension(relative(manifest),expected,relative(backend)),'sole declared')
    expected=seal();primary.write_bytes(b'changed primary')
    rejected('actual primary source mutation rejected',lambda:verify_extension(relative(manifest),expected,relative(backend)),'changed reviewed source')
    primary.write_bytes(b'exact fixture source');expected=seal();parent.write_text('{"changed":true}\n')
    rejected('actual parent manifest mutation rejected',lambda:verify_extension(relative(manifest),expected,relative(backend)),'changed inherited')
    parent.write_text('{}\n')
    for field in ['automatic_promotions','new_native_rules']:
        obj[field]=False;expected=seal()
        rejected('boolean zero rejected '+field,lambda:verify_extension(relative(manifest),expected,relative(backend)),'strict advisory')
        obj[field]=0
    context=directory/'context.json';context.write_text(json.dumps({'automatic_promotions':0,'rows':[{'question':'Exact registered question','id':'exact'}]}))
    exact=question_context(relative(context),'Exact registered question');near=question_context(relative(context),'exact registered question')
    assert len(exact['rows'])==1 and near['rows']==[] and exact['automatic_promotions']==0
    checks.append({'name':'full-question context uses literal identity rather than inferred semantic match','status':'PASS'})
    cards=directory/'cards.json';card={'id':'independent-source','title':'Review fixture primary','text':'Review fixture primary 2609.00001v1','paper_id':'2609.00001v1','input_sort':'SourceCard','executable':False,'automatic_promotions':0}
    inv={'automatic_promotions':0,'activation_review_pending':False,'cards':[card]};cards.write_text(json.dumps(inv))
    external=ExternalSourceCards(relative(cards));result=external.query('2609.00001v1',4)
    assert result['portfolio'][0]['id']==card['id'] and result['matching']=='explicit versioned source identifier'
    assert result['native_input_inferred'] is False and result['automatic_promotions']==0 and result['mirrored_corpus_counts_changed'] is False
    checks.append({'name':'actual external version routing remains separate advisory SourceCard','status':'PASS'})
    for field,value,part in [('activation_review_pending',True,'external source inventory'),('automatic_promotions',False,'external source inventory')]:
        changed={**inv,field:value};cards.write_text(json.dumps(changed));rejected('unreviewed or nonliteral zero external inventory '+field,lambda:ExternalSourceCards(relative(cards)),part)
    inv['cards'][0]['executable']=True;cards.write_text(json.dumps(inv));rejected('executable external SourceCard rejected',lambda:ExternalSourceCards(relative(cards)),'advisory only')
receipt={'schema':'Theory363IndependentExtensionControls-v1','status':'PASS','automatic_promotions':0,'authority':'actual production extension APIs on isolated review-owned fixtures; no author fixture replay or current activation','checks':checks,'code_pins':[{'path':p,'sha256':sha(ROOT/p)} for p in ['apoly/continuation_search_extension.py','apoly/autonomous_runtime.py']],'current_backend_activated':False}
(BASE/'independent-extension-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','checks':len(checks)}))
