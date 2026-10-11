from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,d,raw=False):
 b=d if raw else (json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
receipt='campaign-code/theory378/root/manual-validation/native-interfaces-stdout-v2.json'
assert read(receipt)['returncode']==0
s=(R/'theory378-search-manual-v2.md').read_text().replace('theory378-search-current-v2.json','theory378-search-current-v3.json').replace('../.poly-complex-theory378-search-view','../.poly-complex-theory378-final-search-view')
old='-- ./campaign-code/theory361/run-python.sh apoly/current_atlas_search.py --config theory378-search-current-v3.json interfaces'
assert old in s;s=s.replace(old,'-- interfaces')
s+='\nRevision3 tests the policy-view forwarding boundary: pass only the search\nsubcommand and its arguments after `--`; the helper supplies the launcher,\nentrypoint and frozen configuration. The rejected revision2 invocation is\nretained in the manual-validation evidence. No implementation changed.\n'
manual=freeze('theory378-search-manual-v3.md',s.encode(),True)
c=copy.deepcopy(read('theory378-search-current-v2.json'));c.update(documentation_revision='theory378-v3',immutable_configuration='theory378-search-current-v3.json',immutable_manual='theory378-search-manual-v3.md',manual='theory378-search-manual-v3.md');c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('current-v2','current-v3');c['previous_documentation_configuration']=pin('theory378-search-current-v2.json');c['documentation_change']='Use only search arguments in the policy-view helper; exact corrected invocation passed. No implementation or mathematics change.'
conf=freeze('theory378-search-current-v3.json',c)
(R/'search-current.json').write_bytes((R/conf['path']).read_bytes());(R/'search-manual.md').write_bytes((R/manual['path']).read_bytes())
oldscope=read('planning/after-theory378/scope-v1.json');scope=copy.deepcopy(oldscope);scope['current_manual']=manual;scope['current_search_configuration']=conf;scope['documentation_only_parent_scope']=pin('planning/after-theory378/scope-v1.json');scope['documentation_correction']='Tested helper command forwarding; all mathematical scope/question/context/binding/source/lifecycle fields remain unchanged.'
assert scope['questions']==oldscope['questions'];assert scope['operative_binding_view']==oldscope['operative_binding_view'];assert scope['opening_prefix']==oldscope['opening_prefix'];scope_ref=freeze('planning/after-theory378/scope-v2.json',scope);assert scope_ref['bytes']<100000000
freeze('campaign-code/theory378/root/documentation-successor-correction-v1.json',dict(status='PASS',manual=manual,configuration=conf,successor=scope_ref,parent_successor=pin('planning/after-theory378/scope-v1.json'),actual_corrected_invocation=pin(receipt),changed_fields=['current_manual','current_search_configuration','documentation_only_parent_scope','documentation_correction'],all_mathematical_and_continuity_fields_unchanged=True,ledger_not_mutated=True,automatic_promotions=0))
print(json.dumps(dict(status='DOCUMENTATION-CORRECTED',successor=scope_ref)))
