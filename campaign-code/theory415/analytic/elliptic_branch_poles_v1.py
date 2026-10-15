"""Exact second-kind reduction on the fixed Eplus, including all branch poles."""
from sage.all import QQ, PolynomialRing
from pathlib import Path
import json,sys,re
P=PolynomialRing(QQ,'U'); U=P.gen(); Q=QQ(4)/3*U**3+9*U**2-6*U+1
def rat(s):
    if type(s) is not str or len(s)>100 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s) is None: raise ValueError('canonical rational required')
    x=QQ(s)
    if str(x)!=s: raise ValueError('reduced rational required')
    return x
def unique(xs):
    d={}
    for k,v in xs:
        if k in d: raise ValueError('duplicate key')
        d[k]=v
    return d
def reduce(A,m):
    original=A; primitive=P.fraction_field()(0); steps=[]
    for k in range(m,0,-1):
        C=(QQ(1)/2-k)*Q.derivative()
        R=(A*C.inverse_mod(Q))%Q
        numerator=A-(Q*R.derivative()+(QQ(1)/2-k)*Q.derivative()*R)
        A,rem=numerator.quo_rem(Q); assert rem==0
        primitive+=R/Q**k; steps.append({'pole_order':k,'R':list(map(str,R.list()))})
    while A.degree()>=2:
        n=A.degree()-2; R=A.leading_coefficient()/(QQ(4)*n/3+2)*U**n
        A-=Q*R.derivative()+Q.derivative()*R/2; primitive+=R
    a=A[0];b=A[1]
    assert original/Q**m == a+b*U+Q*primitive.derivative()+Q.derivative()*primitive/2
    return a,b,primitive,steps
def evaluate(req):
    if type(req) is not dict or set(req)!={'schema','receiver','numerator','pole_order'} or req['schema']!='Theory415EplusBranchPoleRequest-v1' or req['receiver']!='fixed-Eplus-V2=4/3U3+9U2-6U+1': raise ValueError('strict fixed Eplus request required')
    cs=req['numerator']; m=req['pole_order']
    if type(cs) is not list or not 1<=len(cs)<=33 or type(m) is not int or not 0<=m<=8: raise ValueError('degree <=32 and integer pole order 0..8 required')
    c=list(map(rat,cs))
    if len(c)>1 and c[-1]==0: raise ValueError('no trailing zero')
    a,b,R,steps=reduce(P(c),m)
    return {'schema':'Theory415EplusBranchPoleOutput-v1','status':'PASS','request':req,'omega_coefficient':str(a),'eta_coefficient':str(b),'primitive_numerator':list(map(str,R.numerator().list())),'primitive_denominator':list(map(str,R.denominator().list())),'primitive':'V times the displayed rational function of U','pole_reduction_steps':steps,'exact_identity_checked':True,'meromorphically_exact':a==0 and b==0,'residue_guard':'Only poles above roots of Q and infinity. Local parity proves every residue zero. Arbitrary other poles are outside this interface.','exactness_authority':'Written reduction and the previously proved cup(omega,eta)=3; no period coincidence inference.','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
    try:
        if len(sys.argv)!=2: raise ValueError('one request file required')
        p=Path(sys.argv[1])
        if p.stat().st_size>8192: raise ValueError('oversized request')
        print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
    except (ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
