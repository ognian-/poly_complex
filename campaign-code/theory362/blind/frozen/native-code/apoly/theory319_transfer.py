"""Suspended commutative shuffles for the actual terminating projection."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from theory317_transfer import HOM_BASIS as B,HOM_LABELS as LABELS,_p2,plus,rational
from theory318_transfer import calc
from theory257_adjudication import ROOT,install,json_data,file_sha

def shuffle(k=Q(1),wrong_sign=False):
    failures=[]
    for a,b in product(B,repeat=2):
        da,db=2*a[0]+a[1],2*b[0]+b[1]
        left={v:k*((-1)**da)*q for v,q in _p2(a,b).items() if k*q}
        exponent=da*db if wrong_sign else (da-1)*(db-1)
        right={v:k*((-1)**(db+exponent))*q for v,q in _p2(b,a).items() if k*q}
        residual=plus(left,right)
        if residual:failures.append({'inputs':[LABELS[B.index(a)],LABELS[B.index(b)]],
                                     'coefficient':str(next(iter(residual.values())))})
    return failures

def fixture():return {'receiver':'six-basis-suspended-commutative-projection','coefficient':'Q','p2_scale':'1'}

def receive_packet(p):
    if type(p) is not dict or set(p)!=set(fixture()):raise ValueError('exact suspended projection fields')
    if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q':raise ValueError('fixed rational coefficient CDGA')
    k=rational(p['p2_scale']);a=calc(k);bad=shuffle(k)
    return {'schema':'NativeCommutativeHigherProjection-v1','input':deepcopy(p),
      'suspended_shuffle_failures':bad,'shuffle_pairs_checked':36,'A_infinity':a,
      'C_infinity_morphism':a['all_arity_equations'] and not bad,
      'higher_shuffle_tail':'pn=0 for n>=3','unshifted_sign_hostile':shuffle(k,True),
      'geometric_filtered_homotopy_executed':False,'full_W_F_DB_comparison':False,'automatic_promotions':0}

if __name__=='__main__':
    r=receive_packet(fixture());assert r['C_infinity_morphism'];assert len(r['unshifted_sign_hostile'])==2
    b=receive_packet({**fixture(),'p2_scale':'0'});assert not b['C_infinity_morphism']
    install('theory319-transfer.json',json_data({'schema':'Theory319Transfer-v1','positive':r,'missing_p2':b,
       'proof':{'path':'theory319-transfer.md','sha256':file_sha(ROOT/'theory319-transfer.md')},
       'authority':'written C-infinity and filtered-geometric proofs; finite coefficient checks only executed',
       'automatic_promotions':0}))
    print('PASS suspended shuffles and forced higher coefficient')
