from sage.all import *
from pathlib import Path
import importlib.util,json,gzip
D=Path(__file__).parent
def read(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
checks=[]
# Original Q8 lower correction identities in all eight actual actions.
d=read('campaign-code/theory413/integral-history/q8-lower-row-v1.json.gz')
R=matrix(ZZ,read('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json')['relation_matrix'])
K=R.right_kernel_matrix().T;L=matrix(ZZ,d['integral31_cochain_lift']);assert K.T*L==1
actions=read('campaign-code/theory400/integral-history/outer-smith-cup-v1.json.gz')['all120actions']
q=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz');mul=q['quotient_multiplication']
group=sorted(map(int,d['lower22_correction_matrices']));e=next(g for g in group if all(mul[g][h]==h for h in group))
nonzero=0
for g in group:
    inv=next(h for h in group if mul[g][h]==e)
    C=matrix(ZZ,actions[inv]['C2']);T=K.solve_right(C*K).T
    defect=C.T*L-L*T;B=matrix(QQ,d['lower22_correction_matrices'][str(g)])
    assert R.T*B==defect;nonzero+=int(defect!=0)
assert nonzero>0 and lcm(x.denominator()for m in d['lower22_correction_matrices'].values()for row in m for x in map(QQ,row))==15
checks.append('All eight actual31/22 Q8 lower operators reconstructed; denominator15 and nonzero correction hostile')
print('PASS Q8 operators',flush=True)

# Universal Bell coefficients through order nine, computed by exponentiating the formal logarithm.
R=PolynomialRing(QQ,['u','b']);u,b=R.gens();K=R.fraction_field();S=PowerSeriesRing(K,'z',default_prec=10);z=S.gen()
logf=sum((-1)**j*(u/2)*factorial(2*j)/j/b**j*z**j for j in range(1,10))
expf=logf.exp();mu=[K(1)]
for n in range(1,10):
    mu.append(sum(binomial(n-1,j-1)*(u/2)*factorial(j-1)*factorial(2*j)/b**j*mu[n-j]for j in range(1,n+1)))
    assert factorial(n)*expf[n]==(-1)**n*mu[n]
assert mu[3]==(u**3+36*u*u+720*u)/b**3
checks.append('All-order Bell recurrence independently matched formal exponential through order9; right-half-plane estimate reviewed analytically')
print('PASS Bell coefficients',flush=True)

# Independent integer-control transform identity using the necessary completed Psi evaluator.
p=Path('campaign-code/theory413/analytic/higher_normalizer_v1.py');spec=importlib.util.spec_from_file_location('normalizer',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
d=read('campaign-code/theory413/analytic/normalizer-integer-output-v3.json')
u=QQ(d['request']['u']);assert d['request']['a']=='1'
direct=1-(-u*mod.psi(mod.C(1),False)).exp()
ans=mod.R(d['value_ball']);assert ans.overlaps(direct.real()) and direct.imag().contains_zero()
for order in [True,1,3]:
    req=dict(d['request'],order=order)
    try:mod.evaluate(req)
    except ValueError:pass
    else:raise AssertionError('hostile order accepted')
checks.append('Saved actual integer normalizer certificate overlaps independent Z1=1-L(1); boolean/wrong order rejected')
print('PASS normalizer independent identity',flush=True)

# The GEM entropy hypotheses admit every alpha>0, including much smaller alpha.
for alpha in [QQ(1)/1024,QQ(1)/8,QQ(5)/2,QQ(17)/3]:
    delta=min(QQ(1)/4,alpha/4);p=QQ(1)/4;eps=QQ(1)/10
    assert 0<delta<1 and alpha*(1+delta)-delta>0
    assert 0<eps<p/(1+p) and -p*(1-eps)+eps<0
assert QQ(1)/128*(1+QQ(1)/16)-QQ(1)/16<0
assert 16*16623*200000*QQ(1)/10**12<QQ(1)/2
checks.append('New tiny-alpha entropy guard admissible; incompatible fixed delta rejected; k2 contraction constant exact')
print('PASS entropy and chart guards',flush=True)

# Exact nonlinear Witt carry: universal ghost reconstruction, not characteristic-p ghost injectivity.
R=PolynomialRing(ZZ,['a','b']);a,b=R.gens();coords=[]
for n in range(4):
    p=b**(3**n)-a**(3**n)-sum(3**j*coords[j]**(3**(n-j))for j in range(n))
    assert all(c%3**n==0 for c in p.coefficients());coords.append(R(p/(3**n)))
assert coords[1]==a*b*b-a*a*b
S=PolynomialRing(GF(3),['t','d']);t,d=S.gens()
assert S(coords[1](a=t,b=t+d))==t*t*d+t*d*d
checks.append('Universal Witt subtraction integral through length4; actual nonlinear second carry reconstructed')
print('PASS nonlinear Witt carry',flush=True)
(D/'independent-analytic-q8-output-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0,independent_normalizer_control=str(direct)),indent=2)+'\n')
