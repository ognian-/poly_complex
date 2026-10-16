"""Independent source-to-receiver checks plus changed/hostile public evaluators."""
from sage.all import *
from pathlib import Path
import sys,json,hashlib,importlib.util,time,copy
import mpmath as mp
D=Path(__file__).resolve().parent;ROOT=D.parents[2];AD=ROOT/'campaign-code/theory427/analytic';sys.path.insert(0,str(AD));mp.mp.dps=65;beg=time.time();pins={};calls=[];math=[]
def pin(p):
    p=Path(p);pins[str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
def mod(name):
    p=AD/(name+'_v1.py');pin(p);sp=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
specs=[('octic_continuation','octic-continuation',{'sector':2,'start_t':'1/5','target_t':'1/3','terms':12}, {'target_t':'16'}),
('selected_normalizer','selected-normalizer',{'alpha':'3/2','s':'3/4','cutoff':12},{'selection_shape':'3/2'}),
('pd_choice_map','pd-choice-map',{'source_c':[1,1],'target_c':[1,2],'t_shift':1,'d_scale':2},{'d_scale':1}),
('entropy_domain','entropy-domain',{'level':7,'epsilon':'2/9'},{'ancilla':'nontracial'}),
('gamma_prefix_cost','gamma-prefix-cost',{'shape':'5/4','mesh_power':2,'bits':'1011001011010011001100101101010110010111010100110011001011010110'},{'shape':'0'}),
('af_energy','af-energy',{'level':7,'coefficient':'2/7'},{'level':9})]
results={}
for module,name,change,bad in specs:
    m=mod(module);p=AD/(name+'-request-v1.json');pin(p);req=json.loads(p.read_text());req.update(change)
    out=m.evaluate(req);assert out['status']=='PASS',(name,out['status']);results[name]=out
    (D/(name+'-changed-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n')
    rejected=False
    try:m.evaluate(dict(req,**bad))
    except ValueError:rejected=True
    assert rejected
    calls.append({'service':name,'invocation':'direct evaluator; independent changed input, not a claimed CLI','request':req,'changed_pass':True,'hostile':bad,'hostile_rejected':True})
    print('changed and hostile',name,'PASS',flush=True)
# Rebuild the Euler-beta source mechanism with direct real integration.
a=mp.mpf(1)/8;b=mp.mpf(2)/8;c=mp.mpf(7)/8;t=mp.mpf(1)/5;target=mp.mpf(1)/3
expect=lambda f:mp.quad(lambda v: f(v)*v**(b-1)*(1-v)**(c-b-1),[0,mp.mpf('.5'),1])/mp.beta(b,c-b)
# Endpoint-power transformation avoids quadrature loss at u=0; compare to the
# standard hypergeometric result with a conservative numerical tolerance.
J=expect(lambda u:(1+target*u)**(-a));Jdirect=mp.hyp2f1(a,b,c,-target)
assert abs(J-Jdirect)<mp.mpf('1e-16')
cov=expect(lambda u:-a*u/(1+t*u)*(1+t*u)**(-a))-expect(lambda u:-a*u/(1+t*u))*expect(lambda u:(1+t*u)**(-a))
assert cov>0
Jt=mp.hyp2f1(a,b,c,-t);h=target-t;N=12
poly=sum((-h)**j*mp.rf(a,j)*mp.rf(b,j)/mp.rf(c,j)/mp.factorial(j)*mp.hyp2f1(a+j,b+j,c+j,-t) for j in range(N))
rho=abs(h)/(1+t);tail=Jt*mp.rf(a,N)/mp.factorial(N)*rho**N/(1-rho)
assert abs(Jdirect-poly)<tail
math.append({'family':'period','Euler_integral_numeric_check_error':str(abs(J-Jdirect)),'changed_Taylor_actual_error':str(abs(Jdirect-poly)),'proved_tail':str(tail),'strict_covariance':str(cov),'proof':'u/(1+tu)<=1/(1+t); (a)_n/n! decreases for0<a<1; strict covariance follows from the double-integral difference formula.'})
# Reconstruct the Thorin exponent from its defining integral, independently
# of the author's Ci/Si evaluator, including hostile removal of its factor2.
alpha=mp.mpf(3)/2
for sv in [mp.mpf(1)/64,mp.mpf(3)/4,mp.mpf(13)]:
    q=3*sv/4;cc=mp.sqrt(q)
    raw=mp.quad(lambda y:mp.exp(-y)*mp.log(1+q/(y*y)),[0,1,mp.inf])
    ibp=mp.log(q)+2*mp.euler+2*mp.quad(lambda y:mp.exp(-y)*y/(y*y+q),[0,1,mp.inf])
    special=2*(mp.log(cc)+mp.euler-mp.cos(cc)*mp.ci(cc)-mp.sin(cc)*(mp.si(cc)-mp.pi/2))
    assert abs(raw-ibp)<mp.mpf('1e-55') and abs(raw-special)<mp.mpf('1e-55') and abs(raw-special/2)>mp.mpf('1e-3')
def LL(s):
    if not s:return mp.mpf(1)
    cc=mp.sqrt(3*s/4)
    return mp.exp(-alpha*2*(mp.log(cc)+mp.euler-mp.cos(cc)*mp.ci(cc)-mp.sin(cc)*(mp.si(cc)-mp.pi/2)))
nn=1-2/mp.pi*mp.quad(lambda u:LL(1+u*u)/(1+u*u),[0,1,4,12,mp.inf])
lo,hi=[QQ(x) for x in results['selected-normalizer']['actual_normalizer_interval']]
assert mp.mpf(str(lo.n(220)))<nn<mp.mpf(str(hi.n(220)))
math.append({'family':'half-Gamma','raw_Thorin_integral_checks':3,'independent_normalizer':str(nn),'inside_changed_certified_interval':True,'missing_factor2_hostile_rejected':True,'all_alpha_proof':'positive Tonelli and complete monotonicity; log(1+q/y^2)>=logq-2logy, no positive shape lower cutoff in the identity.'})
# The source polynomial Cartier map, transported to the actual quotient;
# different truncations explicitly show where smooth isomorphism fails.
cartier=[]
for n in [9,18,27,30]:
    F=GF(3);df=matrix(F,n,n)
    for j in range(1,n):df[j-1,j]=j
    h1=[j for j in range(n) if j%3==2]
    ci=matrix(F,len(h1),n)
    for j in range(n):
        exp=3*j+2
        if exp<n:ci[h1.index(exp),j]=1
    assert df.rank()==2*n//3 and ci.rank()==n//3 and ci.right_kernel().dimension()==2*n//3
    cartier.append({'truncation':n,'d_rank':int(df.rank()),'Cartier_rank':int(ci.rank()),'kernel':int(ci.right_kernel().dimension())})
math.append({'family':'PD-Cartier','changed_truncation_controls':cartier,'H1_scaling_signs':[int(GF(3)(2)**(3*j+3)) for j in range(9)],'guard':'Ordinary deRham quotient, not deRham-Witt; F3 avoids the source statement general-field Frobenius-linearity ambiguity.'})
# Independent noncommuting finite-trace logarithm variation on a positive
# density with reset expectation; proof extension is functional analytic.
hh=mp.matrix([[mp.mpf('1.1'),mp.mpf('.2')],[mp.mpf('.2'),mp.mpf('.9')]])
def logm(x):
    vals,U=mp.eigh(x);return U*mp.diag([mp.log(v) for v in vals])*U.T
Ah=hh-mp.eye(2);P0=sum((Ah*logm(hh))[i,i] for i in range(2))/2
def ent(time):
    ht=mp.eye(2)+mp.exp(-time)*(hh-mp.eye(2));p=ht*logm(ht);return sum(p[i,i] for i in range(2))/2
step=mp.mpf('1e-15');fd=(ent(step)-ent(-step))/(2*step)
assert abs(fd+P0)<mp.mpf('1e-28')
# Exact series comparison: sum 2^-j/j=log2 while sum1/j diverges.
math.append({'family':'entropy-and-AF','noncommuting_trace_derivative_error':str(abs(fd+P0)),'sparse_form_comparison':'sum2^-j/j=log2<infinity; graph comparison=sum1/j diverges','finite_ancilla_check_only':True,'infinite_ancilla_argument_reviewed':'uniform m,M bounds make log L2 Lipschitz and Taylor remainder quadratic in L2; trace cyclicity does not require hyperfinite approximation. E_n commutes with A, giving graph convergence.'})
# Probability-bin argument checked directly for shifted bins, including a
# bin straddling a coarse dyadic boundary. Expected exact-prefix length.
bins=[]
for lo,hi in [(QQ(7)/100,QQ(11)/100),(QQ(1)/3,QQ(2)/3),(QQ(1)/1000,QQ(1)/999)]:
    p=hi-lo;partial=RR(0)
    for n in range(0,35):
        cell=QQ(1)/2**n;first=ceil(lo/cell);last=floor(hi/cell)
        good=max(0,last-first)*cell;cross=1-good/p
        assert 0<=cross<=min(1,2*cell/p)
        partial+=RR(cross)
    bound=-log(RR(p),2)+4;assert partial<=bound
    bins.append({'length':str(p),'E_prefix_truncated35':str(partial),'bound':str(bound)})
math.append({'family':'source-bits','shifted_bins':bins,'guard':'The ideal exact-comparison stopping rule is bounded; the public quantile bracket procedure has finite precision/work caps, so no all-input source-bit or arithmetic-runtime guarantee for that implementation is inferred.'})
for p in [AD/'derivations-v1.md',AD/'advisory-v1.md',AD/'proposed-records-v1.json',AD/'seal-v1.json',AD/'source-read-receipts-v1.json']:
    pin(p)
receipt={'status':'PASS-BOUNDED-INDEPENDENT-RECONSTRUCTION','pins':pins,'service_calls':calls,'math':math,'runtime_seconds':time.time()-beg,'automatic_promotions':0}
(D/'independent-analytic-output-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Independent analytic source/receiver mathematics PASS',flush=True)
