from pathlib import Path
import json,hashlib,gzip,collections
P=Path(__file__).parent;G=P.parent/'geometry';seal=json.loads((G/'primary-seal-v1.json').read_text());checks=[]
for r in seal['files']:
 q=Path(r['path']);b=q.read_bytes();assert len(b)==r['bytes']and hashlib.sha256(b).hexdigest()==r['sha256'],str(q);checks.append(r)
sources=json.loads((G/'literal-source-reads-v1.json').read_text());source_checks=[]
for r in sources:
 q=Path(r['path']);b=q.read_bytes();assert len(b)==r['bytes']and hashlib.sha256(b).hexdigest()==r['sha256'],str(q)
 lines=b.decode().splitlines();excerpt='\n'.join(lines[r['start_line']-1:r['end_line']]);assert excerpt.strip()==r['excerpt'].strip(),str(q)
 source_checks.append({k:r[k]for k in ['path','sha256','start_line','end_line','purpose']})
rows=json.loads(gzip.decompress((G/'592-binding-coverage-v1.json.gz').read_bytes()))['rows'];families=json.loads((G/'family-applications-v1.json').read_text())['families'];counts=collections.Counter()
for r in rows:
 assert r['probe_family']in families;counts[r['probe_family']]+=1
 for k in ['facet_closed','full_parent_closed','root_adjudicated']:assert r[k]is False
 assert r['automatic_promotions']==0 and r['all_historical_guards_preserved']
 for k in ['literal_historical_question','literal_historical_completion_test','latest_root_residual_consumed','actual_evaluated_receiver_pass','receiver_local_application','new_remaining_operand','all_context_refs']:assert r[k]
 assert r['receiver_local_application']['parent_completion_not_inferred']is True
 assert r['receiver_local_application']['literal_requirement_consumed']
acts=json.loads((G/'12-literal-source-action-passes-v1.json').read_text())['rows']
for r in acts:
 assert not r['source_action_outcome']['source_action_closed'] and not r['source_action_outcome']['source_theorem_promoted'];assert r['exact_source_line_pins']
out={'status':'PASS','primary_seal':{'path':str(G/'primary-seal-v1.json'),'sha256':hashlib.sha256((G/'primary-seal-v1.json').read_bytes()).hexdigest()},'primary_file_pins_checked':len(checks),'source_excerpt_pins_checked':source_checks,'binding_count':len(rows),'family_binding_counts':dict(counts),'literal_source_action_ordinals':[r['inventory_ordinal']for r in acts],'coverage_checks_are_not_independent_mathematical_experiments':True,'automatic_promotions':0}
(P/'input-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'pins',len(sources),'source excerpts',len(rows),'bindings',len(acts),'actions')
