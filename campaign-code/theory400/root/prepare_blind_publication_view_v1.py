from pathlib import Path
import json,hashlib,copy
D=Path('campaign-code/theory400');src=D/'blind/advisory-v1.json'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,v):
 assert not p.exists();p.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
x=json.loads(src.read_bytes());before=copy.deepcopy(x);changes=[]
mapping={'search-current.json':str(D/'blind/frozen/search-current.json'),'search-manual.md':str(D/'blind/frozen/search-manual.md')}
def project(v,path=''):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys() and v['path'] in mapping:
   old={k:v[k] for k in ['path','bytes','sha256']};new=pin(mapping[v['path']]);assert (old['bytes'],old['sha256'])==(new['bytes'],new['sha256']);v.update(new);changes.append(dict(json_pointer=path,before=old,after=new))
  for k,w in v.items():project(w,path+'/'+k.replace('~','~0').replace('/','~1'))
 elif isinstance(v,list):
  for i,w in enumerate(v):project(w,path+'/'+str(i))
project(x)
q=dict(schema='Theory400BlindImmutablePublicationView-v1',original_advisory=pin(src),original_seal=pin(D/'blind/manifest-v1.json'),original_root_adjudication=pin(D/'root/blind-adjudication-v1.json'),only_reference_paths_changed=changes,original_outputs_and_conclusions_unchanged=True,automatic_promotions=0,root_adjudicated=True)
x['publication_qualification']=q
p=D/'blind/advisory-packet-v1.json';put(p,x)
occ=[]
def collect(v,pointer=''):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=v.keys():occ.append(dict(json_pointer=pointer,reference={k:v[k] for k in ('path','bytes','sha256')}))
  for k,w in sorted(v.items()):collect(w,pointer+'/'+k.replace('~','~0').replace('/','~1'))
 elif isinstance(v,list):
  for i,w in enumerate(v):collect(w,pointer+'/'+str(i))
collect(x)
# The old live references occur only in the explicit historical before display.
# They must not masquerade as operative pins, so serialize them as historical strings.
for change in x['publication_qualification']['only_reference_paths_changed']:
 old=change.pop('before');change['historical_live_path_at_execution']=old['path'];change['identical_bytes']=old['bytes'];change['identical_sha256']=old['sha256']
p.unlink();put(p,x);occ=[];collect(x)
for row in occ:
 r=row['reference'];assert pin(r['path'])==r,r['path']
namespace=dict(schema='ReferenceNamespaceDeclaration-v1',namespace='repository-relative',reference_base=None,namespace_inferred_at_runtime=False,packet=pin(p),pin_occurrence_count=len(occ),pin_occurrences=occ,automatic_promotions=0)
put(D/'publication-prep/blind-reference-namespace-v1.json',namespace)
put(D/'root/blind-publication-qualification-v1.json',dict(schema='Theory400RootBlindPublicationQualification-v1',automatic_promotions=0,root_adjudicated=True,source=pin(src),view=pin(p),namespace=pin(D/'publication-prep/blind-reference-namespace-v1.json'),verdict='Exact historical conclusions and commands retained; only two mutable operationalalias paths resolve to their equalbytes alreadyfrozen snapshots.',mathematical_promotion=False))
print('PASS publicationview',len(changes),'aliasrefs;',len(occ),'literalpins; originalpacket untouched')
