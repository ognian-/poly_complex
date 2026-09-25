"""Frozen request construction test; manual canonicalization is explicit."""
from collections import Counter
from copy import deepcopy
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory258_constructors import GuardError
from theory267_search import engine,masked,verified_mask,safe_transfer,implementation_pins


def requests():
    result=[]
    for r in json.loads((ROOT/'theory267-native-freeze.json').read_text())['requests']:
        support=r['op']=='support';objects=[{'id':r['id'],'type':'SupportDescentInput' if support else 'PolynomialLocalizationInput','value':r['input']}]
        question=('Find lost support ' if r['id']=='support-lost' else 'Check support descent ' if support else 'Classify polynomial localization ')+r['id']
        if 'coinput'in r:
            objects.append({'id':'coeff','type':'CoefficientFalsifierInput','value':r['coinput']})
            question='Find coefficient growth for '+r['id']+' with coeff'
        result.append({'id':r['id'],'given':objects,'canonical_question':question,'original_request':r,
                       'family':'support-descent' if support else 'polynomial-coefficient','checker_budget':8})
    for r in json.loads((ROOT/'theory267-ac-search-requests.json').read_text())['requests']:
        mask=r['native_operation']=='exactmask'
        result.append({'id':r['id'],'given':[{'id':r['id'],'type':'ACMaskInput' if mask else 'ACExposureInput','value':r['payload']}],
                       'canonical_question':('Check exact AC mask ' if mask else 'Expose and compile AC ')+r['id'],
                       'original_request':r,'family':'AC-native' ,'checker_budget':8})
    return result


def execute(r):
    runner=engine(deepcopy(r['given']));translation=runner.translate(r['canonical_question'])
    actual=None
    if translation['status']=='bound':
        actual=runner.search(translation['goal'],reviewer='Theory267 main explicit-constructor evaluation',
          evidence='frozen literal input '+r['id'],checker_budget=r['checker_budget'],max_steps=4,max_nodes=100,max_candidates=4)
    return {**r,'translation':translation,'execution':actual,
            'status':actual['status'] if actual else translation['status'],
            'translation_disclosure':'Manual operation-to-interface canonicalization, not automatic prose interpretation.',
            'checker_calls':actual['checker_calls'] if actual else 0}


def run():
    rows=[execute(r) for r in requests()]
    mutations=[]
    for r in rows:
        original=r['original_request']
        if 'witness_mutation' not in original:continue
        p=masked([original['payload']])['value'];m=original['witness_mutation']
        if m['field']=='mask':p['mask'][m['index']]=m['value']
        else:p['costs'][m['field'].split('.')[-1]]=m['value']
        try:
            verified_mask([p]);rejected=False;reason='accepted'
        except GuardError as exc:rejected=True;reason=str(exc)
        mutations.append({'id':r['id'],'mutation':m,'rejected':rejected,'reason':reason})
    first=deepcopy(requests()[0]);first['id']='support-feedback-budget1';first['checker_budget']=1
    partial=execute(first);second=deepcopy(first);second['id']='support-feedback-budget2';second['checker_budget']=2
    feedback=execute(second)
    packet={'schema':'Theory267NativeSearch-v1','rows':rows,
            'freeze_pins':{p:file_sha(ROOT/p) for p in ('theory267-native-freeze.json','theory267-ac-search-requests.json')},
            'implementation_pins':implementation_pins(),'status_counts':dict(Counter(r['status'] for r in rows)),
            'primary_checker_calls':sum(r['checker_calls'] for r in rows),
            'mutations':mutations,'mutation_direct_checks':len(mutations),
            'feedback':{'partial':partial,'completed':feedback,'calls':partial['checker_calls']+feedback['checker_calls']},
            'mathematical_holdout':'none: fresh inputs, constructor-informed request authors; not whole-lineage holdout',
            'automatic_promotions':0}
    packet['retained_predecessors']=['theory267-search.json','theory267-search-v2.json']
    packet['revision']='Canonical retraction cost metadata and coherent interrupted AC move/factor histories; frozen inputs and quotas unchanged.'
    install('theory267-search-v3.json',json_data(packet))
    print(json.dumps({'status_counts':packet['status_counts'],'calls':packet['primary_checker_calls'],
                      'feedback':[partial['status'],feedback['status']],'mutations':mutations},indent=2))
    return packet


if __name__=='__main__':run()
