from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import json,gzip,ast,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;T=D/'trajectory'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def h(x):return sha256(canonical(x)).hexdigest()
checks=[]
def need(ok,name):
 if not ok:raise ValueError(name)
 checks.append(dict(name=name,status='PASS'))
x=json.loads((T/'evaluation-v1.json').read_text());frozen=json.loads((T/'prospective-cases-v1.json').read_text());cases={c['id']:c for c in frozen['cases']}
for policy,row in x['policy_results'].items():
 need(row['allocated_checker_budget']==24 and row['actual_checker_calls']==20,policy+' independently summed budget')
 need(len(row['outcomes'])==17,policy+' complete case vector')
 for o in row['outcomes']:
  p=o['trace'];need(pin(p['path'])==p,policy+' '+o['case']+' exacttrace')
  trace=json.loads(gzip.decompress((R/p['path']).read_bytes()))
  need(h(trace['initial_state'])==trace['initial_state_hash']and h(trace['final_state'])==trace['final_state_hash'],policy+' '+o['case']+' statehashes')
  need(trace['initial_state']['literal_input']==cases[o['case']]['literal_input'],policy+' '+o['case']+' frozeninput')
  need(trace['final_state']['terminal_class']==cases[o['case']]['expected_terminal']==o['terminal_class'],policy+' '+o['case']+' actualterminal')
  need(trace['checker_calls']==o['checker_calls']<=o['checker_budget']==trace['checker_budget'],policy+' '+o['case']+' guardbudget')
  need(len(trace['gate_records'])==8 and len(set(trace['proposal_order']))==8 and trace['all_proposals_retained'],policy+' '+o['case']+' retainedalternatives')
# Independent arithmetic checks on the new literal requests, not owner fixture replay.
def result(case):
 o=next(o for o in x['policy_results']['typed-overlap']['outcomes']if o['case']==case);return json.loads(gzip.decompress((R/o['trace']['path']).read_bytes()))['transitions'][0]['result']['output']
g=result('gluing-changed-wrap');need(g['cell_count']==15 and g['shared_face_count']==3,'new addressed2cube15cells3shared')
need([int(g[k])for k in ['summed_lattice_index','relative_lattice_index','global_normal_average_lattice_index']]==[256,32,864],'2cube independently computed indices')
need([g[k]for k in ['summed_lattice_H0_image_index','relative_H0_image_index','global_normal_average_H0_image_index']]==[4,2,6],'2cubeH0indices')
need(g['local_full_average_glues']is False and g['integral_intersection_factor']==2,'sharedface obstruction retained')
c=result('chow-integral-quotient-separator');need(c['signed_curve_coefficients']==[-13,8]and 3*(-13)+5*8==c['source_theta_degree']==1,'retained signedTheta degree')
need(c['idempotent_with_requested_coefficients']is False and c['normalizing_coefficient']is None and c['unnormalized_square_multiplier']==2,'checked integral quotient is separator not promotion')
p=result('pb-changed-Markov');need(p['eigenbasis_rank']==4 and sum(map(F,p['leaf_masses']))==1 and len(p['eigenvalues'])==3,'PB finite positive4basis')
need(p['uniform16k_claim']is False,'canonical PB never16kcast')
a,b,c=map(F,['11/37','29/13','31/17']);q=result('gamma-changed-shared');need(F(q['covariance'])==a/((b-1)*(c-1))and F(q['cross_moment'])==a*(a+1)/((b-1)*(c-1)),'fresh Gamma exact crossmoment independent reconstruction')
need(q['marginal_second_moments_finite']==[True,False]and not q['physical_access_supplied'],'Gamma crosscovariance notL2orphysicalcast')
c=result('conduche-changed-long-cycle');need(c['cell_counts']==[336,762,432]and sum(c['diagonal_adjacency_components'])==336 and len(c['diagonal_adjacency_components'])==6,'Conduche changed actualcountsandphasepartition')
need(not c['literal_Farsi_product_irreducibility']and not c['original_G_attachment'],'Conduche missingglobalguards retained')
report=dict(schema='Theory391TrajectoryIndependentArithmeticValidation-v1',status='PASS',checks=checks,count=len(checks),evaluation=pin(T/'evaluation-v1.json'),prospective_cases=pin(T/'prospective-cases-v1.json'),authority='Independent exact trace/count/guard and changed arithmetic reconstruction; not full source theorem or new native admission.',automatic_promotions=0)
(D/'trajectory-validation-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
