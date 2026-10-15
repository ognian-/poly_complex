from common420_v1 import *
from test_services_v1 import execute
from fractions import Fraction as Q
def main():
 rows=[]
 q=read(D/'requests/selected-laplace-changed-v1.json');q['s_imag']='1/3';p=put('requests/selected-laplace-conjugate-v1.json',q);r=execute(dict(family='selected-laplace',label='conjugate',input=p,expected_success=True));assert r['passed'];a=read(D/'responses/selected-laplace-changed-v1.json');b=read(r['response']['path'])
 def overlap(x,y):return max(Q(x[0]),Q(y[0]))<=min(Q(x[1]),Q(y[1]))
 assert overlap(a['real_interval'],b['real_interval'])and overlap(a['imag_interval'],[-Q(b['imag_interval'][1]),-Q(b['imag_interval'][0])]);rows.append(dict(check='conjugation of same selected law',case=r,passed=True))
 q=read(D/'requests/adaptive-cech-fv-changed-v1.json');q['precision']=5;p=put('requests/adaptive-cech-fv-reduction-v1.json',q);r=execute(dict(family='adaptive-cech-fv',label='reduction',input=p,expected_success=True));assert r['passed'];a=read(D/'responses/adaptive-cech-fv-changed-v1.json');b=read(r['response']['path']);assert all([[x%243 for x in row]for row in a[k]]==b[k]for k in ['F','V']);rows.append(dict(check='same original J7 precision7 reduced to5',case=r,passed=True))
 a=read(D/'responses/conditional-entropy-positive-v1.json');b=read(D/'responses/conditional-entropy-changed-v1.json');assert a['request']['mix']!=b['request']['mix']and a['entropy']!=b['entropy'];rows.append(dict(check='changed entropy mixing is actually computed',inputs=[pin(D/'requests/conditional-entropy-positive-v1.json'),pin(D/'requests/conditional-entropy-changed-v1.json')],passed=True))
 put('mathematical-contract-checks-v1.json',dict(schema='Theory420ChangedInputConsistency-v1',status='PASS',rows=rows,not_a_replacement_for_written_math_review=True,automatic_promotions=0));print('PASS conjugation, precision reduction, actual changed entropy')
if __name__=='__main__':main()
