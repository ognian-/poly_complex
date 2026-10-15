from pathlib import Path
import json,hashlib,importlib.util
D=Path(__file__).parent
s=Path('campaign-code/theory395/root/recorder_bar_coherence_v1.py')
spec=importlib.util.spec_from_file_location('bar395',s);M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
rows=[]
for name in ['zero','positive']:
 p=D/f'multiply-response-{name}-v1.json';r=json.loads(p.read_text());assert r['status']=='PASS'
 checkpoints=[0]
 for x in r['source_macro_history']:checkpoints.append(checkpoints[-1]+x['recorder_cost'])
 assert checkpoints[-1]==r['recorder_steps']
 out=M.run(checkpoints);out.update({'input':str(p),'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'literal_recorder_checkpoint_positions':checkpoints,'coarse_edge':'one complete literal seven-rule source macro; retained checkpoint positions certify actual subdivision lengths'})
 rows.append(out)
z={'schema':'Theory414MultiplicationFiniteBarCoherence-v1','status':'PASS','automatic_promotions':0,'rows':rows,'historical_producer':str(s),'historical_sha256':hashlib.sha256(s.read_bytes()).hexdigest(),'first_origin':'Theory395 already proved every finite arity by the tensor contraction recursion. The414 change is execution on current variable-input multiplication checkpoint paths; no new discovery of F3 or all-arity existence.','guard':'The connected ordered checkpoint path and triangular faithful state are declared choices. They are not the original physical itinerary/PF state. Retained source states do not turn this chosen path into an autonomous physical clock. Binary subdivision naturality is checked; arbitrary monotone subdivisions follow the same retained-state pullback proof.','remaining':'Compare the actual physical state and original attachment diagonal with this algebraic path; no Floer adapter or original native recorder2cell is supplied.'}
(D/'multiplication-bar-v1.json').write_text(json.dumps(z,indent=2)+'\n');print([(r['edges'],r['bar_checks'])for r in rows])
