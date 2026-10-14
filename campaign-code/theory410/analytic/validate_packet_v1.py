from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=read(ROOT/'campaign-code/theory410/opening-continuity/analytic-portfolio-v1.json');r=read(D/'per-test-results-v1.json')['rows'];assert sorted(x['ordinal']for x in r)==p['test_ordinals']
assert all(x['automatic_promotions']==0 and not x['full_parent_closed']and not x['root_adjudicated']for x in r)
checks=[]
for file,key,expected in [('literal-results-v1.json.gz','current_array_index',p['owned_literal_binding_row_indices']),('watched-producer-results-v1.json.gz','current_array_index',p['watched_producer_literal_binding_row_indices']),('literal-variant-results-v1.json','variant_index',p['literal_variant_indices']),('source-action-results-v1.json','source_consumer_row_index',p['source_consumer_row_indices'])]:
 rows=read(D/file)['rows'];assert sorted(x[key]for x in rows)==sorted(expected);assert all(x['automatic_promotions']==0 for x in rows);checks.append({'file':file,'exact_rows':len(rows),'status':'PASS'})
disc=read(D/'discovery-consumer-results-v1.json.gz')['rows'];assert sorted((x['discovery_question_index'],x['consumer_test_ordinal'])for x in disc)==sorted(tuple(x)for x in p['discovery_question_index_and_consumer_ordinal'])
verified={}
def walk(x):
 if isinstance(x,dict):
  if {'path','sha256'}<=set(x)and isinstance(x['path'],str)and x['path'].startswith('campaign-code/theory410/'):
   path=ROOT/x['path'];now=pin(path);assert now['sha256']==x['sha256'],x['path']
   if 'bytes'in x:assert now['bytes']==x['bytes'],x['path']
   verified[x['path']]=now
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
# Verifycurrentnewproducer pins throughoutfullhandoffs; historicalmetadata staysfrozen.
for path in D.iterdir():
 if path.suffix in['.json','.gz']and path.name not in['validation-v1.json','seal-v1.json']:walk(read(path))
for source in read(D/'source-pins-v1.json')['sources']:
 x=source['source'];assert pin(Path(x['path']))==x
for x in p['complete_inputs'].values():
 if isinstance(x,dict)and {'path','sha256','bytes'}<=set(x):assert pin(ROOT/x['path'])==x
assert read(D/'density-positive-output-v1.json')['status']=='PASS';assert read(D/'density-changed-output-v1.json')['status']=='PASS';assert read(D/'density-hostile-output-v1.json')['status']=='REJECT'
eff=read(D/'effort-v1.json');assert eff['paper_to_execution_numerator']>=30 and eff['denominator']==90
sizes=[(str(x.relative_to(ROOT)),x.stat().st_size)for x in D.iterdir()if x.is_file()];assert max(n for _,n in sizes)<100000000
out={'schema':'Theory410AnalyticPacketValidation-v1','status':'PASS','tests':len(r),'checks':checks,'discovery_consumer_pairs':len(disc),'current410_verified_pin_count':len(verified),'exact_sources':len(read(D/'source-pins-v1.json')['sources']),'inherited_top_inputs_verified':True,'historical_nested_authority':'Preserved historicalrecords are not automaticallyreplayed; rootcurrentqualifications remainbinding.','maximum_artifact_bytes':max(n for _,n in sizes),'paper_execution_fraction':eff['paper_to_execution_fraction'],'automatic_promotions':0,'whole_bindings_closed':0}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
files=[pin(x)for x in sorted(D.iterdir())if x.is_file()and x.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory410AnalyticSeal-v1','files':files,'file_count':len(files),'automatic_promotions':0,'root_adoption_required':True},indent=2)+'\n')
print(json.dumps(out))
