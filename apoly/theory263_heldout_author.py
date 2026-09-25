"""Post-freeze instance/key author; never imports or runs a Theory263 target.

Read the exact strategy freeze on stdin and print questions/key on stdout.
Known source exposure is explicit: this is not blind or whole-lineage heldout.
"""
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
import json
import sys

from theory260_equipment import (FiniteCategory, discrete_category,
    discrete_profunctor, identity_profunctor, profunctor_from_functions)
from theory260_planner import prof_json


def wire(x):
    if isinstance(x,Q): return str(x)
    if isinstance(x,dict): return {k:wire(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [wire(v) for v in x]
    return x


def entry(name,sort,value):
    return {'id':name,'type':sort,'value':wire(value)}


def check(path,value):
    return {'kind':'path_equals','path':path,'equals':wire(value)}


def zero(n,m): return [[Q(0) for _ in range(m)] for _ in range(n)]
def add(a,b): return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mul(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def comparison_pair(mode,cap):
    pt=discrete_category((0,))
    def p(n): return prof_json(discrete_profunctor(pt,pt,{(0,0):tuple(range(n))}))
    return {'H':p(1),'Z':p(3),'X':p(3),'incoming':[],
        'outgoing':[{'V':p(3),'right':[0,1,2],'target':[2,0,1]}],
        'bijective':True,'mode':mode,'budget':cap}


def c3_obstruction():
    pt=discrete_category((0,))
    group=FiniteCategory((0,),(0,1,2),{j:0 for j in range(3)},
        {j:0 for j in range(3)},{0:0},{(j,k):(j+k)%3 for j in range(3) for k in range(3)})
    X=profunctor_from_functions(pt,group,{(0,0):(0,)},lambda f,b,x:x,lambda a,g,x:x)
    Z=profunctor_from_functions(pt,group,{(0,0):(0,1,2)},
        lambda f,b,x:x,lambda a,g,x:(x+g)%3)
    return {'H':prof_json(identity_profunctor(group)),'Z':prof_json(Z),'X':prof_json(X),
        'incoming':[],'outgoing':[],'bijective':False,'mode':'backward','budget':32}


def scaled_transport():
    # C=(u,a;v,b,c;z,e), H=(u,v,z). Two scaled contractible pairs.
    n,m=7,3
    d,h=zero(n,n),zero(n,n)
    d[2][0],d[3][1],d[6][4]=Q(3),Q(2),Q(5)
    h[1][3],h[4][6]=Q(1,2),Q(1,5)
    e=zero(m,m);e[1][0]=Q(3)
    i=zero(n,m)
    for j,r in enumerate((0,2,5)):i[r][j]=Q(1)
    p=[list(row) for row in zip(*i)]
    delta1=zero(n,n)
    delta1[2][0],delta1[3][1],delta1[6][4]=Q(33),Q(14),Q(35)
    f0=[[Q(a==b) for b in range(n)] for a in range(n)];f0[3][4]=Q(13)
    f1=[[Q(17*(a==b)) for b in range(n)] for a in range(n)]
    s1=zero(n,n);s1[3][5],s1[0][2]=Q(19),Q(23)
    g1=add(f1,add(mul(d,s1),mul(s1,d)))
    g2=add(mul(delta1,s1),mul(s1,delta1))
    return wire({'coefficient':'Q[[t]]','topology':'uniform-t-adic-product',
        'degrees':[0,0,1,1,1,2,2],'H_degrees':[0,1,2],
        'd':d,'e':e,'i':i,'p':p,'h':h,'delta':[zero(n,n),delta1],
        'bond0':[f0],'bond':[f0,f1],'comparison_bond':[f0,g1,g2],
        'bond_homotopy':[zero(n,n),s1],'precision':3})


def build(freeze,freeze_hash):
    questions,answers=[],[]
    def put(qid,family,name,sort,payload,interface,status,proof,checks,**extra):
        questions.append({'id':qid,'family':family,'given':[entry(name,sort,payload)],
            'interface':interface,'names':[name],'checker_budget':2,**extra})
        answers.append({'id':qid,'expected_status':status,'proof':proof,
            'checks':checks,'requested_occurrences':[name]})
    rejected=[check(['certificate'],None),check(['events',0,'result','status'],'rejected')]

    for qid,mode,cap,status,count in (
        ('R01','forward',3,'constructed',1),
        ('R02','backward',3,'budget-stop',3),
        ('R03','backward',4,'constructed',4)):
        paths=([check(['result','candidates_tested'],count),check(['result','bijective_required'],True)]
               if status=='constructed' else [check(['certificate'],None),
                    check(['events',0,'result','status'],'budget-stop'),
                    check(['events',0,'result','value','candidates_tested'],count)])
        put(qid,'prescribed-three-cycle-equal-candidate-cap','ThreeCycle',
            'PrescribedComparisonInput',comparison_pair(mode,cap),'prescribed-comparison',status,
            'The named outgoing map is the identity on a three-set and demands the cycle (2,0,1); '
            'all pointwise choices are forced and the unique answer is bijective. Forward costs one table. '
            'Backward first exhausts three maps from the singleton H to Z, then needs one beta table. '
            'Thus cap3 separates construction from bounded stop; cap4 constructs. This counts tables, '
            'not coends, constraint scans, serialization or CPU.',paths,
            paired_comparison={'group':'three-cycle','shared_cap_pair':['R01','R02'],
                               'candidate_cap':cap,'scope':'complete row/map tables only'})
    put('R04','C3-naturality-obstruction','NoFixedPoint','PrescribedComparisonInput',
        c3_obstruction(),'prescribed-comparison','obstructed',
        'H is the identity C3 profunctor. The residual has three equivariant maps from the regular '
        'orbit to itself, found among27 complete functions. X is a fixed singleton; no map into '
        'the free three-orbit is equivariant. All three beta candidates fail, for30 charged tables. '
        'The obstruction is naturality, not empty pointwise target fibers.',
        [check(['result','candidates_tested'],30),check(['result','residual_candidates'],27),
         check(['result','pointwise_conflicts'],[])])

    points=[0,2,5,11,15]
    metric={'metric':[[abs(x-y) for y in points] for x in points],
            'partition':[0,1,2,1,3]}
    put('R05','five-point-graded-fold','FivePoint','MetricFoldInput',metric,'metric-fold','constructed',
        'Identifying2 and11 creates raw weights w(0,3)=15 and w(2,3)=10. Paths through '
        'the collapsed block reduce them to6 and7. All other displayed quotient distances '
        'already satisfy the shortest-path bounds. The outer-pair residual is9.',
        [check(['result','quotient_metric'],[['0','2','5','6'],['2','0','3','4'],
             ['5','3','0','7'],['6','4','7','0']]),check(['result','residual',0,4],'9'),
         check(['result','all_residuals_nonnegative'],True)])
    put('R06','metric-triangle-guard','NotMetric','MetricFoldInput',
        {'metric':[[0,1,4],[1,0,1],[4,1,0]],'partition':[0,1,2]},'metric-fold','no-certificate',
        'The supplied distance4 exceeds1+1. It is not a metric input; quotient repair does not '
        'authorize silently repairing the original metric.',rejected+
        [check(['events',0,'result','value','reason'],'triangle inequality')])
    put('R07','bounded-quotient-label-guard','HugeLabel','MetricFoldInput',
        {'metric':[[0]],'partition':[10**12]},'metric-fold','no-certificate',
        'A one-point quotient has only label0. The maximum-label guard must reject before '
        'materializing a range of the supplied trillion-sized label.',rejected+
        [check(['events',0,'result','value','reason'],'quotient label must be smaller than carrier size')])

    weights=[[0 if i==j else (i+1)**2+(j+1)**2+(i+1)*(j+1) for j in range(4)] for i in range(4)]
    leaves={'n':4,'leaves':[1],'weights':weights}
    put('R08','non-rank-one-leaf-weights','QuadraticEdges','LeafTreeInput',leaves,'leaf-tree','constructed',
        'The core vertices0,2,3 have weights13,21,37, so the core sum is '
        '13*21+13*37+21*37=1531. The attachment weights7,19,28 sum to54; the answer is82674. '
        'These edge weights are not supplied under a rank-one specialization. There are3^2=9 bases.',
        [check(['result','core_tree_value'],'1531'),check(['result','attachment_sums'],['54']),
         check(['result','factorized_value'],'82674'),check(['result','enumerated_basis_count'],9)])
    signed=deepcopy(leaves);signed['weights'][1][3]=signed['weights'][3][1]=-26
    put('R09','signed-leaf-cancellation','Cancellation','LeafTreeInput',signed,'leaf-tree','constructed',
        'The attachment sum7+19-26 vanishes although none of its terms is zero. The weighted '
        'polynomial specializes to zero, while the same9 underlying bases remain. A zero scalar '
        'value is not emptiness of the matroid basis set.',
        [check(['result','factorized_value'],'0'),check(['result','independent_enumeration_value'],'0'),
         check(['result','enumerated_basis_count'],9),check(['result','uniform_basis_count'],9)])
    invalid=deepcopy(leaves);invalid['leaves']=[0,1,2,3]
    put('R10','leaf-domain-guard','AllPrescribedLeaves','LeafTreeInput',invalid,'leaf-tree','no-certificate',
        'The interface requires a proper leaf set and nonempty core. All four vertices prescribed '
        'as leaves violates that input contract; this is a guard rejection rather than a theorem '
        'about every broader tree receiver.',rejected+
        [check(['events',0,'result','value','reason'],'proper distinct leaf set')])

    transport=scaled_transport()
    put('R11','scaled-nonzero-target-interchange','ScaledSevenBasis','FilteredRoosTransportInput',
        transport,'filtered-roos-transport','constructed',
        'The stage differential is3u->v on H and contractible pairs a->2b,c->5e. Perturbation '
        'scales H by1+11t and the contractible part by1+7t. Thus Q=(1+11t)e and '
        'K=(1-7t+49t^2)h modulo t^3. The bond c->13b yields KFK nonzero. '
        'The supplied S sends z to19t*b and v to23t*u, so both compressed and inclusion '
        'homotopies are nonzero. Full polynomial comparison-bond equality was constructed '
        'independently as g=f+DS+SD; no target constructor was called to obtain it.',
        [{'kind':'all_true','path':['result','strict_interchange']},
         check(['result','stage','e','coefficients',1,'nonzero_entries'],[[1,0,'33']]),
         check(['result','stage','h','coefficients',2,'nonzero_entries'],[[1,3,'49/2'],[4,6,'49/5']]),
         check(['result','nonzero_Roos_degree_minus_two'],True),
         check(['result','bond_homotopy','nonzero_compressed_homotopy'],True),
         check(['result','bond_homotopy','nonzero_inclusion_homotopy'],True)])
    bad_e=deepcopy(transport);bad_e['e'][1][0]='4'
    put('R12','nonzero-target-base-guard','WrongBaseTarget','FilteredRoosTransportInput',
        bad_e,'filtered-roos-transport','no-certificate',
        'Changing the retained target differential from3 to4 without changing d,i,p destroys '
        'd i=i e. A square-zero target alone is insufficient for a supplied contraction.',rejected+
        [check(['events',0,'result','value','reason'],'exact base chain identities')])
    bad_g=deepcopy(transport);bad_g['precision']=1
    bad_g['comparison_bond'][2][0][0]=str(Q(bad_g['comparison_bond'][2][0][0])+1)
    put('R13','all-degree-specified-homotopy-guard','HiddenBondDefect','FilteredRoosTransportInput',
        bad_g,'filtered-roos-transport','no-certificate',
        'At requested precision1 the added t^2 diagonal comparison-bond defect is invisible. '
        'Nevertheless exact_input must reject the full Q[t] equality g-f=DS+SD before jet reduction.',
        rejected+[check(['events',0,'result','value','reason'],'exact supplied bond-homotopy equality failed')])

    put('R14','named-input-abstention','AvailableMetric','MetricFoldInput',metric,'metric-fold','unresolved-input',
        'An existing metric packet cannot stand in for an absent requested occurrence. '
        'Conservative structured translation must abstain before invoking a receiver.',
        [check(['checker_calls'],0)],execution='translate',
        question={'interface':'metric-fold','inputs':['MissingMetric']})
    questions[-1]['names']=['MissingMetric'];answers[-1]['requested_occurrences']=['MissingMetric']

    exposure={'instance_timing':'fourteen payloads and keys authored after supplied Theory263 strategy freeze',
        'strategy_exposure':'author read receiver source, tests and the frozen wrapper before authoring',
        'author_exposure':'author implemented filtered/Roos transport and independently reviewed comparison/metric/leaf receivers',
        'family_exposure':'known mathematical lineages; no blind test or whole-lineage holdout',
        'correlation_groups':['R01/R02/R03','R05/R06/R07/R14','R08/R09/R10','R11/R12/R13'],
        'extra_naturality_family':'R04 uses C3 rather than the reviewed C2 fixture; not a new independent mechanism',
        'effective_independent_samples':'not estimated;14 cases are not14 independent mathematical families',
        'target_executed_before_question_key_freeze':False,
        'source_use':'no new literature; elementary finite action, metric, tree and cochain calculations'}
    return {'questions':{'schema':'Theory263IndependentHeldoutQuestions-v1',
        'strategy_freeze':'theory263-search-freeze.json','strategy_freeze_sha256':freeze_hash,
        'strategy_pins':freeze['pins'],'questions':questions,'exposure':exposure,
        'whole_lineage_holdout':False,'automatic_promotions':0},
      'key':{'schema':'Theory263IndependentHeldoutKey-v1','strategy_freeze_sha256':freeze_hash,
        'questions_path':'theory263-heldout-questions.json','answers':answers,'exposure':exposure,
        'authority':'independent elementary expectations, not receiver outputs',
        'scoring':{'guard_rejection':'no-certificate plus rejected event, not a mathematical impossibility',
            'budget_stop':'may carry no certificate; inspect receiver event for candidate count',
            'shared_cap_pair':'R01 forward and R02 backward both cap3; R03 reopens only backward to cap4',
            'candidate_cost_scope':'complete row/map tables; not equal CPU or serialization cost',
            'requested_object_identity_required':True},
        'whole_lineage_holdout':False,'automatic_promotions':0}}


if __name__=='__main__':
    raw=sys.stdin.read()
    print(json.dumps(build(json.loads(raw),hashlib.sha256(raw.encode()).hexdigest()),
                     sort_keys=True,separators=(',',':')))
