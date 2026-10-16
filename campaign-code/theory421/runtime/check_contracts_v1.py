from common421_v1 import *
from fractions import Fraction

def main():
 rows=[]
 def add(name,ok,detail):
  assert ok,name;rows.append(dict(name=name,passed=True,detail=detail))
 ss=read(D/'service-tests-v2.json');add('all fresh invocations',all(x['expectation_met']for x in ss['cases']),dict(cases=len(ss['cases']),success=ss['success_count'],hostiles=ss['hostile_rejections'],refusals=ss['operational_refusals']))
 for r in ss['cases']:
  if r['actual_success']:
   o=read(r['response']['path']);add('authority-'+r['family']+'-'+r['label'],o['automatic_promotions']==0 and o['native_composable']is False and o['runtime_snapshot']['fresh_process'],o['runtime_snapshot'])
   if r['family']=='GEM-tail':
    bound=Fraction(o['tail_probability_upper']);budget=Fraction(o['request']['error_budget']);add('exact GEM budget-'+r['label'],0<=bound<=budget,dict(bound=str(bound),budget=str(budget),terms=o['terms'],authority='unconditional only'))
   if r['family']=='octic-marked-recipe':
    q=o['input'];c0,c1=map(Fraction,o['cycle_basis_coefficients']);data=read('campaign-code/theory421/root/octic-native-slice-output-v2.json');b=next(b for b in data['branches']if b['sigma']==q['sigma']and b['tau']==q['tau']);e,n=b['epsilon'],b['eta'];add('marked octic inverse-'+r['label'],8*(e*c0-n*c1)==Fraction(q['r']) and 8*(n*c0+e*c1)==Fraction(q['s']),dict(coefficients=o['cycle_basis_coefficients'],marked_class=o['marked_class'],branch=[q['sigma'],q['tau']]))
    group=o['projector']['group_exponents'];add('actual projector group-'+r['label'],len(group)==512 and len(set(map(tuple,group)))==512 and all((2*(z[2]+z[3])-z[0]-z[1])%8==0 for z in group),'512 literal subgroup actions plus the stated negative companion; no expanded Groebner basis claimed.')
 a=read(D/'responses/a5-cyclotomic-positive-v1.json');b=read(D/'responses/a5-cyclotomic-changed-v1.json');add('A5 requested precision compatibility',all((y-x)%3**a['precision']==0 for ra,rb in zip(a['sigma'],b['sigma'])for x,y in zip(ra,rb)),dict(precisions=[a['precision'],b['precision']],basis='same original integral Cech basis'))
 for name in ['positive','changed']:
  o=read(D/f'responses/moment-ternary-{name}-v1.json');add('moment arity-three only '+name,o['identity_tests']==216 and o['coefficient_ring']=='Z[1/2]',dict(g=o['g'],checks=o['identity_tests']))
 put('mathematical-contract-checks-v1.json',dict(schema='Theory421MathematicalContractChecks-v1',status='PASS',rows=rows,proofs_not_replaced_by_checks=True,automatic_promotions=0));print('PASS',len(rows),'contract checks')
if __name__=='__main__':main()
