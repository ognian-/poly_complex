"""Materialize exact effective Theory404 sources and bind the Theory405 adapter.

This writes only this campaign's two publication engineering directories. It
never executes publication, activation, ledger mutation, or authority adoption.
"""
from pathlib import Path
from hashlib import sha256
import ast, importlib.util, json
R=Path(__file__).resolve().parents[3]
D=R/'campaign-code/theory405'
E=D/'publication-engineering'
OLD='campaign-code/theory404/publication-engineering/inherited_logic_v1.py'
OLD_HASH='2d7591c15e87c866f1dd65d19f6e54a02e78069efe496e036643f5c21185f732'
def pin(path):
 p=R/path; b=p.read_bytes(); return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(path,data):
 p=R/path; p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists() and p.read_bytes()!=data: raise ValueError('Immutable output differs: '+path)
 p.write_bytes(data)
 return pin(path)
def dump(x):return (json.dumps(x,indent=2,sort_keys=True)+'\n').encode()
def main():
 assert pin(OLD)['sha256']==OLD_HASH
 spec=importlib.util.spec_from_file_location('verified_theory404_logic',R/OLD)
 old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
 source_roles={};provenance=[]
 for role in old.SOURCES:
  text=old.source_for(role)
  wrapper='campaign-code/theory404/'+role
  record=dict(role=role,effective_source_input=old.SOURCES[role],actual_wrapper=pin(wrapper),adapter=pin(OLD))
  if role=='publication-prep/compact_questions_v1.py':record['context_extension']=old.CONTEXT
  if role=='publication-prep/preflight_v1.py':
   # The actual404 wrapper overrides this function after the inherited exec.
   w=(R/wrapper).read_text();module=ast.parse(w)
   override=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name=='blind_packet_path')
   new=ast.get_source_segment(w,override)
   node=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='blind_packet_path')
   lines=text.splitlines(keepends=True)
   text=''.join(lines[:node.lineno-1])+new+'\n'+''.join(lines[node.end_lineno:])
   record['actual_wrapper_override']='blind_packet_path; placed before CLI main as well as imports'
  # Retain the actual effective404 bytes, including three qualified label bugs.
  ref=freeze('campaign-code/theory405/publication-engineering/effective-theory404/'+role+'.txt',text.encode())
  source_roles[role]=ref;record['effective_snapshot']=ref;provenance.append(record)
 role='publication-engineering/prepare_blind_namespace_v1.py'
 ref=pin('campaign-code/theory404/'+role)
 source_roles[role]=freeze('campaign-code/theory405/publication-engineering/effective-theory404/'+role+'.txt',(R/ref['path']).read_bytes())
 provenance.append(dict(role=role,actual_implementation=ref,effective_snapshot=source_roles[role]))
 manifest=dict(schema='Theory405EffectivePredecessorImplementation-v1',automatic_promotions=0,root_adjudicated=False,sources=source_roles,provenance=provenance,original_dependencies=old.dependencies(),label_qualification=pin('campaign-code/theory404/root/campaign-label-qualification-v1.json'),scope='Effective404 implementation is materialized once; no recursive wrapper invocation or latest-file lookup.')
 freeze('campaign-code/theory405/publication-engineering/effective-predecessor-manifest-v1.json',dump(manifest))
 print(json.dumps(dict(status='PASS',materialized_roles=len(source_roles),manifest=pin('campaign-code/theory405/publication-engineering/effective-predecessor-manifest-v1.json'))))
if __name__=='__main__':main()
