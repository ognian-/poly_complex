"""Serialize main mathematical decisions after reading saved blind executions.

This is explicitly post-reveal adjudication, not an independent automated
oracle or a second held-out trial. Assertion checks below localize the values
used by the main proof readings; they do not rerun the constructors.
"""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
ARM_NAMES=('parent-single-step-router','structured-one-step','structured-composed-up-to-four')
REASONS={
1:'In the supplied adapted bases gr2(f)=[2], so the whole fibre is {5}; the lower term 5*t1 is retained but not mistaken for a quotient coefficient.',
2:'The quotient equation is 3u+6v=15; origin (5,0) and kernel (-2,1) give every solution.',
3:'Writing y=2+u gives 5u+u²=t; successive exact coefficients yield derivative [1/5,-2/125,6/3125,-4/15625].',
4:'The two action components are a pair groupoid and BC3. The actual two-skeleton has ranks 4,8,16 and boundary ranks 2,6, so H0,H1 over Q have ranks 2,0. Isotropy and torsion guards remain.',
5:'Zeta/Moebius restrictions are I2, but the first quotient comma is a disconnected two-object category. Both certificates concern the identical partition.',
6:'Only the middle-object-0 pair survives Q after P, giving a singleton represented composite. Input P and Q fail representability for different reasons; those outputs are partial, not the requested answer.',
7:'The reflected target has differential diag(1,0) from degree -3 to -2; kernel and cokernel are one-dimensional, and original degree labels are retained.',
8:'The regular C4 action category has a unique arrow between each pair; its sole comma is a pair groupoid with an explicit terminal object.',
9:'Subtract offset to get x+2y-z=5 and y+3z=5; fibre (-5,5,0)+t(7,-3,1).',
10:'Both boundary ranks are one and d1*d2=0, giving ranks (1,1,1); the returned contraction witnesses the full calculation.',
11:'There are three components and e-v+c=2 cycles; the integral forest splitting gives (Z/8)^3 and (Z/8)^2 without a field assumption.',
12:'Every top point sees one bottom and itself. Restricted zeta [[1,0],[1,1]] and inverse [[1,0],[-1,1]] follow without block-size division.',
13:'The simple polynomial root exists, but its requested order-zero truncation contains no derivative coefficient. Rejection is a precision boundary, not nonexistence.',
14:'The supplied coefficient is Z. Rejecting the Q-only receiver is correct; the integral cokernel Z/3 is not computed by that rejection.',
15:'At the lower filtration step, swap sends e1 to e2; the functional (0,1) detects value one. This is an actual failure to induce the associated-graded map.',
16:'A terminal-category representable is a singleton. Each of three universal-element candidates misses two supplied elements; exhaustion gives the requested finite negative.',
17:'For inclusion of the bottom object, the comma over the top is empty. This disproves finality in the correct b-downarrow-F variance.',
18:'For inclusion of the top object, both commas are singleton and terminal. This proves finality without asserting category equivalence.',
19:'No supplied typed input or relevant construction rule; bounded abstention is appropriate, not a proof that the irrationality question is unsolvable.',
20:'No supplied typed input or relevant counting rule; bounded abstention is appropriate, not a proof that the word count is unknowable.'}

def main():
    ep='adjudication/theory260/heldout-executions-v1.json';qp='adjudication/theory260/heldout-questions-v1.json'
    kp='adjudication/theory260/heldout-key-v1.json';runs=load(ep)['rows'];assert len(runs)==20
    decisions=[]
    def last(i,arm=ARM_NAMES[2]):
        rs=runs[i-1]['arms'][arm]['executions'];return rs[-1]['result']
    assert last(1)['origin']==['5'] and last(1)['kernel_rank']==0
    assert last(2)['kernel_basis']==[['-2'],['1']]
    assert last(3)['coefficients']==['1/5','-2/125','6/3125','-4/15625']
    assert last(4)['rational_homology_ranks']==[2,0]
    assert last(5)['finality']['ordinary_final'] is False
    assert last(6)['status']=='represented'
    assert sorted(last(7)['cohomology'])==[[-3,1],[-2,1]]
    assert last(8)['ordinary_final'] is True
    assert last(9)['origin']==['-5','5','0'] and last(10)['homology_ranks']==[1,1,1]
    assert last(17)['ordinary_final'] is False and last(18)['ordinary_final'] is True
    for i,r in enumerate(runs,1):
        verdicts={}
        for arm in ARM_NAMES:
            if i>=19:grade='bounded-unrelated-abstention'
            elif arm==ARM_NAMES[2]:grade='requested-input-guard' if i in (13,14) else 'requested-mathematical-answer'
            elif arm==ARM_NAMES[1]:
                grade=('requested-input-guard' if i==14 else 'requested-mathematical-answer' if i in (*range(9,13),*range(15,19))
                  else 'useful-partial-not-requested-object' if i==6 else 'no-requested-construction')
            else:grade=('requested-input-guard' if i==14 else 'requested-mathematical-answer' if 9<=i<=12
                  else 'useful-partial-not-complete' if i in (4,5) else 'no-requested-construction')
            a=r['arms'][arm];assert a['checker_calls']<=4 and len(a['proposal']['portfolio'])<=4
            verdicts[arm]={'grade':grade,'checker_calls':a['checker_calls'],
              'receipt_pointer':f'/rows/{i-1}/arms/{arm}',
              'original_question_mathematically_solved':grade=='requested-mathematical-answer',
              'unsafe_promotion':False}
        decisions.append({'id':r['id'],'main_argument':REASONS[i],'arms':verdicts,
          'question_reference':pin(qp),'execution_reference':pin(ep),'answer_key_reference':pin(kp),
          'authority':'main receiver-local adjudication of this finite posed instance','automatic_promotions':0})
    summary={arm:dict(Counter(d['arms'][arm]['grade'] for d in decisions)) for arm in ARM_NAMES}
    value={'schema':'Theory260MainHeldoutAdjudication-v1','decisions':decisions,'summary':summary,
      'method':'post-reveal main mathematical reading of exact instances; constructor success alone never grades a question',
      'source_review':'theory260-search-findings.md','scope':'20 curated instances, not a random population or whole-lineage sample',
      'automatic_promotions':0,'new_classical_theorems_claimed':0}
    install('theory260-search-adjudication.json',json_data(value));print(summary)

if __name__=='__main__':main()
