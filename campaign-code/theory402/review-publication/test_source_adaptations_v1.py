"""Exact root phase-role and collision-free metadata checks; no output admission."""
from pathlib import Path
from collections import Counter
import ast,copy,gzip,json,re,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory402/';P=R/D/'publication-prep';sys.path.insert(0,str(P))
from source_context_manifest_v1 import merge_source_context
from publication_io_v1 import pin,read

def need(ok,msg):
 if not ok:raise AssertionError(msg)
rejects=[]
def reject(name,fn):
 try:fn()
 except (ValueError,AssertionError,KeyError,TypeError)as e:rejects.append(dict(name=name,status='rejected',reason=str(e)));return
 raise AssertionError('Accepted hostile '+name)
assembly=read(D+'root/record-assembly-input-v1.json');source=assembly['source_context'];contract=read(D+'root/publication-contract-v1.json');roles=read(D+'root/input-versions-v1.json');selected=roles['inputs']['selected_records'];cov=json.loads(gzip.decompress((R/D/'root/complete-receiver-coverage-v1.json.gz').read_bytes()))
metadata=dict(schema='Theory402SourceContext-v1',phase_separated_lane_advisories=read(roles['inputs']['reviewed_mathematics']['path'])['lane_advisories'],fresh_reviews=read(roles['inputs']['reviewed_mathematics']['path'])['reviews'],mathematical_adjudication=contract['mathematical_adjudication'],mirrors_read_only=True,publication_authority='Source evidence, scoped proofs, checked instances and native composition remain distinct.',automatic_promotions=0)
merged=merge_source_context(source,metadata);need(merged['authority']==source['authority'] and all(merged[k]==v for k,v in source.items()),'Root source fields changed')
for name,x,y in [('writable-mirror',{**source,'mirrors_read_only':False},metadata),('missing-root-authority',{k:v for k,v in source.items()if k!='authority'},metadata),('overwritten-root-authority',source,{**metadata,'authority':'changed'}),('promotion',source,{**metadata,'automatic_promotions':1}),('boolean-promotion',source,{**metadata,'automatic_promotions':False}),('conflicting-schema',{**source,'schema':'Wrong'},metadata)]:reject(name,lambda x=x,y=y:merge_source_context(x,y))
def get_function(path,name):
 tree=ast.parse(path.read_text());node=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name==name);space={'Path':Path,'re':re};exec(compile(ast.Module(body=[node],type_ignores=[]),str(path),'exec'),space);return space[name]
f=get_function(P/'finalize_continuity_v11.py','validate_source_review_role');out=f(contract,cov,selected,merged,read,pin);need(out['schema']=='Theory402ContinuitySourceRoleQualification-v2'and out['phase_evidence']==source['phase_evidence'],'Exact current phase role failed')
for name,change in [('dropped-phase',lambda x:x['phase_evidence'].pop()),('swapped-phase',lambda x:x['phase_evidence'].reverse()),('changed-phase-pin',lambda x:x['phase_evidence'][0].update(sha256='0'*64)),('promoted-source',lambda x:x.update(automatic_promotions=1)),('stale-mathematical-adjudication',lambda x:x['mathematical_adjudication'].update(sha256='0'*64))]:
 bad=copy.deepcopy(merged);change(bad);reject(name,lambda bad=bad:f(contract,cov,selected,bad,read,pin))
reject('unadjudicated-coverage',lambda:f(contract,{**cov,'root_adjudicated':False},selected,merged,read,pin))
reject('missing-explicit-advisory-state',lambda:f(contract,{k:v for k,v in cov.items()if k!='root_adoption_required'},selected,merged,read,pin))
reject('different-selected-version',lambda:f(contract,cov,{**selected,'sha256':'0'*64},merged,read,pin))
def guards(path):
 return Counter(ast.unparse(n)for n in ast.walk(ast.parse(path.read_text()))if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='need')
a,b=guards(P/'finalize_continuity_v10.py'),guards(P/'finalize_continuity_v11.py');removed=list((a-b).elements());need(len(removed)==3,'Unexpected source guard changes')
# Every old assertion outside the changed role function remains identical.
def assertions(path):return Counter(ast.dump(n,include_attributes=False)for n in ast.walk(ast.parse(path.read_text()))if isinstance(n,ast.Assert))
need(assertions(P/'finalize_continuity_v10.py')==assertions(P/'finalize_continuity_v11.py'),'Continuity assertions changed')
result=dict(schema='Theory402SourceRoleAdaptationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,authoritative_writes=0,root_source_authority_preserved=True,explicit_phase_evidence_count=6,phase_evidence=source['phase_evidence'],source_role_qualification_fixture=out,primary_packets=4,runtime_review_packets=1,continuity_review_packets=1,all_continuity_assertions_unchanged=True,inherited_function_guard_count=sum(a.values()),unchanged_function_guards=sum((a&b).values()),three_explicit_source_role_replacements=removed,hostile_count=len(rejects),hostile_rejections=rejects,implementation=pin(str(Path(__file__).resolve().relative_to(R))))
(R/D/'review-publication/source-adaptation-validation-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','hostile_count','inherited_function_guard_count','unchanged_function_guards']},indent=2))
