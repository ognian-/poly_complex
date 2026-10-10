"""Read-only validation of targeted v6 documentation and its actual recipe receipts."""
from pathlib import Path
from hashlib import sha256
import json,gzip,shlex
R=Path(__file__).resolve().parents[4];O=Path(__file__).resolve().parent
errors=[];checks=[];pins={}
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def load(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def check(ok,label):
 checks.append(dict(check=label,status='PASS' if ok else 'FAIL'))
 if not ok:errors.append(label)
def verify(ref):
 if 'manifest' in ref:ref=ref['manifest']
 p=ref['path']; k=(p,ref['sha256'],ref['bytes'])
 if k not in pins:
  pins[k]=pin(p)=={f:ref[f] for f in ('path','bytes','sha256')}
  if not pins[k]:errors.append('Bad content pin '+p)
v5=load('theory369-search-current-v5.json');v6=load('theory369-search-current-v6.json')
changed={k for k in set(v5)|set(v6) if v5.get(k)!=v6.get(k)}
check(changed=={'documentation_revision','immutable_manual','immutable_configuration','documentation_command_qualification','manual'},'only targeted documentation configuration fields changed')
check(v5['reviewed_frontier']==v6['reviewed_frontier'] and v5['data']==v6['data'] and v5['runtime_revision']==v6['runtime_revision'],'reviewed62/Source/native interfaces remain identical')
verify(v6['documentation_command_qualification'])
check((R/'search-current.json').read_bytes()==(R/'theory369-search-current-v6.json').read_bytes(),'maintained current config equals frozenv6')
check((R/'search-manual.md').read_bytes()==(R/'theory369-search-manual-v6.md').read_bytes(),'maintained manual equals frozenv6')
manual=(R/'theory369-search-manual-v6.md').read_text()
commands=[shlex.split(l) for l in manual.splitlines() if l.startswith('./')]
check(len(commands)==12 and all(a[0]=='./campaign-code/theory361/run-python.sh' and (R/a[0]).is_file() for a in commands),'all12literal recipe wrappers exist and are361')
check('theory362/run-python.sh' not in manual,'no nonexistent362wrapper remains')
check('62 Theory369 records: 44 scoped' in manual,'literal current62/44/18count restored without broad string replacement')
receiptpath='campaign-code/theory369/root/installed-manual-v6/receipt.json';receipt=load(receiptpath)
verify(receipt['manual']);verify(receipt['configuration']);verify(receipt['correction'])
check(receipt['literal_recipe_count']==12 and receipt['actual_cheap_recipes']==11 and receipt['retained_heavy_observations']==1 and receipt['status']=='PASS','actual11cheap plus1qualified inherited heavy observation')
check([x['args'] for x in receipt['recipes']]==commands,'all literal current manual commands exactly matched by receipts')
manifest=load(v6['reviewed_frontier']['manifest']['path']);verify(v6['reviewed_frontier']['manifest'])
records={r['id']:r for lib in manifest['libraries'] for r in load(lib['records']['path'])['records']}
for i,item in enumerate(receipt['recipes']):
 if item['status']=='PASS':
  verify(item['output']);v=load(item['output']['path']);arm=v['result']['reviewed_frontier']
  check(arm.get('records',arm.get('library_records'))==62,'actual corrected recipe62library '+str(i))
  if item['args'][2]=='query':check(arm['matches'][0]['id']==item['args'][3] and arm['matches'][0]['record']==records[item['args'][3]],'actual corrected exact admitted output '+str(i))
 else:
  check(item['status']=='RETAINED-UNCHANGED-SOURCE-OBSERVATION' and '--reviewed-only' not in item['args'],'only unchanged combined Source observation retained')
  verify(item['evidence'])
  earlier=load(item['evidence']['path'])
  # The original actual prefix361/main wrapper was byte-qualified when relocated;
  # v5 execution also pins its unchanged current bytes. No Source replay here.
  v5receipt=load('campaign-code/theory369/root/installed-qualification-v5/receipt.json')
  verify(v5receipt['operator']);verify(v5receipt['service'])
  check(receipt['unchanged_Source_data_and_operator'] and v5receipt['unchanged_Source_data_and_operator'] and not v5receipt['heavy_Source_query_replayed'],'heavy observation boundary retains actual unchanged implementation')
check(receipt['automatic_promotions']==0 and receipt['native_checker_calls']==0,'documentation repair adds no authority')
report=dict(schema='Theory369IndependentDocumentationRepairIntegrity-v1',status='BOUNDED-PASS' if not errors else 'FAIL',counts=dict(documented_commands=12,actual_cheap=11,retained_heavy=1,checks=len(checks),pins=len(pins)),checks=checks,errors=errors,resolves=pin('campaign-code/theory369/review/closure-integrity/documentation-command-qualification-v1.json'),current_configuration=pin('theory369-search-current-v6.json'),current_manual=pin('theory369-search-manual-v6.md'),actual_receipt=pin(receiptpath),mathematical_library_unchanged=True,Source_replayed=False,native_checker_calls=0,automatic_promotions=0)
(O/'documentation-repair-integrity-v1.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ('status','counts','errors')},indent=2))
