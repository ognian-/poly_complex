"""Add the explicit unchanged-scope/current-search qualification to the preview."""
from pathlib import Path
from hashlib import sha256
import ast,copy,difflib,json
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
OUT=D/'previews-v3';OUT.mkdir(exist_ok=True)
def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def store(destination,data):
 raw=data if type(data)is bytes else(json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
 p=OUT/Path(destination).name
 assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw)
 return dict(preview=pin(str(p.relative_to(R))),destination=dict(path=destination,bytes=len(raw),sha256=sha256(raw).hexdigest()))
oldmap=json.loads((D/'previews-v2/destination-map-v1.json').read_text());files=copy.deepcopy(oldmap['files']);byname={r['destination']['path']:r for r in files}
qpath='campaign-code/theory399/root/current-scope-search-qualification-v1.json'
cert='campaign-code/theory399/root/search-native-ports-projection-v1.json'
q=dict(schema='Theory399CurrentScopeSearchQualification-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,frozen_complete_successor=pin('planning/after-theory399/scope-v1.json'),historical_search_configuration=pin('theory399-search-current-v1.json'),historical_search_manual=pin('theory399-search-manual-v1.md'),operative_search_configuration=byname['theory399-search-current-v2.json']['destination'],operative_search_manual=byname['theory399-search-manual-v2.md']['destination'],search_encoding_admission=byname[cert]['destination'],qualification='The complete frozen successor scope retains its original identity and all mathematical commitments. Its v1 search snapshot references are historical publication evidence; actual operative retrieval uses the explicitly admitted canonical zero-port projection and v2 configuration/manual. Opening the successor must capture these actual current pointers and preserve the full historical scope.',scope_rewritten=False,mathematical_commitments_changed=False,mathematical_authority_expansion=False,new_native_ports=0,new_completed_bindings=0,successor_opened=False,goal_complete=False,failed_original_retrieval=pin('campaign-code/theory399/publication-support-followup/public-check/failure-receipt-v1.json'))
qentry=store(qpath,q);files.append(qentry)
helperpath='campaign-code/theory399/publication-engineering/finish_campaign_v8.py'
old=(R/byname[helperpath]['preview']['path']).read_text();new=old
anchor='def trajectory_check(t):\n'
addition='''def scope_search_qualification_check():
 path='campaign-code/theory399/root/current-scope-search-qualification-v1.json'
 q=read(path);zero(q,'current scope/search qualification')
 need(q['root_adjudicated']is True and q['adjudicated_by']=='root','Current scope qualification lacks root admission')
 refs={'frozen_complete_successor':SUCCESSOR,'historical_search_configuration':'theory399-search-current-v1.json','historical_search_manual':'theory399-search-manual-v1.md','operative_search_configuration':'theory399-search-current-v2.json','operative_search_manual':'theory399-search-manual-v2.md','search_encoding_admission':'campaign-code/theory399/root/search-native-ports-projection-v1.json'}
 need(all(q[k]==pin(p)for k,p in refs.items()),'Current scope/search qualification pin mismatch')
 need(all(q[k]is False for k in ['scope_rewritten','mathematical_commitments_changed','mathematical_authority_expansion','successor_opened','goal_complete']),'Search repair cannot rewrite scope or advance authority')
 need(type(q['new_native_ports'])is int and q['new_native_ports']==0 and type(q['new_completed_bindings'])is int and q['new_completed_bindings']==0,'Search repair cannot add ports or closures')
 checked_pin_tree(q)
 return pin(path)

'''
assert new.count(anchor)==1;new=new.replace(anchor,addition+anchor)
anchor=" projection=validate_projection(R,cfg);need(projection['status']=='PASS','Current search encoding projection differs')"
assert new.count(anchor)==1;new=new.replace(anchor,anchor+'\n scope_search_qualification_check()')
anchor="search_encoding_admission='campaign-code/theory399/root/search-native-ports-projection-v1.json',search_encoding_validator="
assert new.count(anchor)==1;new=new.replace(anchor,"current_scope_qualification='campaign-code/theory399/root/current-scope-search-qualification-v1.json',"+anchor)
anchor="'current_search_deployment_repair':'campaign-code/theory399/root/search-native-ports-projection-v1.json'}"
assert new.count(anchor)==1;new=new.replace(anchor,"'current_search_deployment_repair':'campaign-code/theory399/root/search-native-ports-projection-v1.json','current_scope_qualification':'campaign-code/theory399/root/current-scope-search-qualification-v1.json'}")
anchor="  if key in pointer and not(key=='current_search_deployment_repair'and pointer[key]==pin('campaign-code/theory399/root/search-native-ports-projection-v1.json')):pointer['inherited_theory398_'+key]=pointer.pop(key)"
assert new.count(anchor)==1;new=new.replace(anchor,"  if key in pointer and pointer[key]!=pin(refs[key]):pointer['inherited_theory398_'+key]=pointer.pop(key)")
ast.parse(new);hentry=store(helperpath,new.encode());files=[hentry if r['destination']['path']==helperpath else r for r in files]
store('finish-v8-final.diff',''.join(difflib.unified_diff((R/'campaign-code/theory399/publication-engineering/finish_campaign_v7.py').read_text().splitlines(True),new.splitlines(True),fromfile='finish_campaign_v7.py',tofile='finish_campaign_v8.py')).encode())
final=copy.deepcopy(oldmap);final['schema']='Theory399SearchProjectionInstallPreview-v3';final['files']=files;final['previous_preview']=pin(str((D/'previews-v2/destination-map-v1.json').relative_to(R)));final['scope_qualification']=qentry['destination'];final['exact_projection_controls']=pin(str((D/'controls-v2.json').relative_to(R)));final['implementation']=pin(str(Path(__file__).relative_to(R)))
p=store('destination-map-v3.json',final);print(json.dumps(p['preview']));print('Final10-file preview includes unchanged scope identity and exact current399 repair/qualification closure pins; no authority writes')
