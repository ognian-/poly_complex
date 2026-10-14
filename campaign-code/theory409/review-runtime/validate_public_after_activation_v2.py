"""Version2 accepts only the exact root-decided authority annotation after409 activation; no publication or admission here."""
from pathlib import Path
from hashlib import sha256
import argparse,json,gzip,subprocess,time,re,shlex
from verify_published_contracts_v1 import verified_publication_contracts
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads(Path(p).read_bytes())
def main():
 a=argparse.ArgumentParser();a.add_argument('--config',default='search-current.json');a.add_argument('--manual',default='search-manual.md');a.add_argument('--output-directory',default=str(D/'public-validation'));args=a.parse_args();dest=Path(args.output_directory);dest.mkdir(parents=True,exist_ok=True)
 conf=read(ROOT/args.config);registry=read(ROOT/conf['checked_source_services']['manifest']['path']);old=read(ROOT/'atlas-deltas/theory408/checked-source-services-v1.json');proposal=read(D/'candidate-service-contract-proposals-v1.json');contractcheck=verified_publication_contracts(ROOT,registry,old,proposal)
 rows=[];seen=set()
 def run(label,cmd,expected=0,timeout=300):
  key=tuple(cmd)
  if key in seen:return
  seen.add(key);start=time.monotonic();proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=timeout);elapsed=time.monotonic()-start
  out=dest/(label+'-stdout.json.gz');err=dest/(label+'-stderr.txt.gz');out.write_bytes(gzip.compress(proc.stdout,mtime=0));err.write_bytes(gzip.compress(proc.stderr,mtime=0))
  value=json.loads(proc.stdout)if proc.stdout.strip()else None;assert proc.returncode==expected,(label,proc.returncode,proc.stderr.decode()[:400]);r=dict(label=label,command=cmd,expected_exit_code=expected,exit_code=proc.returncode,wall_seconds=elapsed,stdout=pin(out),stderr=pin(err),passed=True)
  if 'query'in cmd and any(x.startswith('t409-')for x in cmd):
   requested=cmd[cmd.index('query')+1]
   def ids(x):
    if isinstance(x,dict):
     yield x.get('id');
     for v in x.values():yield from ids(v)
    elif isinstance(x,list):
     for v in x:yield from ids(v)
   assert requested in set(ids(value)),('Exact current record absent',requested)
  if 'execute'in cmd:assert value['native_source_port']is False and value['automatic_promotions']==0 and value['status']==('checked'if expected==0 else'guard-rejected');r['nested_status']=value.get('output',{}).get('status')
  rows.append(r);return r,value
 launch='./campaign-code/theory361/run-python.sh';front='apoly/current_atlas_search_389.py';base=[launch,front,'--config',args.config]
 run('current-info',base+['info'])
 for i,sid in enumerate(['t409-discussion-source-execution-and-retrieval','t409-inverse-conic-integral-product-equations','t409-integral-history-40','t409-integral-history-75']):run('exact-current-'+str(i),base+['query',sid,'--reviewed-only','--limit','1'])
 for family,service in zip(['integral40','mellin','allpair','conditional'],proposal['services']):
  for kind in ['positive','changed','hostile']:
   run(family+'-'+kind,['python3','-B','apoly/checked_source_service_qualified.py','--config',args.config,'execute',service['id'],'--input',str((D/'inputs'/(family+'-'+kind+'.json')).relative_to(ROOT))],2 if kind=='hostile'else 0,service['timeout_seconds']+60)
 native=[]
 for kind,old_name in [('positive','native-positive'),('changed','native-changed'),('partial','native-partial'),('hostile','native-hostile-source-sort')]:
  source=read(ROOT/'campaign-code/theory408/review-runtime/native/outputs'/(old_name+'-receipt-v1.json'));cmd=source['command'];cmd[cmd.index('--config')+1]=args.config;cmd[cmd.index('--reviewer')+1]='Theory409-postactivation-native-routing'
  receipt,value=run('native-'+kind,cmd,source['exit_code'],120)
  native.append(dict(receipt,case_class=kind,returncode=receipt['exit_code'],output=receipt['stdout'],scope='Postactivation routing check against changed current configuration; unchanged mathematical construction is not new research credit.'))
 # Concrete current query/service recipes printed in the activated manual are checked literally.
 manual=(ROOT/args.manual).read_text();recipe_log=[]
 for block in re.findall(r'```(?:bash|sh)?\n(.*?)```',manual,re.S):
  for line in block.splitlines():
   line=line.strip()
   if not line or line.startswith('#'):continue
   try:cmd=shlex.split(line)
   except ValueError:recipe_log.append(dict(recipe=line,status='multiline-or-template'));continue
   allowed=bool(cmd and ('current_atlas_search_389.py'in line and any(' '+w in line for w in['query','info','interfaces'])or'checked_source_service_qualified.py'in line and(' list'in line or' execute t409-'in line)))
   if not allowed:recipe_log.append(dict(recipe=line,status='outside-changed409-runtime-scope'));continue
   if any(x in line for x in ['PATH.json','SIBLING_DIRECTORY','COMMAND','\\']):recipe_log.append(dict(recipe=line,status='template-needs-explicit-input'));continue
   if any(token in cmd for token in [';','&&','|','>','<']):raise ValueError('nonliteral shell recipe needs explicit review')
   run('manual-'+str(len(recipe_log)),cmd);recipe_log.append(dict(recipe=line,status='executed-or-identical-command-already-executed'))
 output=dict(schema='Theory409PostactivationPublicRuntimeValidation-v1',status='PASS',automatic_promotions=0,configuration=pin(ROOT/args.config),manual=pin(ROOT/args.manual),registry=pin(ROOT/conf['checked_source_services']['manifest']['path']),inherited237_exact_prefix=True,new_services=4,public_contract_adoption=contractcheck,commands=rows,manual_recipes=recipe_log,native_invocations=native,native_entrypoint=conf['entrypoint'],current_configuration=pin(ROOT/args.config),current_manual=pin(ROOT/args.manual),current_entrypoint_rule_union=conf['native_composition_extension']['current_entrypoint_rule_union'],current_entrypoint_interface_union=conf['native_composition_extension']['current_entrypoint_interface_union'],scope='Actual activated409 exact-current queries and four public services positive/changed/hostile. Optional prior native/template/corpus recipes are classified explicitly, not silently claimed executed.',native_ports_added=0)
 (dest/'validation-v1.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n');print('PASS public409',len(rows),'actual commands')
if __name__=='__main__':main()
