from pathlib import Path
import json,gzip,hashlib,datetime,subprocess
D=Path(__file__).resolve().parent
questions=[('higher','Which next explicit matching data extends the Heisenberg free Lie 2-truncation with retained endpoints and exact Jacobi signs?'),('character','Can the full original X3 character-power cochains use a lawful associative product and integral power-map cones?'),('phase','What maximal rational phase chamber extends the actual Work2 square while retaining every edge, face and period constraint?'),('history','Can a retained initialized history make the actual stopped tag transition invertible, with legal seam and operation guards?'),('exterior','Can a finite exterior presentation produce genuine module generators and a higher signed relation rather than only a Q-linear kernel?'),('crossline','Which original object metric, affine prism, group boundary and filtration guards change when these new producers are supplied?')]
f={'schema':'Theory379ProspectiveQuestions-v1','frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'questions':[{'id':i,'question':q} for i,q in questions],'constructors_selected':False,'automatic_promotions':0}
(D/'before-construction-question-freeze-v1.json').write_text(json.dumps(f,indent=2)+'\n')
for i,q in questions:
 r=subprocess.run(['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q,'--reviewed-only','--limit','6'],capture_output=True,text=True)
 (D/f'before-search-{i}-v1.json').write_text(json.dumps({'question':q,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr},indent=2)+'\n')
p=json.loads(gzip.decompress((D/'full-input-v1.json.gz').read_bytes())); facets={r['facet_id']:r for r in p['incidences']}
with (D/'facet-literal-summary-v1.txt').open('w') as out:
 for k,r in facets.items():
  x=r['latest_theory378_receiver']['latest_primary_facet_pass'];out.write(k+' '+json.dumps(x,ensure_ascii=False)+'\n')
with (D/'source-action-summary-v1.json').open('w') as out:
 json.dump([{'ordinal':r['inventory_ordinal'],'parent':r['commitment_id'],'action':r['literal_action']['full_root_retained_source_action']['action']} for r in p['source_actions']],out,indent=2)
print('questions frozen and searched; facets',len(facets))
