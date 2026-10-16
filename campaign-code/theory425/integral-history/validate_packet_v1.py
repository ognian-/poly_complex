from pathlib import Path
import json,gzip,hashlib,importlib.util
D=Path(__file__).parent
p=D/'fill_signed22_v1.py';sp=importlib.util.spec_from_file_location('signed425',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
a=json.loads(gzip.decompress(Path('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz').read_bytes()));rows=[]
for offset in [2,5,11]:
 c=m.mul(a['d4'],[(i*(offset+2)+3)%17-8 for i in range(768)]);q=dict(schema='Theory425Signed22CycleRequest-v1',receiver='original-signed22-PBW-Moore-d3-kernel',cycle=c);r=m.evaluate(q);assert r['status']=='PASS'and m.mul(a['d4'],r['filler'])==c;rows.append(dict(offset=offset,max_filler=max(map(abs,r['filler'])),original_boundary_identity=True))
for label,change in [('wrong_receiver',lambda q:q.update(receiver='rational-donor')),('boolean',lambda q:q['cycle'].__setitem__(0,True)),('noncycle',lambda q:q['cycle'].__setitem__(0,q['cycle'][0]+1)),('extra_field',lambda q:q.update(automatic_promotion=True))]:
 q=dict(schema='Theory425Signed22CycleRequest-v1',receiver='original-signed22-PBW-Moore-d3-kernel',cycle=c.copy());change(q)
 try:m.evaluate(q);raise AssertionError('accepted hostile')
 except ValueError as ex:rows.append(dict(hostile=label,status='REJECT',reason=str(ex)))
(D/'signed22-callable-tests-v2.json').write_text(json.dumps(dict(schema='Theory425Signed22LocalCallableTests-v2',rows=rows,code_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),automatic_promotions=0,native_composable=False),indent=2)+'\n')
records=json.loads((D/'proposed-records-v1.json').read_text())['records'];op=json.loads(Path('campaign-code/theory425/root/opening/role-integral-history-v1.json').read_text());assert[r['ordinal']for r in records]==op['ordinal_list']
assert all(not r['root_adjudicated']and r['automatic_promotions']==0 and not r['native_composable']for r in records)
checks={}
for p in D.rglob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000,(p,p.stat().st_size)
for f in ['work2-degeneracy-v1.json','signed22-filler-v1.json','signed22-lower-v1.json','q8-exterior-metric-v1.json','cable-stinespring-v1.json','building-normality-v1.json','c49-saturation-v1.json','c49-halfcycle-v1.json']:
 d=json.loads((D/f).read_text());assert d['status'].startswith('PASS');checks[f]=d['status']
sl=json.loads((D/'signed22-lower-v1.json').read_text());assert sl['integral_H1']==sl['integral_H2']==dict(free_rank=0,torsion=[])
w=json.loads((D/'work2-degeneracy-v1.json').read_text());assert len(w['all_sector_duals'])==81 and len(w['all80_secondary_gaps'])==80
cov=json.loads((D/'coverage-validation-v1.json').read_text());assert cov['mandatory_literal_rows']==len(op['literal_bindings']['mandatory_literal_binding_indices']);assert cov['mandatory_discovery_consumer_count']==len(op['discovery_consumers'])
out=dict(schema='Theory425IntegralPacketValidation-v1',status='PASS-LOCAL-MATH-AND-OWN-COVERAGE',checks=checks,callable_cases=len(rows),record_count=len(records),mandatory_literal_rows=cov['mandatory_literal_rows'],mandatory_discovery_consumers=cov['mandatory_discovery_consumer_count'],root_final_current_record_join_required=cov['root_final_current_record_join_required'],all_files_under_100MB=True,automatic_promotions=0)
(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(records),'records,',len(rows),'callable cases, all local checks')
