"""Freeze a prospective two-stage construction before the new adapter exists."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

def freeze():
    given=[{'id':'input','type':'GeometricRepresentativeSquareInput',
            'value':{'coefficient':'Z','receiver':'P1-times-P1-graph-square','endpoints':[-2,3,5,-7]}}]
    first={'rule':'geometric-representative-square','inputs':[{'object':'input'}]}
    goal={'output_type':'NativeThomCapGraphSquare','alternatives':[
        {'rule':'thom-cap-graph-square','inputs':[first]}],
        'accepted_statuses':['constructed'],'label':'prospective graph-to-cap comparison'}
    install('theory313-prospective-question.json',json_data({
        'schema':'Theory313ProspectiveQuestion-v1','given':given,'goal':goal,
        'baseline_config':{'path':'theory312-current-config.json','sha256':file_sha(ROOT/'theory312-current-config.json')},
        'bounds':{'max_steps':2,'max_nodes':16,'max_candidates':2,'checker_budget':2},
        'question':'Can the existing native algebraic graph-square constructor feed an explicit face/topological cap receiver?',
        'first_origin':'manually formulated before new finite cap implementation; not an autonomous theorem discovery',
        'unknowns':['actual integral cap carrier','coherent face maps','totalization signs','native topological interpretation'],
        'automatic_promotions':0}))

def baseline():
    from theory312_interfaces import engine
    from theory312_services import square
    packet=json.loads((ROOT/'theory313-prospective-question.json').read_text())
    runner=engine(packet['given'])
    try:
        proposal=runner.plan(packet['goal'],max_steps=2,max_nodes=16,max_candidates=2)
    except ValueError as e:
        proposal={'status':'undeclared-required-constructor','error':str(e)}
    assert 'thom-cap-graph-square' not in runner._rules
    witness=square(packet['given'][0]['value'])
    assert witness['boundary_squared_zero'] and witness['native_graph_square']
    install('theory313-prospective-baseline.json',json_data({
        'schema':'Theory313ProspectiveBaseline-v1','question_sha256':file_sha(ROOT/'theory313-prospective-question.json'),
        'proposal':proposal,'existing_first_stage':witness,
        'missing_rule':'thom-cap-graph-square','missing_output':'NativeThomCapGraphSquare',
        'interpretation':'existing first construction succeeds; requested second constructor absent in pinned engine, not mathematically impossible',
        'automatic_promotions':0}))
    print('PASS prospective baseline: actual graph square, missing cap constructor',flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1:]==['freeze']:freeze()
    else:baseline()
