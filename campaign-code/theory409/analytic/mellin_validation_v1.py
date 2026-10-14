"""Independent direct negative-moment quadrature and real public-parser hostile calls."""
from pathlib import Path
import json,subprocess,sys,re
import mpmath as m
D=Path(__file__).resolve().parent;m.mp.dps=45
u=m.mpf(5);w=-m.mpf(1)/3+m.j/2
# Direct Laplace integral, no log-Taylor coefficients, no analytic continuation subtraction.
def f(t):
 s=m.exp(t);z=m.sqrt(3*s)/2
 psi=m.log(z)+m.euler-m.cos(z)*m.ci(z)-m.sin(z)*(m.si(z)-m.pi/2)
 return m.exp(-w*t-u*psi)/m.gamma(-w)
v=m.quad(f,[-100,-30,-10,-3,0,2,4,7,12])
s=json.loads((D/'mellin-positive-output-v1.json').read_text())
nums=re.findall(r'\[([^ ]+) \+/- ([^\]]+)\]',s['central_ball'])
assert len(nums)==2
for j,x in enumerate([m.re(v),m.im(v)]):
 mid,displayradius=map(m.mpf,nums[j]);assert abs(x-mid)<displayradius+m.mpf(s['absolute_component_radius_upper'])
base=json.loads((D/'mellin-positive-input-v1.json').read_text());cases=[]
for name,raw in [('unknown',json.dumps(dict(base,extra=1))),('bool-order',json.dumps(dict(base,order=True))),('nonfinite',json.dumps(dict(base,u='NaN'))),('duplicate','{"u":"5",'+json.dumps(base)[1:])]:
 ip=D/f'mellin-hostile-{name}-input-v1.json';op=D/f'mellin-hostile-{name}-output-v1.json';ip.write_text(raw+'\n')
 p=subprocess.run([str(D.parents[2]/'campaign-code/theory361/run-python.sh'),str(D/'mellin_complex_v1.py'),str(ip)],text=True,capture_output=True)
 op.write_text(p.stdout);r=json.loads(p.stdout);assert p.returncode==2 and r['status']=='REJECT'
 cases.append({'name':name,'exit_code':p.returncode,'output':str(op.relative_to(D)),'result':r})
(D/'mellin-validation-output-v1.json').write_text(json.dumps({'schema':'Theory409ComplexMellinValidation-v1','independent_direct_negative_moment':{'value_real':str(m.re(v)),'value_imag':str(m.im(v)),'method':'45-digit mpmath direct Laplace quadrature on log(s) in[-100,12]; independent numerical consistency, not a rigorous enclosure','within_certified_service_enclosure':True},'public_hostiles':cases,'positive_changed_outputs':['mellin-positive-output-v1.json','mellin-changed-output-v1.json','mellin-continuation-output-v1.json'],'semantic_hostiles':['mellin-hostile-moment-output-v1.json','mellin-hostile-strip-output-v1.json'],'automatic_promotions':0},indent=2)+'\n')
print('PASS independent nonreal direct quadrature and four public parser hostiles')
