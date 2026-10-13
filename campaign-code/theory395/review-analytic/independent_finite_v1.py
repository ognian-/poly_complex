"""Exact new cylinder, finite form, stopping, and strict service adversaries."""
from sage.all import QQ, AA, NumberField, PolynomialRing, matrix, vector
from fractions import Fraction
from pathlib import Path
from itertools import product
from math import prod
import json, subprocess

D=Path(__file__).parent
K=NumberField(PolynomialRing(QQ,'z').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lam=(67+r)/150;other=(67-r)/150
project=(Q-other*matrix.identity(K,2))/(lam-other);a=project*one;ell=mu*project
P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lam*a[i]));pi=vector(K,[ell[i]*a[i]/(mu*a) for i in range(2)])
assert all(sum(row)==1 for row in P.rows()) and pi*P==pi
def base(word):
    return K(1) if not word else pi[word[0]]*prod(P[i,j] for i,j in zip(word,word[1:]))
rows=[]
for n in [2,3,4]:
    B=C=n*n;H=B+n-1+C
    def alt(word):
        if len(word)<n:return sum(alt(word+tail) for tail in product(range(2),repeat=n-len(word)))
        first=word[:n]
        value=(mu*Q**B)[first[0]]*prod(Q[i,j] for i,j in zip(first,first[1:]))*(Q**C*one)[first[-1]]/(mu*(Q**H*one))
        return value*prod(P[word[j-1],word[j]] for j in range(n,len(word)))
    e=(4*QQ(3)**(-n*n)+4*QQ(3)**(-2*n*n)+2*QQ(3)**(-H))/(1-2*QQ(3)**(-H))
    assert 0<e<1
    words=list(product(range(2),repeat=6))
    assert sum(alt(w) for w in words)==1
    for w in words:
        assert abs(AA(alt(w)/base(w)-1))<=e
        assert alt(w)/base(w)==alt(w[:n])/base(w[:n])
    # The seven-factor comparison directly on every off-diagonal leaf pair.
    lower=(1-e)**2/(1+e)**5;upper=(1+e)**2/(1-e)**5
    leaves=list(product(range(2),repeat=4));edges=0
    for i,x in enumerate(leaves):
        for y in leaves[i+1:]:
            k=next(k for k in range(4) if x[k]!=y[k]);w=x[:k]
            def conductance(law):return law(x)*law(y)/(law(w)**3*law(w+(0,))*law(w+(1,)))
            ratio=conductance(alt)/conductance(base)
            assert lower<=AA(ratio)<=upper;edges+=1
    rows.append({'n':n,'depth6_cylinders':64,'depth4_pair_conductances':edges,'relative_error_bound':str(e),'all_cylinder_extension_and_form_checks':True})

# Independent pullback endpoints, with depth4 (primary used depth3).
event=[]
for k in range(36):
    mass_total=QQ(0)
    for bits in product(range(2),repeat=4):
        left=QQ(0);right=QQ(1)
        for bit in bits:
            split=(5*left+4*right)/9
            if bit==1:right=split
            else:left=split
        hleft=2*(k+left)/36-1;hright=2*(k+right)/36-1
        mass=(hright-hleft)/2
        expected=QQ(1)/36*prod(QQ(4)/9 if b else QQ(5)/9 for b in bits)
        assert mass==expected;mass_total+=mass
    assert mass_total==QQ(1)/36;event.append(str(mass_total))

# Enumerate complete finite stopping tree rather than the single undecided recursion.
a0=QQ(2)/3;active=[((),QQ(0),QQ(1))];accepted=[];tail=[]
for depth in range(1,13):
    new=[]
    for word,left,right in active:
        split=(5*left+4*right)/9
        for bit,lo,hi in [(1,left,split),(0,split,right)]:
            if hi<=a0:accepted.append((depth,word+(bit,),lo,hi))
            elif lo<a0:new.append((word+(bit,),lo,hi))
    active=new
    tail.append(sum(min(hi,a0)-lo for _,lo,hi in active)/a0)
original=json.loads(Path('campaign-code/theory395/analytic/restart-joint-output-v1.json').read_text())
assert all(str(t)==original['new_exact_decision_distribution'][i]['survival'] for i,t in enumerate(tail))

# Request parser and exact identity guards, independent beta moment formula.
service=Path('campaign-code/theory395/analytic/beta_ratio_service_v1.py')
valid={'schema':'Theory395BetaRatioRequest-v1','a':'13/17','b':'19/23','power':32,'primitives':['A','B'],'numerator':'A','denominator':['A','B'],'total':['A','B']}
cases=[('changed-valid',valid,0),('zero-power',{**valid,'power':0},0),('wrong-numerator',{**valid,'numerator':'B'},2),('extra-field',{**valid,'independence':True},2),('float-power',{**valid,'power':1.0},2),('negative-denominator',{**valid,'a':'1/-2'},2),('boolean-shape',{**valid,'a':True},2),('huge-shape',{**valid,'a':'101'},2),('wrong-total',{**valid,'total':['B','A']},2),('deep-wrong-top',[[valid]],2)]
requests=[]
for label,payload,status in cases:
    fp=D/(label+'-input-v1.json');fp.write_text(json.dumps(payload)+'\n')
    run=subprocess.run(['python3',str(service),'--input',str(fp)],capture_output=True,text=True,timeout=10)
    assert run.returncode==status,(label,run.stderr,run.stdout)
    got=json.loads(run.stdout)
    if status==0:
        av=Fraction(payload['a']);bv=Fraction(payload['b']);n=payload['power']
        expected=prod((av+j)/(av+bv+j) for j in range(n))
        assert Fraction(got['result']['moment'])==expected
    requests.append({'case':label,'exit':run.returncode,'result':got})
out={'schema':'Theory395IndependentFiniteAnalyticReview-v1','bulk':rows,'event_residual_depth4_cylinders':576,'event_marginals':event,'stopping_tree_depth':12,'stopping_tail_matches':True,'strict_service_calls':requests,'strict_service_scope':'Input labels assert independent Gamma primitives; the service checks the stated family and dependency schema, not physical independence or a native primitive producer.','all_checks_passed':True,'automatic_promotions':0}
(D/'finite-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('independent finite PASS: bulk192 deeper cylinders, 360 conductances, event576, strict service10')
