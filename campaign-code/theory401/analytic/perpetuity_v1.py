"""Original time-five Thorin shot-noise perpetuity with certified p-moment tails."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json,argparse
D=Path(__file__).parent;R=RealIntervalField(240);alpha=QQ(5)/2;p=QQ(1)/4
C=R(alpha)*R(p).gamma()*R(QQ(3)/4)**p*R(1-2*p).gamma();q=alpha/(alpha+p)
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
def check(req):
 if set(req)!={'terms','threshold','laplace_cap'}:raise ValueError('exact fields terms threshold laplace_cap')
 n=req['terms']
 if type(n)is not int or not 1<=n<=4096:raise ValueError('terms integer1..4096')
 for k in ['threshold','laplace_cap']:
  if type(req[k])is not str or len(req[k])>100 or any(x not in '0123456789/-'for x in req[k]):raise ValueError('literal rational string')
 d=QQ(req['threshold']);c=QQ(req['laplace_cap'])
 if not 0<d<=10**6 or not 0<c<=10**6:raise ValueError('positive bounded threshold and cap')
 tail=C*R(q)**n
 return {'input':req,'fractional_moment_p':'1/4','E_tail_power_upper':enc(tail),'tail_probability_upper':enc(min(R(1),tail/R(d)**p)),'uniform_Laplace_error_upper':enc(min(R(1),tail*R(c)**p)),'actual_law':'original time-five singular Thorin law','sample_evaluation_included':False,'native_ports':0,'automatic_promotions':0}
def main():
 pa=argparse.ArgumentParser();pa.add_argument('--request');args=pa.parse_args()
 if args.request:print(json.dumps(check(json.loads(Path(args.request).read_text())),indent=2));return
 rows=[check({'terms':n,'threshold':d,'laplace_cap':c})for n,d,c in [(32,'1','1'),(128,'1/100','16'),(256,'1/1000000','100'),(512,'1/1000000','100')]]
 host=[]
 for req in [{'terms':True,'threshold':'1','laplace_cap':'1'},{'terms':5000,'threshold':'1','laplace_cap':'1'},{'terms':32,'threshold':'0','laplace_cap':'1'},{'terms':32,'threshold':'1e9','laplace_cap':'1'}]:
  try:check(req);raise AssertionError('accepted')
  except ValueError as e:host.append({'input':req,'rejected':str(e)})
 out={'schema':'Theory401OriginalThorinPerpetuity-v1','tests':[8,11,13,14,30,41,49,65],'source':'James, Roynette, Yor arXiv0708.3932v2 Proposition1.6, pp361–362 (PDF16–17).','formula':'X=sum_(j>=1) R_j K_j, R_j=product_(i<=j) U_i^(2/5), K_j=3(-log V_j)/(4(-log W_j)^2). Every U_i,V_i,W_i is independent uniform(0,1).','proof':'The original Thorin scale has S=3/(4E^2), E exponential1, total massalpha=5/2. Compound Poisson jumps K=SEprime and ratealpha give integralexp(-t)dY_t with Laplace exponentalpha E log(1+cS), exactly the original one. Independent exponential arrivals yield the displayed product.','tail_identity':'X-X_N=R_N Xprime with independent Xprime of the original law. For0<p<1/2, subadditivity gives E X^p <= alpha Gamma(p)(3/4)^p Gamma(1-2p). At p1/4, E R_N^p=(10/11)^N.','tail_constant_enclosure':enc(C),'changed_valid':rows,'hostiles':host,'whole_law_status':'Exact positive infinite representation and certified finite-term coupling/Laplace tail bound. No fitting of residues; both tails belong to the original transform by identity.','remaining':'Finite retained rational log/fifth-root errors, endpoint denominators and all source addresses must be propagated. Uniform random variables here are mathematical independent streams; no original physical event/clock or registered native execution follows. Infinite mean forbids unqualified W1 or finite-first-moment Stein claims.','automatic_promotions':0,'native_ports':0}
 (D/'perpetuity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('C',C,'q',q,'N256',rows[2]['uniform_Laplace_error_upper'])
if __name__=='__main__':main()
