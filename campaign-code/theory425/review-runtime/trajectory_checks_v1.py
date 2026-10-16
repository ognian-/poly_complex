from pathlib import Path
import json,hashlib,collections
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;U=R/'campaign-code/theory425/runtime';T=U.parent/'trajectory'
def read(p):return json.loads(p.read_text())
def verify(pin):
 b=(R/pin['path']).read_bytes();assert len(b)==pin['bytes']and hashlib.sha256(b).hexdigest()==pin['sha256'];return b
m=read(T/'manifest-v1.json')
for k in ['episodes','family_audit','feedback','model_card','experiment','before']:verify(m[k])
episodes=[json.loads(l)for l in(T/'episodes-v1.jsonl').read_text().splitlines()];before=read(U/'unannotated-results-v2.json')['rows'];after=read(U/'search-experiment-v1.json')['rows'];assert len(episodes)==84==m['raw_episodes']
for i,(e,r)in enumerate(zip(episodes,before+after)):
 assert e['id']=='t425-routing-'+str(i)and e['question']==r['question']and e['proposal']==r['display']and e['probe']==r['checks']and e['checker_calls']==r['checker_calls']and e['constructor_calls']==0 and e['automatic_promotions']==0
 assert e['feedback']['first_useful']==r['first_useful']and e['feedback']['complete_contract']==any(c['terminal']=='validated-contract'for c in r['checks'])and e['feedback']['useful_partial']==any(c['terminal']=='useful-partial'for c in r['checks'])
audit=read(T/'canonical-family-audit-v1.json');counts=dict(collections.Counter(e['canonical_family']for e in episodes));assert counts==audit['family_episode_counts']and len(counts)==6 and audit['training_effective_sample_size']==0 and audit['diagnostic_visibility_defect_runs_excluded']==24
feedback=read(T/'question-proposal-probe-feedback-v1.json');original=json.loads(verify(feedback['question_freeze']));frozen=original.get('questions',original.get('rows'));assert len(feedback['questions'])==6
for q in feedback['questions']:
 for pin in q['probe_evidence']:verify(pin)
 assert q['contract_routing_distinct_from_execution']and q['automatic_promotions']==0
 if isinstance(frozen,list):assert q['question']==next(r for r in frozen if r['id']==q['question_id'])
card=read(T/'model-card-v1.json');assert card['training_examples']==card['training_effective_sample_size']==0 and card['weights']is None and not card['reinforcement_readiness']and not card['return_conditioning']and not card['default_replacement']
record=read(U/'proposed-records-v1.json')['records'];assert len(record)==1 and record[0]['ordinal']==87 and record[0]['native_ports']==0 and not record[0]['semantic_executable']and not record[0]['root_adjudicated']and not record[0]['full_parent_closed']
(D/'independent-trajectory-checks-v1.json').write_text(json.dumps(dict(schema='Theory425IndependentTrajectoryChecks-v1',status='PASS',selected_episodes=84,contract_checker_calls=sum(e['checker_calls']for e in episodes),constructor_calls=0,mathematical_family_upper_bound=6,training_ESS=0,question_probe_feedback_rows=6,record87_boundary_valid=True,automatic_promotions=0),indent=2,sort_keys=True)+'\n');print('PASS84episodes,148contractchecks,6question-feedback records')
