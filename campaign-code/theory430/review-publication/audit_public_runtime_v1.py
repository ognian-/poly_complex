"""Actual installed public CLI tests for qualifications and nested authority.

Changed configuration is the reason for these probes. Historical native searches
are not replayed as a trust ritual. Every output is written only in this lane.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse, json, subprocess, sys

ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--config',required=True);p.add_argument('--version',type=int,required=True);a=p.parse_args()
OUT=OWN/f'public-runtime-v{a.version}';OUT.mkdir(exist_ok=False)
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
cfg=json.loads((ROOT/a.config).read_text());registry=json.loads((ROOT/cfg['checked_source_services']['manifest']['path']).read_text());byid={r['id']:r for r in registry['services']}
manual=cfg['immutable_manual'];configuration=pin(a.config);manualpin=pin(manual)
front='apoly/checked_source_service_context_429.py';written='apoly/reviewed_frontier_qualified_428.py';combined='apoly/current_atlas_search_qualified_428.py'
cases=[]
def add(name,cmd,expected=0,kind='generic',service=None):cases.append(dict(name=name,command=cmd,expected_returncode=expected,kind=kind,service=service))
base=[sys.executable,'-B']
add('checked-service-discovery',base+[front,'--config',a.config,'list','--query','t430'],kind='service-list')
add('written-info',base+[written,'--config',a.config,'info'],kind='written-info')
for ident in ['t430-geometry-support','t430-root-full-plane-typed-trajectory','t430-root-original-DGR-polarized-comparison']:
    add('written-'+ident,base+[written,'--config',a.config,'query',ident,'--limit','1'],kind='written-query')
add('combined-reviewed-query',base+[combined,'--config',a.config,'query','t430-root-original-CM3-geometric-marked-H1','--reviewed-only','--limit','1'],kind='combined-query')
for name,sid,request,code in [
 ('joint-empty-bits','t430-integral-initialized-joint-machine-checked-v1',str(OWN.relative_to(ROOT)/'joint-empty-bits-request-v1.json'),0),
 ('joint-nonprobability','t430-integral-initialized-joint-machine-checked-v1',str(OWN.relative_to(ROOT)/'joint-nonprobability-request-v1.json'),0),
 ('nonprimitive-inverse','t430-full-plane-pairing-inverse-checked-v1',str(OWN.relative_to(ROOT)/'nonprimitive-inverse-request-v1.json'),0),
 ('nonprimitive-pipeline','t430-full-plane-action-pipeline-checked-v1',str(OWN.relative_to(ROOT)/'nonprimitive-pipeline-request-v1.json'),2),
 ('CM3-changed','t430-original-CM3-C15-marked-H1-checked-v1',byid['t430-original-CM3-C15-marked-H1-checked-v1']['changed']['path'],0),
 ('inherited-entropy-changed','t429-entropy-checked-v1',byid['t429-entropy-checked-v1']['changed']['path'],0),
]:add(name,base+[front,'--config',a.config,'execute',sid,'--input',request],code,'service-execute',sid)
for sid in sorted(k for k in byid if k.startswith('t430-') and k!='t430-original-CM3-C15-marked-H1-checked-v1'):
    add('registered-changed-'+sid,base+[front,'--config',a.config,'execute',sid,'--input',byid[sid]['changed']['path']],0,'service-execute',sid)

def run(case):
    request=pin(case['command'][case['command'].index('--input')+1]) if '--input' in case['command'] else None
    proc=subprocess.run(case['command'],cwd=ROOT,capture_output=True,timeout=300)
    op=OUT/(case['name']+'.json');ep=OUT/(case['name']+'-stderr.txt');op.write_bytes(proc.stdout);ep.write_bytes(proc.stderr)
    result=dict(case,returncode=proc.returncode,output=pin(op),stderr=pin(ep),request=request,checks=[])
    def ck(name,ok):result['checks'].append(dict(name=name,passed=bool(ok)))
    ck('returncode',proc.returncode==case['expected_returncode'])
    if request:ck('caller-request-unchanged',pin(request['path'])==request)
    try:j=json.loads(proc.stdout)
    except Exception as ex:ck('JSON-output',False);result['parse_error']=str(ex);return result
    ck('zero-promotions',j.get('automatic_promotions')==0)
    if case['kind']=='service-list':ck('all18-services',{r['id'] for r in j['matches']}=={r for r in byid if r.startswith('t430-')})
    elif case['kind']=='written-info':ck('4173-written-records',j['records']==4173 and len(j['current_qualified_record_ids'])==988)
    elif case['kind']=='written-query':
        ident=case['command'][-3];hit=j['matches'][0];r=hit['record'];q=r['current_receiver_qualification']
        ck('exact-record',hit['id']==ident and hit['exact_address'] is True)
        ck('current-fields',r['statement']==q['current_statement'] and r['guards']==q['current_guards'] and r['actual_receiver']==q['current_actual_receiver'] and r['remaining_operand']==q['current_remaining_operand'])
        ck('historical-fields-retained',all(k in r for k in ['historical_statement','historical_guards','historical_actual_receiver','historical_remaining_operand']))
        if 'support' in ident:ck('correct-known-conic-scope','intersection6' in r['statement'] and 'no new support' in r['statement'])
        if 'trajectory' in ident:ck('partial-not-inside-refusal','not returned by pipeline refusal' in r['statement'])
        if 'DGR' in ident:ck('DGR-source-correction-guard','W04' in r['statement'] and any('printed' in g and 'dependent' in g for g in r['guards']))
    elif case['kind']=='combined-query':
        r=j['result']['reviewed_frontier']['matches'][0]['record'];ck('CM3-marking-guard',any('tau_-T' in g for g in r['guards']) and 'current_receiver_qualification' in r)
    elif case['kind']=='service-execute':
        sid=case['service'];ctx=j['admitted_service_context'];r=byid[sid]
        ck('verbatim-admitted-guards',ctx['guards']==r['guards'])
        ck('exact-registry-context',ctx['registry']==cfg['checked_source_services']['manifest'] and ctx['admission']==cfg['checked_source_services']['admission'] and ctx['child_output_preserved'] is True)
        raw=j.get('historical_checker_output',j['output'])
        child=raw['child_output']
        if case['name'].startswith('registered-changed-') or case['name']=='CM3-changed':
            ck('registered-changed-call-checked',j['status']=='checked' and raw['status']=='checked' and child['status'] in ['PASS','constructed'])
        if case['name']=='joint-empty-bits':ck('nested-REFINE-preserved',j['status']=='checked' and raw['status']=='checked' and child['status']=='PASS' and child['result']['status']=='REFINE')
        if case['name']=='joint-nonprobability':ck('nested-REJECT-preserved',j['status']=='checked' and raw['status']=='checked' and child['status']=='PASS' and child['result']['status']=='REJECT')
        if case['name']=='nonprimitive-inverse':ck('separate-degree16-partial',child['status']=='PASS' and child['degree']=='16' and child['primitive'] is False)
        if case['name']=='nonprimitive-pipeline':ck('refusal-no-embedded-partial',j['status']=='guard-rejected' and child['status']=='REFUSED' and all(k not in child for k in ['cycle_terms','intermediate','useful_partial_construction']))
        if case['name']=='inherited-entropy-changed':ck('normalized-trace-context',any('81rho' in g and 'perturbation' in g for g in ctx['guards']))
    result['passed']=all(r['passed'] for r in result['checks']);return result

with ThreadPoolExecutor(max_workers=4) as pool: rows=list(pool.map(run,cases))
unchanged=pin(a.config)==configuration and pin(manual)==manualpin
result=dict(schema='Theory430IndependentPublicRuntimeReview-v1',status='PASS-WITH-EXPLICIT-GUARDS' if unchanged and all(r.get('passed',False) for r in rows) else 'FAIL',current_configuration=configuration,current_manual=manualpin,implementation=pin(__file__),rows=rows,checks=sum(len(r['checks']) for r in rows),new_registered_services_checked=18,configuration_and_manual_unchanged=unchanged,scope='Actual installed written/combined discovery, one changed request for each of the18 new registered services, inherited entropy trace context, and independently changed nested/partial boundary inputs. This is not a native-search replay.',automatic_promotions=0)
dest=OWN/f'public-runtime-review-v{a.version}.json';assert not dest.exists();dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status=result['status'],checks=result['checks'],failures=[dict(name=r['name'],checks=[c for c in r['checks'] if not c['passed']]) for r in rows if not r.get('passed',False)],output=pin(dest))))
