"""Independent offline pin/address/delta audit of the frozen Theory369 v5 library.
No Source owner, native checker, public mutation, or mathematical promotion.
"""
from pathlib import Path
from hashlib import sha256
import gzip,json,re,subprocess
from collections import Counter
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent

def canonical(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
CACHE={}
def load(p):
 if p not in CACHE:
  b=(ROOT/p).read_bytes()
  CACHE[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return CACHE[p]
def pin(p):
 b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':sha256(b).hexdigest()}
errors=[];checks=[];pins={}
def check(ok,label,**detail):
 checks.append(dict(check=label,status='PASS' if ok else 'FAIL',**detail))
 if not ok:errors.append(label)
def visit(v):
 if isinstance(v,dict):
  if 'path' in v and 'sha256' in v and 'bytes' in v:
   p=v['path'];key=(p,v['sha256'],v['bytes'])
   if key not in pins:
    f=(ROOT/p).resolve(); contained=not Path(p).is_absolute() and f.is_relative_to(ROOT) and f.is_file()
    ok=contained and len(f.read_bytes())==v['bytes'] and sha256(f.read_bytes()).hexdigest()==v['sha256']
    pins[key]=ok
    if not ok:errors.append('evidence pin '+p)
  for x in v.values():visit(x)
 elif isinstance(v,list):
  for x in v:visit(x)

manifestpath='atlas-deltas/theory369/reviewed-frontier-manifest-v3.json'
manifest=load(manifestpath);visit(manifest)
prior_manifest=load('atlas-deltas/theory369/reviewed-frontier-manifest-v2.json')
check(manifest['libraries'][:2]==prior_manifest['libraries'],'cumulative libraries preserve45plus16 exact pins')
visit(prior_manifest)
prior_audit=load('campaign-code/theory369/review/closure-integrity/frozen-publication-integrity-v1.json')
check(prior_audit['status']=='BOUNDED-PASS-WITH-ONE-PENDING-SEARCH-QUALIFICATION','prior v4audit retained as historical observation')
visit(prior_audit['evidence'])
records=[]
for lib in manifest['libraries']:
 admission=load(lib['admission']['path']);rows=load(lib['records']['path'])['records'];visit(admission);visit(rows)
 decisions={x['id']:x for x in admission['decisions']}
 check(len(rows)==len(decisions) and set(decisions)=={x['id'] for x in rows},'admission exact address set '+lib['records']['path'])
 check(all(sha256(canonical(x)).hexdigest()==decisions[x['id']]['record_sha256'] for x in rows),'admission canonical record hashes '+lib['records']['path'])
 check(admission['automatic_promotions']==0 and admission['adjudicated_by']=='root' and admission['status']=='ADMITTED-SCOPED-WITH-GUARDS','root only admission '+lib['records']['path'])
 records+=rows
byid={x['id']:x for x in records}
check(len(records)==62 and len(byid)==62,'62 distinct cumulative addresses')
check(Counter(x['record_kind'] for x in records)=={'scoped-result':44,'pending-question':18},'44 scoped and 18 pending classifications',actual=dict(Counter(x['record_kind'] for x in records)))
check(all(x['automatic_promotions']==0 and x['semantic_executable'] is False and x['full_parent_closed'] is False and x['native_ports']==0 and x['native_input_inferred'] is False and x['formal_verification_claimed'] is False and x['receiver_scope_binding'] is False for x in records),'all62 zero automatic/native/formal/broad closure authority')
check(all(x['guards'] and x['remaining_operand'] and x['original_completion_tests_pending'] for x in records),'all62 explicit guards missing operand and inherited tests pending')
old=['atlas-deltas/theory369/reviewed-records-v1.json','atlas-deltas/theory369/reviewed-frontier-manifest-v1.json','campaign-code/theory369/root/scoped-math-admission-v1.json']
for p in old:
 before=subprocess.check_output(['git','show','9065affed18ce4227d07c3df213b3801428f8e52:'+p],cwd=ROOT)
 check(before==(ROOT/p).read_bytes(),'committed initial45 bytes unchanged '+p)

# Independently reconstruct all literal rankings from returned frozen rows.
def ranked(q):
 terms=set(re.findall('[a-z0-9]+',q.casefold()));out=[]
 for row in records:
  exact=q in [row['id'],*row['parents']]; words=set(re.findall('[a-z0-9]+',canonical(row).decode().casefold()));overlap=sorted(terms & words)
  if exact or overlap:out.append((-(1000*exact+len(overlap)),row['id']))
 return [ident for _,ident in sorted(out)]
recpath='campaign-code/theory369/root/installed-qualification-v5/receipt.json';receipt=load(recpath);visit(receipt)
queries=load(receipt['all62_exact_address_execution']['path'])
check(len(queries)==62 and {x['query'] for x in queries}==set(byid),'every admitted address actually present once in62 output')
for q in queries:
 ident=q['query'];m=q['matches'][0]
 check(m['id']==ident and m['exact_address'] and m['record']==byid[ident] and q['full_eligible_order']==ranked(ident),'frozen exact query row and ranking '+ident)
 check(q['Source_instances']==0 and q['native_checker_calls']==0 and q['automatic_promotions']==0 and q['atlas_mutations']==0,'frozen query authority '+ident)
parents=load(receipt['all63_parent_address_execution']['path'])
scope=load('campaign-code/theory369/execution-scope-v1.json')
parent_ids={x['commitment_id'] for x in scope['questions']}
check(len(parents)==63 and {x['parent'] for x in parents}==parent_ids,'all63 original parent addresses probed exactly once')
for q in parents:
 expected=sorted(x['id'] for x in records if q['parent'] in x['parents'])
 check(q['declared_record_ids']==expected and q['full_eligible_order']==ranked(q['parent']) and q['local_result_closes_broad_parent'] is False,'declared parent references and full order '+q['parent'])
check(all(len(x['declared_record_ids'])<=16 for x in parents),'current dataset never takes latent >16 display branch')
check(len(receipt['actual_recipes'])==11 and all(x['status']=='PASS' for x in receipt['actual_recipes']),'11 installed CLI receipt status and pins')
for item in receipt['actual_recipes']:
 result=load(item['output']['path'])['result']['reviewed_frontier']
 check(result.get('records',result.get('library_records'))==62,'CLI cumulative62 '+item['output']['path'])
 if item['args'][0]=='query':check(result['matches'][0]['record']==byid[item['args'][1]],'CLI exact admitted row '+item['args'][1])
check((ROOT/'search-current.json').read_bytes()==(ROOT/'theory369-search-current-v5.json').read_bytes(),'current config exact frozenv5')
check((ROOT/'search-manual.md').read_bytes()==(ROOT/'theory369-search-manual-v5.md').read_bytes(),'current manual exact frozenv5')
cfg=load('theory369-search-current-v5.json');visit(cfg)
check(cfg['reviewed_frontier']['manifest']==pin(manifestpath),'v5 points exact cumulative reviewed manifest')
check(cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439 and cfg['runtime_revision']['new_native_rules']==0 and cfg['runtime_revision']['new_native_interfaces']==0,'frozen Source427rules439interfaces unchanged')

# Check appended physical delta shape without rebuilding the inherited large Source index.
pub=load('theory369-scoped-math-publication-v3.json');visit(pub)
atlas=load(pub['atlas']['path']);grammar=load(pub['grammar']['path'])
parent_atlas=load(atlas['parent_manifest']);parent_grammar=load(grammar['parent_manifest'])
check(sha256((ROOT/atlas['parent_manifest']).read_bytes()).hexdigest()==atlas['parent_manifest_sha256'] and parent_atlas['target_semantic_digest']==atlas['parent_semantic_digest'],'supplement atlas exact parent manifest chain')
check(sha256((ROOT/grammar['parent_manifest']).read_bytes()).hexdigest()==grammar['parent_manifest_sha256'] and parent_grammar['target_digest']==grammar['parent_target_digest'],'supplement grammar exact parent manifest chain')
for k,ref in atlas['deltas'].items():
 raw=(ROOT/ref['path']).read_bytes();rows=[json.loads(s) for s in raw.splitlines()]
 check(sha256(raw).hexdigest()==ref['file_sha256'] and len(rows)==ref['record_count']==atlas['collections'][k]['delta_length'],'atlas append bytes and length '+k)
 check([r['ordinal'] for r in rows]==list(range(atlas['collections'][k]['parent_length'],atlas['collections'][k]['target_length'])),'atlas contiguous append ordinals '+k)
 if k=='nodes':
  check({r['payload']['id'] for r in rows}=={r['id'] for r in records[61:]},'supplement physical nodes all1admitted exactly')
  check(all(r['payload']['semantic_executable'] is False and r['payload']['native_ports']==0 and r['payload']['executor'] is None for r in rows),'supplement nodes have no native executor')
raw=(ROOT/grammar['delta_path']).read_bytes();grows=[json.loads(s) for s in raw.splitlines()]
check(sha256(raw).hexdigest()==grammar['delta_sha256'] and len(grows)==grammar['delta_length']==1 and grammar['target_length']==46013,'1written grammar append hashes and count')
check(all(r['payload']['semantic_executable'] is False and r['payload']['native_binding'] is None and r['payload']['automatic_promotions']==0 for r in grows),'all written rules nonnative')
check({r['payload']['receiver_record_id'] for r in grows}=={r['id'] for r in records[61:] if r['record_kind']=='scoped-result'},'grammar supports the1scoped and no pending questions')

backlog=load('theory369-discovery-backlog-v3.json');visit(backlog)
prior=load('theory369-discovery-backlog-v2.json')
check(backlog['new_facets'][:61]==prior['new_facets'] and {r['facet_id'] for r in backlog['new_facets']}==set(byid),'backlog retains prior45 and all62 current questions')
check(sum(len(r['parents']) for r in backlog['new_facets'])==194,'all194new record-parent commitments represented')

# Check complete original bindings independently of authors self-counts.
inv=load('campaign-code/theory369/root/operative-inventory-v1.json')
original={(r['commitment_id'],r['facet_id']):r for r in inv['incidences']}
a=load('campaign-code/theory369/analytic/coverage-addendum/individual-coverage-feedback-v1.json')
i=load('campaign-code/theory369/integral-history/coverage-addendum/operative-parent-facet-feedback-v1.json')
g=load('campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json')
actual=[]
for r in a['operative_parent_facet_feedback']:
 key=(r['commitment_id'],r['facet_id']); actual.append(key)
 check(r['full_inherited_binding']==original[key],'analytic full exact inherited binding '+str(key))
for r in i['records']:
 key=(r['parent'],r['facet_id']);actual.append(key)
 check(r['full_original_operative_incidence']==original[key],'integral full exact inherited binding '+str(key))
for f in g['facets']:
 for r in f['bindings']:
  key=(r['commitment_id'],f['facet_id']);actual.append(key)
  # Geometry stores lossless raw guards separately; semantic parsed view is qualified.
  o=original[key]
  check(r['operative_canonical_sha256']==sha256(canonical(o)).hexdigest(),'geometry canonical original binding '+str(key))
  expected_guard=o['guards']
  if isinstance(expected_guard,str):
   try:expected_guard=json.loads(expected_guard)
   except (ValueError,TypeError):pass
  check(r['exact_full_operative_guard']==expected_guard,'geometry exact guards '+str(key))
  check(r['exact_full_operative_remaining_operand']==o['remaining_operand'],'geometry exact remaining_operand '+str(key))
check(len(actual)==1035 and len(set(actual))==1035 and set(actual)==set(original),'complete1035original distinct pair coverage no missing or extra')
check(len({p for p,f in actual})==63 and len({f for p,f in actual})==228,'all63parents228facets represented')
check(sum([len(a['individual_facets']),len(g['facets']),len(load('campaign-code/theory369/integral-history/coverage-addendum/individual-facet-feedback-v1.json')['records'])])==319,'319authored individual rows with legitimate crosslane reuse')
continuity=load('campaign-code/theory369/review/continuity/advisory-v1.json');visit(continuity)
check(continuity['all46_original_source_actions_preserved_and_pending'] and continuity['no_missing_extra_or_duplicate_pairs'] and len(continuity['qualifications'])==3,'independent continuity retains46source actions and three corrections')

def pointer(v,addr):
 for token in addr.lstrip('/').split('/') if addr else []:
  token=token.replace('~1','/').replace('~0','~')
  v=v[int(token)] if isinstance(v,list) else v[token]
 return v
coverage_path='campaign-code/theory369/root/complete-receiver-coverage-v1.json'
coverage=load(coverage_path);visit(coverage)
check(coverage['adjudicated_by']=='root' and coverage['broad_parent_closures']==0 and coverage['all_original_completion_tests_pending'] and coverage['automatic_promotions']==0,'rootcoverage preserves alloriginal targets pending')
rootkeys=[]
for row in coverage['rows']:
 key=(row['commitment_id'],row['facet_id']);rootkeys.append(key)
 o=pointer(inv,row['original_binding_pointer'])
 check((o['commitment_id'],o['facet_id'])==key,'rootcoverage exact original pointer '+str(key))
 ref=row['actual_feedback'];actualdoc=load(ref['manifest']['path']);actualrow=pointer(actualdoc,ref['json_pointer'])
 check(actualrow.get('commitment_id',actualrow.get('parent'))==key[0],'rootcoverage exact actual feedback parent '+str(key))
 if 'facet_id' in actualrow:check(actualrow['facet_id']==key[1],'rootcoverage exact actual feedback facet '+str(key))
 else:
  # Geometry binding pointer points into its unique individual facet packet.
  parent_addr='/'.join(ref['json_pointer'].split('/')[:-2])
  check(pointer(actualdoc,parent_addr)['facet_id']==key[1],'rootcoverage exact geometry enclosing facet '+str(key))
 check(row['next_probe'] and row['receiver_local_result'] and row['full_parent_closed'] is False and row['native_execution_inferred'] is False and row['automatic_promotions']==0,'rootcoverage guarded substantive pointer '+str(key))
check(len(rootkeys)==1035 and len(set(rootkeys))==1035 and set(rootkeys)==set(original),'rootcoverage exact1035 no missing or extra')
check(coverage['admitted_records_manifest']==pin(manifestpath),'rootcoverage pin exact62library')
works=load('evidence/Theory369-campaign-checkpoint-manifest-v1.json');visit(works)
for ref in works['works']:
 value=load(ref['evidence']['path']);visit(value)
 check(value['complete_coverage']==pin(coverage_path) and value['automatic_promotions']==0 and value['full_parent_closed'] is False and value['native_execution_added'] is False,'work phase exact coverage and authority '+str(value['work_id']))
check(len(works['works'])==6,'six finegrain recovery work records')
qualid='t369-horizontal-divisor-versus-vertical-specialization-qualification'
qual=byid[qualid]
check(qual['parents']==['prismatic-filtered-native-receiver','t356-source-filtration'] and qual['record_kind']=='scoped-result','appended correction binds both existing parents')
check('generic vertical (3) cokernel0' in qual['statement'] and 'x=y=3 specialization' in qual['statement'] and 'Smith factors3,3^4' in qual['statement'],'appended exact displayed specialization correction')
check('t369-nonsplit-finite-filtered-minor-specialization' in qual['root_qualification'],'explicit old record correction address')
report=dict(schema='Theory369IndependentFrozenPublicationIntegrity-v2',status='BOUNDED-PASS' if not errors else 'FAIL',counts=dict(records=62,scoped=44,pending=18,all_original_parents=63,original_pairs=1035,original_facets=228,new_bindings=194,evidence_pin_checks=len(pins),checks=len(checks)),checks=checks,errors=errors,previous_audit=pin('campaign-code/theory369/review/closure-integrity/frozen-publication-integrity-v1.json'),previous_pending_qualification_integrated=True,qualifying_record_id=qualid,scope_of_audit='Offline exact admission, byte/pin preservation, record guards, documented authority and actual frozen output verification. Root completecoverage and six phase evidence pointers checked. Not a proof of all mathematics or final scope/ledger/official closure.',final_successor_reviewed=False,official_closure_invoked=False,heavy_Source_replayed=False,native_checker_calls=0,Source_instances=0,automatic_promotions=0,evidence=[pin(p) for p in [manifestpath,recpath,'theory369-scoped-math-publication-v3.json','theory369-search-current-v5.json','theory369-search-manual-v5.md',coverage_path,'campaign-code/theory369/review/continuity/advisory-v1.json','evidence/Theory369-campaign-checkpoint-manifest-v1.json']])
(OUT/'frozen-publication-integrity-v2.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','counts','errors']},indent=2))
