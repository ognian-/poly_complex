"""Add version and state-transition envelopes to frozen routing episodes."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'runtime'))
from common_v1 import *
config=read('campaign-code/theory424/opening-engineering/opening-search-current-v1.json')
version=dict(schema='Theory424TrajectoryVersionEnvelope-v1',campaign=424,frozen_commit=read('campaign-code/theory424/root/predecessor-clean-v1.json')['head'],atlas=config['current_written_atlas'],grammar=config['current_written_grammar'],coordinates=config['current_written_coordinates'],benchmark=pin('campaign-code/theory424/blind/advisory-packet-v1.json'),configuration=pin('campaign-code/theory424/opening-engineering/opening-search-current-v1.json'),environment=pin(D/'evaluate_holdouts_v1.py'),authority='Candidate routing only; source mathematical authority requires receiver-local root adjudication.',automatic_promotions=0)
put(T/'version-envelope-v1.json',version)
questions={x['question']['id']:x['question']for x in read(T/'canonical-trajectories-v1.json')['cases']}
ed=read(T/'episodes-v1.json')
for episode in ed['episodes']:
    q=questions[episode['question_id']]
    state=dict(source_interface=q['receiver'],target_interface=q['target'],residual=q['residual'],checker_budget=3,native_realization_debt=True,retained_guards=[],last_guard=None)
    episode.update(campaign=424,version_envelope=pin(T/'version-envelope-v1.json'),source_interface=q['receiver'],target_interface=q['target'],initial_state=dict(state),root_adjudicated=False,origin_class='frozen-symbolic-contract-lookup')
    steps=[]
    for action,guard in zip(episode['construction_ast'],episode['checker_results']):
        before=sha256(canonical(state)).hexdigest();state=dict(state);state['checker_budget']-=1;state['last_guard']=guard['terminal'];state['retained_guards']=guard.get('guards',[])
        steps.append(dict(action=action,request=dict(receiver=q['receiver'],target=q['target'],allowed_partial=q.get('partial',[]),candidate=action['candidate']),guard=guard,before=before,after=sha256(canonical(state)).hexdigest(),state_after=dict(state)))
    episode['steps']=steps;episode['initial_state_sha256']=sha256(canonical(episode['initial_state'])).hexdigest();episode['final_state_sha256']=sha256(canonical(state)).hexdigest()
put(T/'episodes-v1.json',ed)
manifest=read(T/'manifest-v1.json');manifest['episodes']=pin(T/'episodes-v1.json');manifest['version_envelope']=pin(T/'version-envelope-v1.json');manifest['enrichment_implementation']=pin(T/'enrich_traces_v1.py');put(T/'manifest-v1.json',manifest)
print('Version and checked state transitions attached to80 trajectories.')
