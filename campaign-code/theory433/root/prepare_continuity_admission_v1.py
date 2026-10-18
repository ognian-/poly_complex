"""Close one explicitly verified operational question; preserve all broader debt."""
from prepare_adjudication_v1 import D,ROOT,read,pin,put,auth
from common_v1 import Store,ref
from campaign_config_v3 import DISCOVERIES

def main():
    s=Store();scope=s.read('campaign-code/theory433/opening-engineering/scope-v1.json')
    handoff=scope['complete_current_inputs']['new_discovery_handoff']
    qs=s.checked(handoff)['questions'];ident='t427-runtime-published427-replay'
    i=next(i for i,q in enumerate(qs)if q['id']==ident);q=qs[i]
    assert not q['question_closed'] and q['tests']==[87]
    z=q
    for _ in range(64):
        original=z.get('exact_discovery_question',z.get('exact_original_question'))
        if original:break
        z=s.resolve(z['historical_discovery'])
    else:raise ValueError('Original question ancestry missing')
    review=pin(D/'review-root-geometry/runtime-install-validation-v1.json')
    assert s.checked(review)['status']=='PASS-EXACT-QUESTION-READY-FOR-ROOT-CLOSURE'
    decision=auth(dict(id=ident,exact_predecessor_question=ref(handoff,'/questions/'+str(i)),exact_original_question=original,
      all_consumers=q['tests'],question_closed=True,full_parent_closed=False,
      reason='The original427 published CLI/composer checks and wrong-receiver refusal remain pinned. The missing public false-existence request now rejects through the admitted dispatcher. Its427root successor refinement requested an implemented bounded guard-preserving exact-ID latency improvement: installed433 get preserves complete qualified views, all authority/digest/receiver guards, four frozen427 views and actual current432 views, with measured warm improvement. The exact operational scope is fulfilled; no broad search-speed or source-constructor claim follows.',
      evidence=[review,pin(D/'runtime/latency-comparison-v1.json'),pin(D/'runtime/frozen427-compatibility-v1.json'),pin(D/'runtime/hostile-controls-v1.json'),pin(D/'review-runtime/runtime-review-v1.json'),pin(D/'root/runtime-installation-v1.json')],
      reopening='Reopen this exact operand only after a changed runtime/qualification dependency, schema/authority migration or concrete guard/equality failure. Cold initialization and non-ID cost remain pending under t433-root-exact-ID-guard-preserving-retrieval-next.'))
    state=put('discovery-state-admission-v1.json',auth(dict(schema='Theory433ScopedDiscoveryCompletionAdmission-v1',
      mathematical_adjudication=pin(D/'root/mathematical-adjudication-v1.json'),independent_reviews=[review],questions=[decision],reopenings=[],
      no_original_parent_or_binding_closed=True)))
    put('question-normalization-admission-v1.json',auth(dict(schema='Theory433QuestionNormalizationAdmission-v1',
      implementation=pin(D/'publication-engineering/prepare_final_manifest_v3.py'),root_normalization_report=pin(D/'publication-engineering/root-inputs-v1/normalization-report.json'),
      input_question_manifests=[pin(D/p)for p in DISCOVERIES],new_question_overrides={},discovery_state_admission=state)))
    s.finish();print('ONE-EXACT-QUESTION-CLOSED-ALL45NEW-QUESTIONS-PENDING')

if __name__=='__main__':main()
