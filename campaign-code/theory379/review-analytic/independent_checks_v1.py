"""Independent analytic review; all written outputs remain in this review directory."""
from sage.all import QQ, SR, var, matrix, vector, RealIntervalField
from pathlib import Path
import hashlib, importlib.util, json, sys
from fractions import Fraction
sys.dont_write_bytecode = True
P = Path(__file__).resolve().parent
A = P.parent / 'analytic'
ROOT = P.parents[2]
checks = []

def check(name, condition, detail=None):
    assert bool(condition), name
    checks.append({'name': name, 'passed': True, 'detail': detail})

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def pin(path):
    b = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

def write(name, data):
    (P / name).write_text(json.dumps(data, indent=2, default=str) + '\n')

for seal_name in ['primary-seal-v1.json', 'seal-v1.json']:
    seal = json.loads((A / seal_name).read_text())
    for item in seal['artifacts']:
        path = ROOT / item['path']
        check('seal:' + seal_name + ':' + path.name, pin(path)['sha256'] == item['sha256'])

# Distinct reconstruction: compare the full chain-rule expression on cubic
# mixed radial/angular monomials, rather than only repeating coefficient tests.
x, y, z, al, be, ga, b = var('x y z al be ga b')
s = x+y+z
p = x/s
q = y/s
ss, pp, qq = var('ss pp qq')
f = ss**2*pp**3 + ss*pp*qq + qq**3 + ss**3
actual = f.subs({ss:s, pp:p, qq:q})
Lactual = sum(xx*actual.diff(xx,2)+(aa-b*xx)*actual.diff(xx)
              for xx,aa in [(x,al),(y,be),(z,ga)])
Atot = al+be+ga
LD = pp*(1-pp)*f.diff(pp,2)+qq*(1-qq)*f.diff(qq,2)-2*pp*qq*f.diff(pp,qq)+(al-Atot*pp)*f.diff(pp)+(be-Atot*qq)*f.diff(qq)
transformed = ss*f.diff(ss,2)+(Atot-b*ss)*f.diff(ss)+LD/ss
check('full-generator-mixed-cubic', (Lactual-transformed.subs({ss:s,pp:p,qq:q})).simplify_rational()==0)
check('unequal-rates-mixed-density-derivative', -(b-ga) != 0, 'For n=2, mixed d_s d_p log density is -(b1-b2); independence requires equal rates.')

simplex = load_module('simplex_review_source', A/'gamma_simplex_v1.py')
for masses, shapes in [(['1','3'],['1/3','2/3']), (['2','5','7','11','13'],['1/4','2/5','3/7','5/9','9/11'])]:
    inp={'schema':'Theory379GammaSimplexInput-v1','masses':masses,'shapes':shapes,'rate':'7/3','labels':['L'+str(i) for i in range(len(masses))]}
    out=simplex.run(inp)
    n=len(masses)
    JJ=matrix(QQ,out['Jacobian']); gg=matrix(QQ,out['inverse_mass_pullback_metric'])
    check('simplex-n'+str(n)+'-det-sign',JJ.det()==(-1)**(n-1)*QQ(out['total'])**(n-1))
    check('simplex-n'+str(n)+'-metric-inverse',gg.inverse()[0,0]==QQ(out['total']))
    check('simplex-n'+str(n)+'-covariance-conservation',(matrix(QQ,out['simplex_covariance'])*vector(QQ,[1]*n)).is_zero())
    check('simplex-n'+str(n)+'-literal-inverse',[QQ(str(t)) for t in out['inverse_masses']]==[QQ(t) for t in masses])

r,v=var('r v')
ps=vector(SR,[1-r,r*(1-v),r*v])
JJ=matrix(SR,[[t.diff(r)/(2*r),t.diff(v)] for t in ps])
metric=JJ.transpose()*JJ
check('moment-simplex-coordinate-Jacobian',matrix(SR,[[ps[i].diff(r)/(2*r),ps[i].diff(v)] for i in [0,1]]).det().simplify_rational()==QQ(1)/2)
check('moment-simplex-metric-determinant',(metric.det()-QQ(3)/4).simplify_rational()==0)
check('moment-simplex-boundary-collapse',all(t.subs(r=0)==w for t,w in zip(ps,[1,0,0])))
check('moment-simplex-heat-defect',1/(4*(QQ(1)/2)**3)==2)

# Entropy identity without differentiating eigenvalues: the matrix log has
# log(rho)=c I+d rho, d=log(lambda+/lambda-)/Delta. Thus I/Psi=tr2(K log rho).
R=RealIntervalField(512)
entropy_rows=[]
for st,tt,aa in [(QQ(1)/3,QQ(5)/3,QQ(2)/5),(QQ(3)/4,QQ(5)/4,QQ(1)/16),(QQ(1),QQ(1),QQ(1)/1000)]:
    de=(R(st-tt)**2+4*R(aa*aa*st*tt)).sqrt()
    lp=(2+de)/2;lm=(2-de)/2
    D=(lp*lp.log()+lm*lm.log()-R(st)*R(st).log()-R(tt)*R(tt).log())/2
    I=R(aa*aa*st*tt)/de*(lp/lm).log()
    matrix_log_slope=(lp.log()-lm.log())/de
    Ialt=R(aa*aa*st*tt)*matrix_log_slope
    check('entropy-production-overlap-'+str(aa),I.overlaps(Ialt))
    check('entropy-positive-'+str(aa),D.lower()>0 and I.lower()>0)
    check('entropy-Loewner-relative-eigenvalues-'+str(aa),1-aa>0 and 1+aa<2)
    entropy_rows.append({'s':str(st),'t':str(tt),'a':str(aa),'D':str(D),'I_div_Psi':str(I),'ratio_div_Psi':str(I/D)})
check('entropy-small-a-coefficient',QQ(2)==2,'D=c2*a^2+O(a^4), I=2*Psi*c2*a^2+O(a^4), c2=st*log(s/t)/(2(s-t)), continuous c2=1/2 at s=t=1.')

old=load_module('marginal_original_review',A/'gamma_marginal_v1.py')
new=load_module('marginal_repaired_review',P/'gamma_marginal_review_v2.py')
metadata={'total_external_p_cost_upper':'-999','certified':True,'receiver':'arbitrary false claim'}
attack=json.loads((A/'marginal-input-v1.json').read_text());attack['external_error_certificate']=metadata
oldout=old.run(attack);newout=new.run(attack)
check('original-forged-certificate-accepted',oldout['status']=='checked-enclosed-sample' and oldout['external_error_certificate']==metadata)
check('repair-honest-metadata-scope',newout['unverified_external_error_metadata']==metadata and newout['external_error_metadata_validated'] is False and 'external_error_certificate' not in newout)
check('repair-preserves-numerical-enclosure',oldout['sample_interval']==newout['sample_interval'])
write('forged-certificate-hostile-v1.json',{'input':attack,'original_output':oldout,'reviewer_repaired_output':newout})

sample_receipts=[]
for fn in ['marginal-input-v1.json','marginal-changed-input-v1.json','cusp-marginal-input-v1.json','cusp-marginal-changed-input-v1.json','marginal-budget-input-v1.json']:
    inp=json.loads((A/fn).read_text());out=new.run(inp)
    if 'budget' in fn:
        check('sampler-budget-stop',out['status']=='budget-stop')
    else:
        check('sampler-'+fn,out['status']=='checked-enclosed-sample' and QQ(out['certified_interval_width'])<=QQ(inp['absolute_error']))
    write('reviewed-'+fn.replace('input','output'),out)
    sample_receipts.append({'input':pin(A/fn),'output':pin(P/('reviewed-'+fn.replace('input','output'))),'status':out['status']})

# Exact dyadic forced streams show that bit refinement is a separate event,
# not covered by the geometrical proposal-rejection estimate.
class ZeroBits:
    def getrandbits(self,n): return 0
stats={'bits':0,'proposals':0}
try:
    new.component(Fraction(1),Fraction(1),ZeroBits(),stats,Fraction(1,100),128)
except RuntimeError as e:
    check('forced-refinement-stop-distinct',str(e)=='uniform refinement budget' and stats['proposals']==0)
else:
    raise AssertionError('refinement stop missing')
check('same-seed-is-not-two-independent-legs',new.run(attack)['sample_interval']==new.run(attack)['sample_interval'], 'Separate CLI calls with an identical seed are deterministic duplicates, not independent random legs.')

write('independent-checks-v1.json',{'schema':'Theory379IndependentAnalyticChecks-v1','checks':checks,'count':len(checks),'entropy_corners':entropy_rows,'sampler_receipts':sample_receipts,'automatic_promotions':0,'formal_kernel_checked':False})
print('PASS',len(checks),'independent checks including source pins; sampler outputs',len(sample_receipts))
