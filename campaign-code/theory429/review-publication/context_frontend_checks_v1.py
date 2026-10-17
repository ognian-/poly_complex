"""Bounded independent check of the additive service-context frontend."""
from pathlib import Path
from hashlib import sha256
import concurrent.futures, copy, json, subprocess, sys

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
OUT=OWN/'context-probes-v1'
OUT.mkdir(exist_ok=True)

def pin(p):
    p=ROOT/p if isinstance(p,str)else p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())

def load(p):return json.loads((ROOT/p).read_bytes())

def write(name,value):
    p=OUT/name;b=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode()
    assert not p.exists()or p.read_bytes()==b
    p.write_bytes(b);return str(p.relative_to(ROOT))

config='theory429-search-current-v2.json'
front='apoly/checked_source_service_context_429.py'
duplicate=OUT/'duplicate.json';duplicate.write_text('{"schema":0,"schema":1}')
nonfinite=OUT/'nonfinite.json';nonfinite.write_text('{"schema":NaN}')
cfg=load(config);bad=copy.deepcopy(cfg);bad['checked_source_services']['context_frontend_dependencies'][1]['sha256']='0'*64
bad_pin=write('wrong-core-pin-config.json',bad)
bad=copy.deepcopy(cfg);bad['checked_source_services']['admitted_context_in_execute']=False
bad_context=write('context-disabled-config.json',bad)
bad=copy.deepcopy(cfg);bad['checked_source_services']['context_frontend_dependencies'].reverse()
bad_order=write('wrong-helper-order-config.json',bad)

entropy='t429-entropy-checked-v1'
integral='t429-integral-q8-integral-section-checked-v1'
original='campaign-code/theory429/analytic/entropy-public-original-request-v1.json'
changed='campaign-code/theory429/analytic/entropy-public-changed-request-v1.json'
cases=[
 ('entropy-positive',config,['execute',entropy,'--input',original],0),
 ('entropy-changed',config,['execute',entropy,'--input',changed],0),
 ('unaffected-pi5',config,['execute','t429-integral-original-pi5-action-checked-v1','--input','campaign-code/theory429/integral-history/requests/pi5-changed.json'],0),
 ('cross-operation',config,['execute',integral,'--input','campaign-code/theory429/integral-history/requests/boundary-valid.json'],2),
 ('duplicate-input',config,['execute',entropy,'--input',str(duplicate.relative_to(ROOT))],2),
 ('nonfinite-input',config,['execute',entropy,'--input',str(nonfinite.relative_to(ROOT))],2),
 ('unknown-service',config,['execute','t429-no-such-service','--input',original],2),
 ('entropy-discovery',config,['list','--query',entropy],0),
 ('wrong-core-pin',bad_pin,['execute',entropy,'--input',original],2),
 ('context-not-enabled',bad_context,['execute',entropy,'--input',original],2),
 ('wrong-helper-order',bad_order,['execute',entropy,'--input',original],2),
]
registry=load(cfg['checked_source_services']['manifest']['path'])
rows={r['id']:r for r in registry['services']}

def run(case):
    name,conf,args,expected=case
    command=[sys.executable,'-B',front,'--config',conf,*args]
    p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=300)
    stdout=OUT/(name+'-stdout.json');stderr=OUT/(name+'-stderr.txt')
    stdout.write_text(p.stdout);stderr.write_text(p.stderr)
    assert p.returncode==expected,(name,p.returncode,p.stderr)
    body=json.loads(p.stdout or p.stderr)
    if name in ['entropy-positive','entropy-changed','unaffected-pi5','cross-operation']:
        ident=args[1];context=body['admitted_service_context'];row=rows[ident]
        assert context['guards']==row['guards']and context['evidence']==row['evidence']
        assert context['registry']==cfg['checked_source_services']['manifest']
        assert context['admission']==cfg['checked_source_services']['admission']
        assert context['service_record_sha256']==sha256(json.dumps(row,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()
        assert context['child_output_preserved']is True and context['automatic_promotions']==0
        assert body['status']==('guard-rejected'if name=='cross-operation'else'checked')
        if name.startswith('entropy-'):
            assert any('ordinary trace rho' in g and '81rho' in g for g in context['guards'])
            assert not any('PF versus Hilbert' in g for g in context['guards'])
    if name=='entropy-discovery':
        assert len(body['matches'])==1 and body['matches'][0]['id']==entropy
    if expected==2:assert body['status']in ['rejected','guard-rejected']
    receipt=dict(case=name,command=command,returncode=p.returncode,status=body.get('status'),stdout=pin(stdout),stderr=pin(stderr),pass_check=True,automatic_promotions=0)
    write(name+'-invocation.json',receipt)
    print(name,'PASS',flush=True)
    return receipt

with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
    results=list(ex.map(run,cases))

comparisons=[]
for name,previous in [
 ('entropy-positive','campaign-code/theory429/public-execution/services-v1/commands/t429-entropy-checked-v1-positive.stdout.json'),
 ('entropy-changed','campaign-code/theory429/review-publication/public-probes-v1/entropy-changed-stdout.json'),
 ('cross-operation','campaign-code/theory429/review-publication/public-probes-v1/cross-operation-stdout.json')]:
    current=json.loads((OUT/(name+'-stdout.json')).read_bytes());old=load(previous)
    slim={k:v for k,v in current.items()if k not in ['admitted_service_context','configuration']}
    oldslim={k:v for k,v in old.items()if k!='configuration'}
    assert slim==oldslim,name
    comparisons.append(dict(case=name,previous=pin(previous),entire_previous_execution_result_preserved_except_configuration=True))

base=load('theory429-search-current-v1.json')
allowed={'checked_source_services','current_documentation_ancestry','documentation_change','documentation_revision','immutable_configuration','immutable_manual','manual','policy_bound_native_search','previous_documentation_configuration'}
assert {k for k in set(base)|set(cfg)if base.get(k)!=cfg.get(k)}==allowed
before=copy.deepcopy(base['checked_source_services']);after=copy.deepcopy(cfg['checked_source_services'])
for k in ['dispatcher','entrypoint','context_frontend_dependencies','admitted_context_in_execute']:before.pop(k,None);after.pop(k,None)
assert before==after
for k in ['current_written_atlas','current_written_grammar','current_written_coordinates','data','runtime_revision','entrypoint','reviewed_frontier']:
    assert cfg[k]==base[k]
report=dict(schema='Theory429ContextFrontendIndependentValidation-v1',status='PASS',implementation=pin(front),configuration=pin(config),manual=pin('theory429-search-manual-v2.md'),candidate=pin('campaign-code/theory429/root/context-frontend-candidate-v1.json'),actual_cli_checks=len(results),checks=results,previous_output_equivalence=comparisons,metadata_only_configuration_change=True,unchanged_mathematics_and_registry=True,raw_child_results_preserved=True,automatic_promotions=0,root_adjudicated=False,does_not_activate_aliases=True)
print(json.dumps(dict(report=pin(write('validation-v1.json',report))),indent=2))
