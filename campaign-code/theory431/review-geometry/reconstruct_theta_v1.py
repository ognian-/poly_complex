"""Independent exact automorphy plus direct Fourier checks of candidate products."""
from sage.all import *
from pathlib import Path
import hashlib,json,subprocess,time

ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent;G=ROOT/'campaign-code/theory431/geometry';started=time.time()
K=QuadraticField(-1,'ii');ii=K.gen();tg=(3+ii)/15;tf=3*ii
M=matrix(K,[[1,-2*tg],[18-6*ii,1]]);Q=matrix(K,[[-36+12*ii,-2],[-2,4*tg]])
tau=matrix(K,[[tg,4],[4,tf]]);Delta=diagonal_matrix(K,[1,9]);periods=[(vector(K,[1,0]),[9,2],[0,-2]),(vector(K,[tg,0]),[0,0],[1,0]),(vector(K,[0,1]),[0,1],[-2,0]),(vector(K,[0,tf]),[0,8],[-18,1])]
for j,(lam,mm,nn) in enumerate(periods):
    m=vector(K,mm);n=vector(K,nn);assert M*lam==Delta*m+tau*n
    lin=2*(lam*Q-n*M);const=lam*Q*lam-n*tau*n
    expected=vector(K,[0,0]) if j in [0,2] else vector(K,[-18,0] if j==1 else [0,-18])
    assert lin==expected and (sum(mm)+sum(nn))%2==1
    correction=const+(9*tg if j==1 else 9*tf if j==3 else 0);assert correction/2 in ZZ
q=vector(K,[QQ(1)/9,2*tf/9]);m=vector(K,[1,2]);n=vector(K,[-4,0])
assert M*q==Delta*m+tau*n and 2*(q*Q-n*M)==vector(K,[0,-4])
assert q*Q*q-n*tau*n==-4-4*tf/9
# The odd characteristic phase forces offset4: exp(pi*i*(1-1/9))=zeta9^4.
assert QQ(1)/2-QQ(1)/18==QQ(4)/9

CC=ComplexField(300);I=CC.gen();PI=CC.pi();tgc=(3+I)/15;tfc=3*I;u=CC(QQ(7)/100,QQ(1)/200);v=CC(QQ(11)/100,-QQ(1)/100)
z18=(PI*I/9).exp();z9=z18*z18
def theta(alpha,beta,z,t):
    alpha=CC(alpha);beta=CC(beta);z=CC(z);t=CC(t)
    return sum((PI*I*(m+alpha)**2*t+2*PI*I*(m+alpha)*(z+beta)).exp() for m in range(-24,25))
def one(d,a,odd,z,t):return theta((QQ(a)+QQ(odd)/2)/d,QQ(odd)/2,d*z,d*t)
def section(n,a,b,z=u,w=v,offset=None):
    d=9*n;odd=n%2;offset=4*odd if offset is None else offset
    return sum(z9**(r*(a+offset))*one(d,a,odd,z,tgc)*one(d,(b+2*n*r)%d,odd,w,tfc) for r in range(9))
def target(n,A,B):
    d=18*n
    return sum(z9**(r*A)*one(d,A,0,u,tgc)*one(d,(B+4*n*r)%d,0,v,tfc) for r in range(9))
def coefficient_locals(n):
    d=18*n;out={f'g{j}':theta(QQ(j)/d,0,0,d*tgc) for j in range(9*n+1)}
    out.update({f'f{j}':theta(QQ(j)/d,0,0,d*tfc) for j in range(9*n+1)})
    out['z18']=z18;out['z'+str(d)]=(2*PI*I/d).exp();out['zeta'+str(d)]=(2*PI*I/d).exp()
    return out
data=json.loads((G/'theta-actual-descent-output-v1.json').read_text());locals1=coefficient_locals(1)
S=[section(1,a,0) for a in range(9)];U={(A,B):target(1,A,B) for A in range(18) for B in range(2)};errors=[]
for row in data['all81_final_products']:
    actual=S[row['a']]*S[row['c']];computed=sum(sage_eval(expr,locals=locals1)*U[A,B] for A,B,expr in row['invariant_coefficients'])
    error=abs(computed-actual)/max(CC(1).real(),abs(actual));assert error<10**-65,(row['a'],row['c'],error);errors.append(error)
multiplier=-( -4*PI*I*tfc/9-4*PI*I*v).exp()
good=section(1,3,0,u+QQ(1)/9,v+2*tfc/9);assert abs(good-multiplier*S[3])/max(1,abs(good))<10**-65
bad=section(1,3,0,offset=0);badshift=section(1,3,0,u+QQ(1)/9,v+2*tfc/9,offset=0);hostile=abs(badshift-multiplier*bad)/max(1,abs(badshift));assert hostile>QQ(1)/10**8

# Actual CLI execution at previously untested n3 and n4, and extra strict requests.
cli=[]
for n,a,b,c,d in [(3,7,2,20,1),(4,21,3,9,2)]:
    request={'receiver':'central-graph-divisor-h2-canonical-cyclic9','tensor_power':n,'left':[a,b],'right':[c,d]};rp=D/f'theta-n{n}-request-v1.json';rp.write_text(json.dumps(request)+'\n')
    proc=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(G/'theta_descent_service_v1.py'),str(rp)],cwd=ROOT,capture_output=True,text=True)
    (D/f'theta-n{n}-cli-v1.json').write_text(proc.stdout);(D/f'theta-n{n}-stderr-v1.txt').write_text(proc.stderr);assert proc.returncode==0,proc.stderr
    result=json.loads(proc.stdout);assert result['status']=='PASS';loc=coefficient_locals(n)
    actual=section(n,a,b)*section(n,c,d);computed=sum(sage_eval(row['coefficient'],locals=loc)*target(n,*row['target_section']) for row in result['coefficients']);err=abs(computed-actual)/max(1,abs(actual));assert err<10**-65
    cli.append({'power':n,'returncode':proc.returncode,'numeric_relative_residual':str(err),'changed_request':request,'independent_direct_Fourier_check':True})
hostiles=[('nonfinite','{"receiver":"central-graph-divisor-h2-canonical-cyclic9","tensor_power":NaN,"left":[0,0],"right":[0,0]}'),('extra-key',json.dumps(dict(request,extra=True))),('boolean-index',json.dumps(dict(request,left=[True,0]))),('power-five',json.dumps(dict(request,tensor_power=5))),('wrong-shape','[]')]
for label,body in hostiles:
    rp=D/f'theta-hostile-{label}-request-v1.json';rp.write_text(body+'\n');proc=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(G/'theta_descent_service_v1.py'),str(rp)],cwd=ROOT,capture_output=True,text=True);result=json.loads(proc.stdout);assert proc.returncode==2 and result['status']=='REJECTED';cli.append({'hostile':label,'returncode':proc.returncode,'status':result['status'],'reason':result['reason']});(D/f'theta-hostile-{label}-cli-v1.json').write_text(proc.stdout)
out={'schema':'Theory431IndependentThetaReview-v1','status':'PASS','exact_automorphy_periods':4,'exact_kernel_lattice_and_gauge':True,'canonical_clock_offset':4,'all81_direct_Fourier_checks':True,'largest_normalized_residual':str(max(errors)),'wrong_offset_hostile_residual':str(hostile),'numerical_authority':'Independent 300-bit truncated Fourier diagnostic; this is not a certified analytic error bound. Exact automorphy algebra and the written exact addition reindexing supply the mathematical argument.','cli':cli,'no_algebraic_field_descent':True,'seconds':time.time()-started,'automatic_promotions':0}
(D/'theta-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent theta',time.time()-started)
