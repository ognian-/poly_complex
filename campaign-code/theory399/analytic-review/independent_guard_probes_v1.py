"""Changed public requests and independently implemented source-mechanism probes."""
from pathlib import Path
from fractions import Fraction as F
import json, subprocess, itertools, math, hashlib
O=Path(__file__).parent;D=O.parent/'analytic'
cert=json.loads((D/'six-scale-certificate-v1.json').read_text())
intervals=[list(map(F,v)) for v in cert['parameter_rectangle']]
base={'schema':'Theory399SixScaleRequest-v1','receiver':'literal-time5-Thorin-six-positive-BetaPrime-scales'}
rows=[]
def call(payload,expected):
    raw=payload if isinstance(payload,bytes) else json.dumps(payload).encode()
    p=subprocess.run(['python',str(D/'six_scale_service_v1.py')],input=raw,capture_output=True)
    assert (p.returncode==0)==expected,(raw,p.stderr)
    result=json.loads(p.stdout) if not p.returncode else p.stderr.decode().splitlines()[-1]
    rows.append({'request':raw.decode(errors='replace'),'expected_accept':expected,'exit':p.returncode,'result':result})
for corners in itertools.product([0,1],repeat=3):
    z=dict(base);z.update({k:str(v[a]) for k,v,a in zip(cert['parameter_names'],intervals,corners)});call(z,True)
for j in [1,3,7]:
    z=dict(base);z.update({k:str((j*a+(11-j)*b)/11) for k,(a,b) in zip(cert['parameter_names'],intervals)});call(z,True)
good=z
for key in cert['parameter_names']:
    bad=dict(good);a,b=intervals[cert['parameter_names'].index(key)];bad[key]=str(b+(b-a)/17);call(bad,False)
for v in [True,0.1,None,{},[],"+1","01","-0","1/01","2/2","1/0"," 1","1\n"]:
    bad=dict(good);bad['half']=v;call(bad,False)
for raw in [b'{"schema":"a","schema":"b"}',b'{"x":NaN}',b'[]',b'{}\x00',b' '*2049,json.dumps(good).encode()+b'{}']:
    call(raw,False)
out={'automatic_promotions':0,'public_service':rows}

# Different native logarithm implementation for changed digits/shapes; atanh bounds.
def ln_bounds(x,terms):
    n=0
    while x>2:x/=2;n+=1
    while x<1:x*=2;n-=1
    def series(y):
        t=(y-1)/(y+1);s=sum(2*t**(2*k+1)/(2*k+1) for k in range(terms))
        e=2*t**(2*terms+1)/((2*terms+1)*(1-t*t));return s,s+e
    a,b=series(x);c,d=series(F(2))
    return (a+n*c,b+n*d) if n>=0 else (a+n*d,b+n*c)
logs=[]
for digits,blocks in [(1,[0,2,1]),(6,[0,364,728,17,82]),(9,[19682,1])]:
    N=3**digits;lo=hi=F(0)
    for k in blocks:
        l,u=ln_bounds(F(2*k+1,2*N),36);lo-=u;hi-=l
    approx=sum(-math.log((k+.5)/N) for k in blocks)
    assert abs(float((lo+hi)/2)-approx)<1e-12
    logs.append({'digits':digits,'blocks':blocks,'enclosure':[str(lo),str(hi)],'W1_bound':len(blocks)*math.log(2*N)/N})
out['changed_integer_gamma']=logs
carry=[]
for n in [2,5,11]:
    loss=0
    for a,b,c in itertools.product(range(n),repeat=3):
        k1,r1=divmod(a+b,n);k2,r2=divmod(r1+c,n)
        assert r2+n*(k1+k2)==a+b+c
        loss+=bool(r2+n*k2!=a+b+c)
    carry.append({'base':n,'triples':n**3,'second_carry_only_fails':loss})
out['carry_source_changed_integer_bases']=carry

# Entropy identity at changed ranks/rates; derivative computed independently by eigenvalue differentiation.
ent=[]
for d,rate,t in [(3,5,.07),(17,2,.2),(31,11,.01)]:
    q=math.exp(-rate*t);a=(1+(d-1)*q)/d;b=(1-q)/d
    entropy=a*math.log(d*a)+(d-1)*b*math.log(d*b)
    ap=-(d-1)*rate*q/d;bp=rate*q/d
    minus_derivative=-ap*(1+math.log(d*a))-(d-1)*bp*(1+math.log(d*b))
    I=rate*(d-1)*q/d*math.log(a/b)
    assert abs(I-minus_derivative)<1e-12 and 0<entropy<math.log(d)
    ent.append({'rank':d,'rate':rate,'time':t,'entropy':entropy,'production':I,'derivative_residual':I-minus_derivative})
out['reducing_corner_changed_receivers']=ent

# The actual shifted identity is reconstructed abstractly in review-v1.md;
# finite polynomial substitutions cannot establish a Witt topological claim.
out['unbounded_adjoint_counterexample']={'Hilbert':'ell2(N)','T':'T e_n=i n e_n, Dom T={x:sum n²|x_n|²<infinity}','J':'J(c)=c e_1','Pi':'I','left':'(TJ)* defined everywhere, (TJ)*x=-i x_1','right':'-J*T initially defined only on Dom T','witness':'x_n=1/n lies in ell2 but not Dom T; left exists, right operator domain excludes it','repair':'Equality on Dom T and equality after taking bounded extension; require closure/domain declaration for full operators.'}
out['contact_independent_labels']={'next_toral_labels':[(a,b) for a,b in itertools.product(range(-8,9),repeat=2) if a*a+b*b==17],'crossing':math.sqrt(17-1/(2*math.pi)),'next_crossing_after_rank10':math.sqrt(18-1/(2*math.pi)),'rank10':10}
out['source_pdf_digests']=[]
for r in json.loads((D/'external-source-read-pins-v1.json').read_text()):
    b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'];out['source_pdf_digests'].append(r)
(O/'independent-guard-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Changed public requests',len(rows),'native/source guards, entropy identity, and PDF pins passed')
