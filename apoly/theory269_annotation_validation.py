"""Validate the additive final interpretation layer on current live data."""
import json
from types import SimpleNamespace
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory269_live_search import AtlasObjectBoundSearch,CURRENT
from atlas_search import coordinates

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    given=json.loads((ROOT/'search-examples/t269-endpoint-inputs.json').read_text())
    live=AtlasObjectBoundSearch(given=given,use_catalogue=False)
    try:
        live.verify()
        args=SimpleNamespace(id='coord-t269-AC-fresh',carrier=None,coordinate_type=None,observer=None,
          coefficient=None,normalization=None,axes_json=None,limit=4)
        result=coordinates(args,live);assert len(result['matches'])==1
        match=result['matches'][0];assert match['declaration']['values']==[16,6,4078,17,64]
        supplement=match['active_annotations']['coordinate_binding_supplement']
        assert supplement['online_quota_per_case']==384 and len(supplement['arms'])==3
        assert supplement['same_heat_guide_all_three_arms']
        policy=live.source.metadata.rows['t269-policy']['source_interpretation_warning']
        nilpotent=live.source.metadata.rows['t269-nilpotent']['source_interpretation_warning']
        assert 'same exact heat guide' in policy['reason'] and 'derived limit zero' in nilpotent['reason']
        discovery=live.interfaces('EndpointChartCertificate')
        assert discovery['checker_calls']==0 and len(discovery['requests'])==1
        request=json.loads((ROOT/'search-examples/t269-endpoint-request.json').read_text())
        goal=json.loads((ROOT/'search-examples/t269-endpoint-goal.json').read_text())
        envelope=live.propose(request)
        execution=live.run(envelope,goal=goal,reviewer='Theory269 final main annotation integration',
          evidence='independent fixed endpoint chart input/goal; annotation cannot alter native semantics',checker_budget=1)
        assert execution['status']=='constructed'
        for path in ('apoly/theory269_source_annotations.py','theory269-source-clarifications.json'):
            assert live._pins[path]==file_sha(ROOT/path)
        install('theory269-annotation-validation.json',json_data({'schema':'Theory269FinalInterpretationValidation-v1',
          'data':CURRENT,'prior_seven_command_validation':pin('theory269-validation.json'),
          'pins':[pin(p)for p in ('apoly/theory269_live_search.py','apoly/theory269_source_annotations.py','theory269-source-clarifications.json')],
          'coordinate_result':result,'policy_warning':policy,'nilpotent_warning':nilpotent,
          'unchanged_native_discovery':discovery,'unchanged_endpoint_execution':execution,
          'original_records_preserved':True,'automatic_promotions':0}))
        print('Final current interpretation and native boundary PASS',flush=True)
    finally:live.close()

if __name__=='__main__':build()
