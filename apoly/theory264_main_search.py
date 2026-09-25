"""Publish main decisions already explained in the companion argument."""
from collections import Counter
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory264_evaluate import load
from theory264_search import engine, resolve_statistic, family_portfolio


def run():
    runs=load('theory264-independent-runs.json'); checks=load('theory264-independent-comparison.json')
    assert checks['all_computational_checks_pass']
    proofs={a['id']:[c['method'] for c in a['checks'] if c['kind']=='independent_reconstruction']
        for a in load('theory264-independent-key.json')['answers']}
    statuses={'I01':'constructed','I02':'constructed','I03':'ambiguous-input',
        'I04':'no-certificate','I05':'no-certificate','I06':'constructed','I07':'constructed',
        'I08':'constructed','I09':'no-certificate','I10':'no-certificate','I11':'constructed','I12':'no-certificate'}
    assert {r['id']:r['status'] for r in runs['results']}==statuses
    decisions=[{'id':i,'disposition':s,'mathematical_reason':proofs[i],
        'scope':'supplied instance; no automatic generalization','main_adjudicated':True}
        for i,s in statuses.items()]
    q=next(q for q in load('theory264-independent-questions.json')['questions'] if q['id']=='I03')
    e=engine(q['given']); before=resolve_statistic(e,q['resolution_measure'])
    selected='near03'
    result=e.search(e.bind('statistical-fold',[q['resolution_measure'],selected]),
        reviewer='Theory264 main',evidence='explicit choice of near03 after ambiguity; no source binding',checker_budget=1)
    assert before['status']=='ambiguous-input' and result['status']=='constructed'
    portfolio=family_portfolio([{'id':x} for x in ['same1','same2','other','unknown']],
        {'same1':'explicit-family-A','same2':'explicit-family-A','other':'explicit-family-B'},budget=3)
    assert [r['id'] for r in portfolio['selected']]==['same1','other','unknown']
    install('theory264-search-adjudication.json',json_data({
        'schema':'Theory264MainSearchAdjudication-v1','decisions':decisions,
        'counts':dict(Counter(statuses.values())),
        'argument':{'path':'theory264-search-adjudication.md','sha256':file_sha(ROOT/'theory264-search-adjudication.md')},
        'evidence_pins':{p:file_sha(ROOT/p) for p in ['theory264-independent-runs.json',
            'theory264-independent-comparison.json','theory264-search-freeze-v2.json']},
        'automatic_promotions':0}))
    install('theory264-feedback.json',json_data({'schema':'Theory264ManualFeedback-v1',
        'before':before,'manual_selection':selected,'after':result,'portfolio':portfolio,
        'selection_is_not_inferred':True,'automatic_promotions':0}))
    ready=load('theory264-policy-readiness-pending.json')
    ready.update(schema='Theory264PolicyReadiness-v1',main_adjudication_pending=False,
        main_adjudication={'path':'theory264-search-adjudication.json','sha256':file_sha(ROOT/'theory264-search-adjudication.json')},
        readiness_reason='Main adjudication complete; insufficient independent whole-lineage families, source exposure and post-question guard repair preclude learned-policy advantage claims.')
    ready['reopening']=['new whole-lineage tasks','temporal split with unchanged code and logged checker costs']
    install('theory264-policy-readiness.json',json_data(ready))
    trajectories=load('theory264-policy-trajectories-pending.json')
    install('adjudication/theory264/policy-trajectories-v1.json',json_data({
        'schema':'Theory264AdjudicatedTrajectories-v1','source':trajectories,
        'decisions':decisions,'feedback':'theory264-feedback.json','automatic_promotions':0,
        'scope':'pending source preserved verbatim; decisions attached rather than rewriting provenance'}))

if __name__=='__main__':run()
