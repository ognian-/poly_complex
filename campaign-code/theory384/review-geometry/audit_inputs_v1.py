from pathlib import Path
import json,hashlib,gzip,collections
P=Path(__file__).parent;G=P.parent/'geometry'
seal=json.load(open(G/'primary-seal-v1.json'));assert hashlib.sha256((G/'primary-seal-v1.json').read_bytes()).hexdigest()=='7c3e3282762baaf2482fd6664db645fb94471edc7c6490b8bcc28019e121225f'
for r in seal['files']:
 p=Path(r['path']);b=p.read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],str(p)
sources=json.load(open(G/'literal-source-reads-v1.json'));sc=[]
for r in sources:
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'];assert '\n'.join(b.decode().splitlines()[r['start_line']-1:r['end_line']]).strip()==r['excerpt'].strip();sc.append({k:r[k]for k in ['path','sha256','start_line','end_line','purpose']})
rows=json.load(gzip.open(G/'592-binding-coverage-v1.json.gz'))['rows'];fams=json.load(open(G/'family-applications-v1.json'))['families'];counts=collections.Counter();pairs=set()
for r in rows:
 pair=(r['commitment_id'],r['facet_id']);assert pair not in pairs;pairs.add(pair);assert r['probe_family']in fams;counts[r['probe_family']]+=1
 assert all(r[k]is False for k in ['facet_closed','full_parent_closed','root_adjudicated']) and r['automatic_promotions']==0 and r['all_historical_guards_preserved']
 for k in ['literal_historical_question','literal_historical_completion_test','latest_root_residual_consumed','actual_evaluated_receiver_pass','receiver_local_application','new_remaining_operand','all_context_refs','literal_original_operative_requirement']:assert r[k]
 assert r['receiver_local_application']['parent_completion_not_inferred']is True and r['receiver_local_application']['literal_requirement_consumed']
acts=json.load(open(G/'12-literal-source-action-passes-v1.json'))['rows']
for r in acts:assert not r['source_action_outcome']['source_action_closed'] and not r['source_action_outcome'].get('source_theorem_promoted',False) and r['exact_source_line_pins']
completed=json.load(open(G/'50-completed-input-receipt-v1.json'))['rows'];prior=json.load(open(G/'9-new-prior-clause-input-receipt-v1.json'))['rows'];assert len(completed)==50 and len(prior)==9 and all(r['replay_required']is False for r in completed+prior)
post=json.load(open(G/'postchange-producers-v1.json'))['rows'];assert len(post)==50 and all((r['commitment_id'],r['facet_id'])in pairs for r in post)
out=dict(status='PASS',primary_seal_sha256='7c3e3282762baaf2482fd6664db645fb94471edc7c6490b8bcc28019e121225f',primary_file_pins_checked=len(seal['files']),source_excerpt_pins_checked=sc,binding_count=len(rows),family_binding_counts=dict(counts),facets=len({r['facet_id']for r in rows}),parents=len({r['commitment_id']for r in rows}),context_occurrences=sum(len(r['all_context_refs'])for r in rows),literal_source_action_ordinals=[r['inventory_ordinal']for r in acts],completed_whole_inputs=50,completed_clause_inputs=9,root_producer_individual_applications=50,scope='Independent byte/source and coverage schema audit; primary full Adapter payload equality check retained as a pinned input, not claimed to be rerun here.',coverage_checks_are_not_independent_mathematical_experiments=True,automatic_promotions=0)
(P/'input-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(seal['files']),'pins',len(sources),'excerpts',dict(counts))
