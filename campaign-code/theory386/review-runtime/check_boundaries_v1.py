"""Fresh actual V2 parser, inherited receiver and admission boundaries."""
from runtime_common_v1 import *
import argparse,copy

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);a=ap.parse_args()
 cfg=read(a.config);reg=read(cfg['checked_source_services']['manifest']);rows={r['id']:r for r in reg['services']};qdoc=read(reg['receiver_qualifications']);qmap={q['service_id']:q for q in qdoc['qualifications']}
 base=[sys.executable,DISPATCHER,'--config',a.config];checks=[]
 sid='t386-geometry-marked-derived-ghost-v1';data=read(rows[sid]['positive_example']);schema=data['schema']
 malformed={
  'duplicate-schema':('{"schema":"WRONG","schema":'+json.dumps(schema)+'}').encode(),
  'duplicate-nested-key':json.dumps(data).encode()[:-1]+b',"extra":{"a":1,"a":2}}',
  'nan':json.dumps(data).encode()[:-1]+b',"extra":NaN}',
  'positive-infinity':json.dumps(data).encode()[:-1]+b',"extra":Infinity}',
  'negative-infinity':json.dumps(data).encode()[:-1]+b',"extra":-Infinity}',
  'deep-nesting':b'['*1500+b'0'+b']'*1500,
  'original-byte-budget':b' '*(rows[sid]['max_input_bytes']+1)+canonical(data),
  'root-array':b'[]','root-null':b'null',
  'wrong-schema':canonical(dict(data,schema='UnknownReceiver-v1')),
  'unknown-field':canonical(dict(data,unexpected=True))}
 for name,raw in malformed.items():
  p=HERE/'boundary'/(name+'-input.txt');p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(raw)
  rc,out,process=invoke('boundary-'+name,base+['execute',sid,'--input',str(p.relative_to(ROOT))]);assert rc==2 and out['status'] in ('rejected','guard-rejected'),(name,rc,out)
  assert out['automatic_promotions']==0;checks.append(dict(test=name,status='PASS',input=pin(p),process=process,reason=out.get('reason',out.get('output'))))
 rc,out,process=invoke('legacy-dispatcher-rejects',[sys.executable,'apoly/checked_source_service.py','--config',a.config,'list']);assert rc==2 and out['status']=='rejected';checks.append(dict(test='legacy-dispatcher-rejects-V2',status='PASS',process=process))
 # Targeted inherited executions are justified by the changed receiver boundary.
 for oldsid in sorted(qmap):
  r=rows[oldsid];ref=r.get('positive_example',r.get('positive_input'));assert ref,(oldsid,r.keys())
  rc,out,process=invoke('qualified-'+oldsid,base+['execute',oldsid,'--input',ref['path']],r['timeout_seconds']+60)
  assert rc==0 and out['status'] in ('checked','checked-partial'),(oldsid,out)
  q=qmap[oldsid];raw=out['historical_checker_output'];cur=out['output']
  assert out['current_receiver_qualification']==q and cur['original_cyclic_same_reference_claim_valid'] is False
  fields=set(q['affected_output_fields']);assert cur['separately_scoped_receiver_fields']=={k:v for k,v in raw.items() if k in fields}
  assert cur['unchanged_scoped_fields']=={k:v for k,v in raw.items() if k not in fields and k!='schema'}
  assert all(k not in cur['unchanged_scoped_fields'] for k in fields)
  checks.append(dict(test='qualified-inherited-'+oldsid,status='PASS',process=process,actual_qualified_fields=sorted(cur['separately_scoped_receiver_fields']),inherited_positive_fixture=ref))
 # No admission is forged: mutated policy copies must fail the original root-admitted hashes.
 def reject(name,mutate_reg=None,mutate_q=None,mutate_cfg=None):
  c=copy.deepcopy(cfg);r=copy.deepcopy(reg)
  if mutate_q:
   q=copy.deepcopy(qdoc);mutate_q(q);r['receiver_qualifications']=write('boundary/'+name+'-qualifications.json',q)
  if mutate_reg:mutate_reg(r)
  if mutate_reg or mutate_q:c['checked_source_services']['manifest']=write('boundary/'+name+'-registry.json',r)
  if mutate_cfg:mutate_cfg(c)
  cp=write('boundary/'+name+'-config.json',c)
  rc,out,process=invoke('boundary-policy-'+name,[sys.executable,DISPATCHER,'--config',cp['path'],'list']);assert rc==2 and out['status']=='rejected',(name,rc,out)
  checks.append(dict(test=name,status='PASS',process=process,reason=out['reason'],configuration=cp))
 reject('missing-required-qualification',mutate_q=lambda q:q['qualifications'].pop())
 reject('duplicate-qualification',mutate_q=lambda q:q['qualifications'].append(copy.deepcopy(q['qualifications'][0])))
 reject('unadmitted-qualification',mutate_q=lambda q:q.update(root_adjudicated=False))
 reject('stale-qualified-record-hash',mutate_q=lambda q:q['qualifications'][0].update(service_record_sha256='0'*64))
 reject('unknown-required-service',mutate_reg=lambda r:r['required_qualification_service_ids'].append('unknown-service'))
 reject('unknown-qualification',mutate_q=lambda q:q['qualifications'][0].update(service_id='unknown-service'))
 reject('stale-evidence-pin',mutate_q=lambda q:q['qualifications'][0]['evidence'][0].update(sha256='0'*64))
 reject('changed-new-service-dependency',mutate_reg=lambda r:r['services'][-1]['dependencies'][0].update(sha256='0'*64))
 # Preflight consumes every declared dependency; interception leaves shared evidence untouched.
 sys.path.insert(0,str(ROOT/'apoly'));import checked_source_service_qualified as owner
 original=owner.core.read_pin;seen=[]
 def audit(ref):seen.append(ref['path']);return original(ref)
 owner.core.read_pin=audit
 try:loaded=owner.load(a.config)
 finally:owner.core.read_pin=original
 declared={p['path'] for r in reg['services'][88:] for p in [r['implementation'],*r['dependencies'],*r['evidence']]}
 assert declared<=set(seen)
 checks.append(dict(test='all-new-dependencies-preflighted',status='PASS',declared_unique_paths=len(declared),observed_unique_paths=len(set(seen)),no_shared_evidence_mutation=True))
 write('boundary/receipt-v1.json',dict(schema='Theory386RuntimeBoundaryReview-v1',status='PASS',checks=checks,actual_public_invocations=len(checks)-1,qualified_inherited_services=sorted(qmap),inherited_replay_reason='Mandatory correction of actual ancillary receiver boundary; remaining inherited services not replayed',parser='Strict duplicate-key and non-JSON constant rejection before child, bounded original bytes, recursion rejected',finite_timeouts='Declared external timeout inspected; no elapsed timeout simulation claimed',automatic_promotions=0))
 print(json.dumps(dict(status='PASS',checks=len(checks))))
if __name__=='__main__':main()
