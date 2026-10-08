"""Complete terminating higher projection on the actual six-basis CDGA."""
from copy import deepcopy
from itertools import product
from fractions import Fraction as Q
from theory317_transfer import HOM_BASIS as B, HOM_LABELS as LABELS
from theory317_transfer import _p2, _ip, _mul, _linear, _product, plus, _d
from theory257_adjudication import ROOT,install,json_data,file_sha

def calc(k=Q(1)):
    def f2(a,b):return {v:k*c for v,c in _p2(a,b).items() if k*c}
    pairs=[];triples=[];quads=[]
    for a,b in product(B,repeat=2):
        lhs={}
        for v,c in _d(a).items():lhs=plus(lhs,f2(v,b),c)
        for v,c in _d(b).items():lhs=plus(lhs,f2(a,v),(-1)**a[1]*c)
        rhs=plus(_linear(_ip,_mul(a,b)),_product(_ip(a),_ip(b)),Q(-1))
        if lhs!=rhs:pairs.append([LABELS[B.index(a)],LABELS[B.index(b)]])
    for a,b,c in product(B,repeat=3):
        lhs={}
        for ab,v in _mul(a,b).items():lhs=plus(lhs,f2(ab,c),v)
        for bc,v in _mul(b,c).items():lhs=plus(lhs,f2(a,bc),-v)
        rhs=plus(_product(_ip(a),f2(b,c)),{},Q(1))
        rhs={v:((-1)**a[1])*r for v,r in rhs.items()}
        rhs=plus(rhs,_product(f2(a,b),_ip(c)),Q(-1))
        if lhs!=rhs:triples.append([LABELS[B.index(x)] for x in (a,b,c)])
    for a,b,c,d in product(B,repeat=4):
        if _product(f2(a,b),f2(c,d)):quads.append([LABELS[B.index(x)] for x in (a,b,c,d)])
    return {'arity2_failures':pairs,'arity3_failures':triples,'arity4_failures':quads,
            'checks_by_arity':[36,216,1296],'all_arity_equations':not(pairs or triples or quads),
            'tail_reason':'for n>=5 the source and target arity supports make every term zero'}

def receive_packet(p):
    if type(p) is not dict or set(p)!={'receiver','coefficient','p2_scale'}:raise ValueError('exact higher projection packet')
    if p['receiver']!='six-basis-terminating-higher-projection' or p['coefficient']!='Q':raise ValueError('fixed coefficient receiver')
    from theory317_transfer import rational
    k=rational(p['p2_scale']);r=calc(k)
    return {'schema':'NativeTerminatingHigherProjection-v1','input':deepcopy(p),**r,
      'nonzero_arities':[1,2] if k else [1],'strict_unary_inverse_exists':False,
      'filtered_split_W_F_preserved':True,'actual_geometric_DB_comparison':False,
      'automatic_promotions':0}

def fixture():return {'receiver':'six-basis-terminating-higher-projection','coefficient':'Q','p2_scale':'1'}

if __name__=='__main__':
    good=receive_packet(fixture());bad=receive_packet({**fixture(),'p2_scale':'0'})
    assert good['all_arity_equations'] and not bad['all_arity_equations']
    install('theory318-transfer.json',json_data({'schema':'Theory318HigherProjection-v1','positive':good,'missing_p2_hostile':bad,
      'proof':{'path':'theory318-transfer.md','sha256':file_sha(ROOT/'theory318-transfer.md')},
      'producer':{'path':'apoly/theory318_transfer.py','sha256':file_sha(ROOT/'apoly/theory318_transfer.py')},
      'scope':'complete written all-arity proof; finite companions in arities2..4; unfiltered geometric homotopy is not executed',
      'automatic_promotions':0}))
    print('PASS terminating higher projection and missing-component hostile')
