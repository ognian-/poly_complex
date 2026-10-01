"""Source-derived advisory branches on the pinned344 atlas, not345 outputs."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory345_visibility import node_channels

def main():
    from theory324_chart_guard import run_chart
    contacts=json.loads((ROOT/'theory345-namespace-contacts.json').read_text())['contacts']
    baseline=json.loads((ROOT/'theory345-baseline.json').read_text())
    questions=json.loads((ROOT/'theory345-questions.json').read_text())['questions']
    requests=[]
    for q in questions:
        channels=node_channels([r for r in contacts if r['question']==q['id']])
        requests.append(dict(question=q['id'],request=dict(name='T345-'+q['id']+'-namespace-branch',
            channels=channels,required_tokens=[],optional_tokens=[],axes={},relaxable_axes=[],adaptive_axes=[],
            hops=2,beam_width=8,top_per_channel=2,max_inputs=2,chart_candidates=2,
            max_adapter_hops=1,max_adapter_cost=0,seek_horns=True,seek_residuals=True,
            expected_targets=[],require_cube_for_three=True),
            declaration_contacts=[r['id'] for r in contacts if r['question']==q['id'] and not r['atlas_node_exists']],
            literal_input_bindings=0,authority='source-derived metadata branch;not inhabited coinputs'))
    install('theory345-chart-issuance.json',json_data(dict(requests=requests,
        code_sha256=file_sha(ROOT/'apoly/theory345_chart_followup.py'),baseline=baseline['commit'],
        before345_publication=True,automatic_promotions=0,native_checker_calls=0)))
    results=[]
    for row in requests:
        response=run_chart(row['request'],root=ROOT,manifest=baseline['data']['atlas'])
        results.append(dict(**row,result=response));print(row['question'],'chart done',flush=True)
    install('theory345-chart-results.json',json_data(dict(results=results,
        automatic_promotions=0,native_checker_calls=0,global_recall_or_gain_measured=False)))

if __name__=='__main__':main()
