"""Changed-interface public parser controls; no inherited service execution."""
from runtime_common_v1 import *
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse, copy, subprocess, sys, time

def boolean_input(key, data):
    out=copy.deepcopy(data)
    if key=='t385-stein':out['source']['feature_count']=True;return out
    for field in out:
        if type(out[field]) is int:
            out[field]=True;return out
    for field in out:
        if field=='schema':continue
        if type(out[field]) is str and any(c.isdigit() for c in out[field]):
            out[field]=True;return out
    for field in out:
        if type(out[field]) is list and out[field]:
            out[field][0]=True;return out
    raise AssertionError(key)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);args=ap.parse_args()
    q=read(HERE/'case-freeze-v1.json'); assert q['configuration']==pin(args.config)
    reg=read(q['registry']); rows={r['id']:r for r in reg['services'] if r['id'] in GROUPS}
    dest=HERE/'boundary';dest.mkdir(exist_ok=True); jobs=[]
    for key,row in rows.items():
        p=read(next(c['input'] for c in q['cases'] if c['service']==key and c['role']=='positive'))
        controls=[('wrong-schema',dict(p,schema='WrongReceiver-v1'),'rejected'),
                  ('unknown-field',dict(p,undeclared_receiver_operand=0),'guard-rejected'),
                  ('boolean-type',boolean_input(key,p),'nested-no-certificate' if key=='t385-stein' else 'guard-rejected')]
        for label,d,want in controls:jobs.append((key,label,canonical(d),want))
        jobs.append((key,'original-byte-budget',canonical(p)+b' '*(row['max_input_bytes']+1-len(canonical(p))),'rejected'))
    key='t385-cm-solid-prefix';p=read(next(c['input'] for c in q['cases'] if c['service']==key and c['role']=='positive'))
    body=canonical(p).decode(); invalid='"schema":"WrongReceiver-v1"'
    jobs.extend([(key,'malformed-json',b'{','rejected'),
                 (key,'duplicate-invalid-then-valid',('{'+invalid+','+body[1:]).encode(),'checked'),
                 (key,'duplicate-valid-then-invalid',(body[:-1]+','+invalid+'}').encode(),'rejected'),
                 (key,'nonfinite-number',(body[:-1]+',"untrusted":NaN}').encode(),'rejected')])
    frozen=[]
    for key,label,data,want in jobs:
        path=dest/(key+'--'+label+'-input.json');assert not path.exists();path.write_bytes(data)
        frozen.append(dict(service=key,label=label,input=pin(path),expected=want))
    write(dest/'case-freeze-v1.json',dict(schema='Theory385ChangedTransportCases-v1',cases=frozen,automatic_promotions=0))
    base=[sys.executable,'apoly/checked_source_service.py','--config',args.config]
    def execute(case):
        key,label,want=case['service'],case['label'],case['expected'];cmd=base+['execute',key,'--input',case['input']['path']]
        started=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=rows[key]['timeout_seconds']+30)
        out=dest/(key+'--'+label+'-stdout.json');err=dest/(key+'--'+label+'-stderr.txt');out.write_text(p.stdout);err.write_text(p.stderr)
        value=json.loads(p.stdout or p.stderr);status=value['status']
        if want=='nested-no-certificate':
            assert status=='checked' and p.returncode==0 and value['output']['status']=='no-certificate'
            assert value['output']['actual_planner_execution']['certificate'] is None
        elif want=='guard-rejected':
            assert p.returncode==2 and status in ('guard-rejected','rejected'),(key,label,value)
        elif want=='checked':assert p.returncode==0 and status=='checked'
        else:assert p.returncode==2 and status=='rejected',(key,label,value)
        assert value['automatic_promotions']==0
        if value.get('schema')=='CheckedSourceServiceInvocation-v1':
            assert not value['atlas_mutated'] and not value['native_source_port']
        return dict(**case,command=cmd,exit_code=p.returncode,status=status,child_status=value.get('output',{}).get('status'),
                    passed=True,stdout=pin(out),stderr=pin(err),elapsed_seconds=time.monotonic()-started)
    results=[]
    with ThreadPoolExecutor(max_workers=2) as pool:
        for future in as_completed([pool.submit(execute,c) for c in frozen]):results.append(future.result())
    results.sort(key=lambda c:(c['service'],c['label']))
    write(dest/'receipt-v1.json',dict(schema='Theory385ChangedTransportBoundary-v1',status='PASS',configuration=pin(args.config),
        cases=results,actual_public_calls=len(results),all_passed=True,automatic_promotions=0,
        limits={'byte_budget':'Original bytes including whitespace rejected before decoding',
                'duplicate_keys':'Actual public json.loads is last-key-wins; strict child duplicate-key rejection is not a public guarantee',
                'status':'A checked envelope can contain no-certificate; invalid nested source is retained as a structured rejection',
                'timeout':'Admitted finite subprocess budget inspected; no elapsed timeout simulated or claimed',
                'scope':'Only new interfaces and changed adapters; no unchanged parser depth stress or old service replay'}))
    print(json.dumps(dict(status='PASS',public_calls=len(results))))

if __name__=='__main__':main()
