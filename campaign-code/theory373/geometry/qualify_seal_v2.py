"""Append-only correction for final stdout log pin, preserving initial seal."""
import pathlib,json,hashlib,datetime,gzip
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
s=json.loads((P/'seal-v1.json').read_bytes());bad=[]
for r in s['artifacts']:
 if pin(r['path'])!=r:bad.append(r['path'])
assert bad==[str(P.resolve()/'seal-run-v1.log')],bad
qualification=save('seal-stdout-pin-qualification-v2.json',dict(schema='Theory373GeometrySealStdoutPinQualification-v2',old_seal=pin(P/'seal-v1.json'),old_advisory=pin(P/'advisory-v1.json'),changed_stdout=pin(P/'seal-run-v1.log'),reason='Initial seal included currentlyemptystdout file before finalprint appended292bytes. It is an executionlog only; all mathematical/source/receiver evidencepins match. Preserve initialseal as historical engineeringfailure and consume v2.',mathematics_changed=False,automatic_promotions=0))
a=json.loads((P/'advisory-v1.json').read_bytes());a['schema']='Theory373GeometrySealedAdvisory-v2';a['time_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();a['supersedes_engineering_seal']=qualification;a['all_physical_artifacts']=[pin(p)for p in sorted(P.rglob('*'))if p.is_file()and'__pycache__'not in p.parts];ad=save('advisory-v2.json',a);se=save('seal-v2.json',dict(schema='Theory373GeometryFinalAdvisorySeal-v2',sealed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),advisory=ad,qualification=qualification,artifacts=a['all_physical_artifacts'],automatic_promotions=0))
for r in a['all_physical_artifacts']+[ad,qualification,se]:assert pin(r['path'])==r
passes=json.loads(gzip.decompress((P/'complete-receiver-passes-v1.json.gz').read_bytes()))['passes'];actions=json.loads((P/'complete-literal-source-action-passes-v1.json').read_bytes())['rows'];assert len(passes)==496 and len(actions)==12;assert [r['binding_index']for r in passes]==list(range(496));assert [r['source_action_index']for r in actions]==list(range(12));assert all(len(r['source_proposals'])==4 and all(s['fresh_primary_read_indices']or s['explicit_unavailable_indices']for s in r['source_proposals'])for r in passes);assert all(not r['local_or_broad_parent_closed']for r in passes);assert all(p['bytes']<100000000 for p in a['all_physical_artifacts'])
save('post-seal-verification-v2.json',dict(schema='Theory373GeometryPostSealVerification-v2',status='PASS',seal=se,advisory=ad,pins_checked=len(a['all_physical_artifacts'])+3,bindings=496,actions=12,every_selected_source_primary_read_or_unavailable=True,all_original_broad_parents_pending=True,maximum_bytes=max(p['bytes']for p in a['all_physical_artifacts']),automatic_promotions=0))
print(json.dumps(dict(status='PASS',seal=se,advisory=ad)))
