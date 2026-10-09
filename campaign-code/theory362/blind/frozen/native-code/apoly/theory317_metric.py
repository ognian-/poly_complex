"""Two complete staged eliminations and an independent certified joint search."""
from fractions import Fraction as Q
from itertools import product
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
A=((48,-16,16),(-16,20,-10),(16,-10,25))
def energy(x):return sum(x[i]*A[i][j]*x[j] for i in range(3) for j in range(3))
def nearest(q):
    lo=q.numerator//q.denominator;c=[lo,lo+1];d=min(abs(Q(z)-q) for z in c)
    return [z for z in c if abs(Q(z)-q)==d]
def minimize(n,order):
    cand=set()
    if order=='x0-first':
        for r in range(3):
            for k in nearest((Q(7*n,22)-r)/3):
                x1=r+3*k
                for x0 in nearest(Q(x1-n,3)):cand.add((x0,x1,n))
    elif order=='x1-first':
        for r in range(5):
            for k in nearest((Q(-5*n,22)-r)/5):
                x0=r+5*k
                for x1 in nearest(Q(16*x0+10*n,20)):cand.add((x0,x1,n))
    elif order=='joint':
        center=[Q(-5*n,22),Q(7*n,22)];floor=[q.numerator//q.denominator for q in center]
        cand={(a,b,n) for a,b in product(*(range(k-3,k+4) for k in floor))}
    else:raise ValueError('declared elimination order')
    best=min(map(energy,cand));xs=sorted(x for x in cand if energy(x)==best)
    return {'minimum':best,'minimizers':[list(x) for x in xs],
      'continuous_minimum':str(Q(200*n*n,11)),'correction':str(Q(best)-Q(200*n*n,11))}
def receive_packet(p):
    if type(p) is not dict or set(p)!={'coefficient','receiver','boundary'}:raise ValueError('exact integer elimination packet')
    if p['coefficient']!='Z' or p['receiver']!='two-stage-native-integral-elimination':raise ValueError('declared Z lattice receiver')
    n=p['boundary']
    if type(n) is not int or abs(n).bit_length()>128:raise ValueError('bounded literal integer')
    a=minimize(n,'x0-first');b=minimize(n,'x1-first');j=minimize(n,'joint')
    assert a==b==j
    return {'schema':'NativeIteratedIntegralMinimum-v1','input':deepcopy(p),**a,
      'both_orders_agree':True,'congruence_period':22,'first_stage_moduli':[3,5],
      'automatic_promotions':0}
def fixture():return {'coefficient':'Z','receiver':'two-stage-native-integral-elimination','boundary':1}
def certificate():
    rows=[receive_packet({**fixture(),'boundary':r}) for r in range(22)]
    for n in range(-44,45):
        a=receive_packet({**fixture(),'boundary':n});b=receive_packet({**fixture(),'boundary':n+22})
        assert a['correction']==b['correction']
        assert sorted([[x[0]-5,x[1]+7,x[2]+22] for x in a['minimizers']])==b['minimizers']
        assert (a['correction']=='0')==(n%22==0)
    return {'schema':'Theory317IntegralElimination-v1','Gram':A,'residues':rows,
      'comparison_boundary_values':89,'zero_correction_index':22,'period_translation':[-5,7,22],
      'hostile_continuous_only_at_one':{'actual':rows[1],'incorrect_minimum':'200/11'},
      'authority':'written complete residue partition and exact finite companions','automatic_promotions':0}
if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory317_metric.py','sha256':file_sha(ROOT/'apoly/theory317_metric.py')}
    install('theory317-metric.json',json_data(out));print('PASS two complete integral elimination orders')
