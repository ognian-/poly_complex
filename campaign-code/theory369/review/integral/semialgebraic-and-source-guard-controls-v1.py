from pathlib import Path
from itertools import combinations
import json, hashlib
import sympy as S

ROOT=Path('/home/ogi-agent/github/poly_complex')
HERE=ROOT/'campaign-code/theory369/review/integral'
x,b=S.symbols('x b', real=True)

def compile_graph(nodes, prefix):
    out={}; equations=[]; auxiliaries=[]
    for node in nodes:
        var=S.symbols(prefix+'_'+node['id'], real=True)
        args=[out[a] for a in node.get('args',[])]
        op=node['op']
        if op=='input': rhs=x
        elif op=='zero':rhs=S.Integer(0)
        elif op=='f':rhs=args[0]+args[0]**3
        elif op=='h':
            equations.append(S.Eq(var+var**3,args[0]));out[node['id']]=var;auxiliaries.append(var);continue
        elif op=='Mplus':rhs=args[0]+args[0]**3+args[1]
        elif op=='Sminus':
            v=S.symbols(prefix+'_'+node['id']+'_haux',real=True)
            auxiliaries.append(v);equations.append(S.Eq(v+v**3,args[1]));rhs=args[0]+args[0]**3-v
        else:raise ValueError('Rejected nondeclared operation: '+op)
        equations.append(S.Eq(var,rhs));out[node['id']]=var;auxiliaries.append(var)
    return dict(variables=[str(v)for v in auxiliaries],equations=[str(e)for e in equations],
                output=str(out[nodes[-1]['id']]),input='x',coefficient_field='Q',domain='R')

inputnode=dict(id='x',op='input')
zero=dict(id='c',op='zero')
T1=[inputnode,dict(id='hx',op='h',args=['x']),dict(id='fhx',op='f',args=['hx'])]
T2=[inputnode,zero,dict(id='mx0',op='Mplus',args=['x','c']),dict(id='hmx0',op='h',args=['mx0'])]
T3=T2[:-1]
U=[inputnode]
examples=[]
for name,T,result in [('f(h(x))=x',T1,'equal'),('h(Mplus(x,0))=x',T2,'equal'),('Mplus(x,0)!=x',T3,'unequal')]:
    gt=compile_graph(T,'T');gu=compile_graph(U,'U')
    formula=dict(op='exists-real',variables=['x']+gt['variables']+gu['variables'],
      conjunction=gt['equations']+gu['equations']+[f"({gt['output']}-{gu['output']})^2 > 0"])
    examples.append(dict(name=name,left_DAG=T,right_DAG=U,left_graph=gt,right_graph=gu,
                         existential_inequivalence_formula=formula,exact_result=result))
factor=(b-x)*(1+b*b+b*x+x*x)
assert S.expand(factor-(b+b**3-x-x**3))==0
assert S.expand(1+b*b+b*x+x*x-(1+(b+x/2)**2+3*x*x/4))==0
assert S.Integer(1)+S.Integer(1)**3==2
examples[0]['proof']='The h node equation a+a^3=x is literally the f node output equation; output_T-output_U=0.'
examples[1]['proof']='(b-x)*(1+(b+x/2)^2+3*x^2/4)=0; positive second factor forces b=x over R.'
examples[2]['counterexample']=dict(x=1,output_T=2,output_U=1,difference=1)
rejected=[]
for operation in ['exp','Log','LambertW','smooth_oracle']:
    try:compile_graph([inputnode,dict(id='bad',op=operation,args=['x'])],'bad')
    except ValueError:rejected.append(operation)
assert len(rejected)==4

# Actual source guard: F:[2]->[1] collapses a nonidentity edge to an identity.
objmap={0:0,1:0,2:1}
arrows=[(a,c)for a in range(3)for c in range(a,3)]
image=lambda a:(objmap[a[0]],objmap[a[1]])
nonidentity_to_identity=[a for a in arrows if a[0]!=a[1] and image(a)[0]==image(a)[1]]
assert nonidentity_to_identity==[(0,1)]
target_first=(0,0);target_second=(0,1);total=(0,2)
lifts=[]
for split in range(3):
    first=(0,split);second=(split,2)
    if image(first)==target_first and image(second)==target_second:lifts.append([first,second])
assert lifts==[[(0,0),(0,2)],[(0,1),(1,2)]]
source=ROOT/'../poly-assist/sources/arxiv/2609.29967v1/source/conduche.tex'
src=source.read_bytes()

receipt=dict(schema='Theory369SemialgebraicLanguageAndExactConducheGuard-v1',status='PASS',
 automatic_promotions=0,root_adjudication_required=True,
 scope='Fresh local probe after skeptical coverage feedback; no registered native adapter or broad-parent closure.',
 real_algebraic_DAG=dict(signature=['variable x','c=0','f(t)=t+t^3','h unique real inverse','Mplus(a,d)=f(a)+d','Sminus(a,d)=f(a)-h(d)'],
   Mplus_is_not_source_neutral_law_M=True,imported_foundation='Effective quantifier elimination/decidability of real closed fields over rational coefficients',
   general_solver_executed=False,graph_formula_compiler_executed=True,real_branch_uniqueness_proved=True,
   examples=examples,rejected_operations=rejected,
   broad_smooth_equality_or_elementary_generation_claim=False),
 Conduche_identity_and_unique_factorization_guard=dict(source=dict(path=str(source),sha256=hashlib.sha256(src).hexdigest(),bytes=len(src),read_lines=[1,35]),
   source_conditions_imported='Identity reflection and unique factorization; source higher basis-lifting theorem not imported.',
   carrier='F:[2]->[1], object map 0->0,1->0,2->1',
   nonidentity_arrow_with_identity_image=nonidentity_to_identity,
   chosen_composition='F(02)=identity_0 followed by target_arrow_01',two_distinct_lifts=lifts,
   actual_guard_rejected=True,original_higher_source_is_Conduche_claimed=False,
   higher_attachment_or_native_five_seven_filler_supplied=False),
 trajectory_receipt_qualification=dict(original_file='campaign-code/theory369/integral-history/integral-source-controls-receipt-v1.json',
   actual_method='hardcoded guard-label filtering of three named action fixtures',
   selected_two_valid_action_costs=[1,2],sum_costs=3,claimed_budget_number=2,
   interpretation='Two surviving action labels, not an equal resource-cost or installed checker comparison',
   actual_learned_model_or_training_or_equal_checker_budget_gain=False))
(HERE/'semialgebraic-and-source-guard-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print('PASS exact real-DAG formula compiler, two equality proofs/one inequality witness, forbidden-operation guards, Conduche identity/two-lift failure')
