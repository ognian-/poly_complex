"""An explicit supplied-input probe after source reading, not text-to-object binding."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory271_live_search import CURRENT as PARENT
from theory272_live_search_current import AtlasObjectBoundSearch
from theory272_geometry import mellin_three_sheet_residuals

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    # The prospective retrieval run must precede this manually supplied probe.
    run_pin=pin('theory272-retrieval-run.json')
    given=read('search-examples/t270-Mellin-family-inputs.json')
    request=read('search-examples/t270-Mellin-family-request.json')
    goal=read('search-examples/t270-Mellin-family-goal.json')
    outcomes=[]
    for label,data in [('supplied-real-branch',given),('unsupported-complex-branch',deepcopy(given))]:
        if label.startswith('unsupported'):data[0]['value']['branch']='complex-angular-Abel'
        live=AtlasObjectBoundSearch(given=data,use_catalogue=False,config=PARENT)
        try:
            assert not live.source_materialized
            proposal=live.propose(request)
            try:
                result=live.run(proposal,goal=goal,reviewer='Theory272 main receiver-local probe',
                    evidence='Actual supplied common triple-Gamma family; inherited executor remains real-branch only',checker_budget=1)
            except ValueError as e:
                result={'status':'rejected','reason':str(e)}
            outcomes.append({'case':label,'given':data,'proposal':proposal,'result':result,
                'source_index_materialized':live.source_materialized})
        finally:live.close()
    assert outcomes[0]['result']['status']=='constructed'
    assert outcomes[1]['result']['status']!='constructed'
    algebra=mellin_three_sheet_residuals()
    assert not algebra['first'] and not algebra['central']
    install('theory272-probe-feedback.json',json_data({
        'schema':'Theory272ReadProbeFeedback-v1','source_run':run_pin,
        'reading_subject':'Mellin contour boundary, receiver distinction and sheet-sensitive transfer',
        'selected_reading_anchor':'t271-mellin',
        'anchor_usage':'main-selected applicable source; no claim every ranking arm displayed it',
        'input_origin':'explicit existing example, not inferred from a source card',
        'probes':outcomes,'checker_budget_each':1,'native_attempts':2,
        'new_native_interfaces':0,'new_record_to_port_bindings':0,
        'additional_local_algebra':'exact first and second three-sheet transfer differences checked',
        'manual_proof':pin('theory272-mellin.md'),
        'feedback':'Keep the ordinary real-branch executor; angular Abel output belongs to a separately proved receiver and is not accepted by relabeling an input.',
        'first_origin':'manual proof before retrieval; this is retrospective applicability and hostile feedback only',
        'automatic_promotions':0}))
    print({'positive':outcomes[0]['result']['status'],'hostile':outcomes[1]['result']['status']},flush=True)

if __name__=='__main__':build()
