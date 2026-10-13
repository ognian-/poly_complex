"""Separately callable rigorous global trace evaluator; no public native alias."""
from sage.all import QQ,ZZ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json,math,argparse,re as regex
D=Path(__file__).parent

def trace(re,im,b,bits=60):
 if b not in (2,4):raise ValueError('receiver multiplicity must be classical2 or matrix4')
 if not isinstance(bits,int) or not 20<=bits<=200:raise ValueError('precision guard:20<=bits<=200')
 re,im=QQ(re),QQ(im)
 if abs(re)+abs(im)>10:raise ValueError('compact-input budget guard: |Re(t)|+|Im(t)|<=10')
 T=ZZ((abs(re)+abs(im)).ceil()+1);pref=QQ(2)**(2*T);d=1 if b==2 else 3
 def tails(K):
  k=K+1
  rem=QQ(2)**(5*T)*math.factorial(2*k+2)*(QQ(8)/3)**(k+1)*b**k*QQ(16)**(T*k/2-k*(k+1))
  pol=QQ(2)**(2*T)*math.factorial(2*k)*(QQ(8)/3)**k*(b*QQ(16)**(T/2-k))**k*2
  rr=b*QQ(16)**(T/2)*(2*k+4)*(2*k+3)*(QQ(8)/3)/16**(2*k+2)
  rp=b*QQ(16)**(T/2)*(2*k+2)*(2*k+1)*(QQ(8)/3)/16**(2*k+1)
  if max(rr,rp)>=QQ(1)/2 or b*QQ(16)**(T/2-k)>QQ(1)/2:return None
  return pref*(2*rem+2*pol)
 K=2
 while tails(K) is None or tails(K)>QQ(2)**(-bits-16):K+=1
 prec=int(bits+8*T*K+160);C=ComplexBallField(prec);R=RealBallField(prec);I=RealIntervalField(prec);t=C(re,im)
 c0=R.euler_constant()+R(QQ(3)/4).log()/2
 coeff=[C(1)];rs=[None]+[(QQ((-1)**(j+1)*math.factorial(2*j))/(2*j))*(QQ(4)/3)**j for j in range(1,K+1)]
 for n in range(1,K+1):coeff.append(-t*sum(j*rs[j]*coeff[n-j]for j in range(1,n+1))/n)
 # Pole guard uses each actual denominator, including the infinite tail safe region.
 qs=[b*(-t*C(4).log()-n*C(16).log()).exp()for n in range(K+1)]
 if any((1-q).contains_zero()for q in qs):raise ValueError('pole or unresolved pole box')
 X=int(bits+8*T*K+160);finite=C(0);integrals=[]
 for k in range(1,K+1):
  u=QQ(1)/16**k
  f=lambda x,analytic:(-x).exp()*(1+QQ(4)/3*u*x*x).log(analytic=analytic)/2
  val=C.integral(f,0,X,abs_tol=R(2)**(-prec+32),rel_tol=R(2)**(-prec+32),eval_limit=100000)
  tail=R(QQ(2)/3*u*(X*X+2*X+2))*(-R(X)).exp()
  rval=val.real().add_error(tail)
  finite+=qs[0]**k*((-t*C(rval)).exp()-sum(coeff[n]*u**n for n in range(k+1)))
  integrals.append({'k':k,'r_ball':str(rval),'x_cut':X,'positive_tail_upper':str(I(tail).upper().exact_rational())})
 pole=sum(coeff[n]*qs[n]**max(1,n)/(1-qs[n])for n in range(K+1))
 value=1+(-C(c0)*t).exp()*QQ(d)/b*(finite+pole)
 tail=tails(K);value=C(value.real().add_error(R(tail)),value.imag().add_error(R(tail)))
 def enc(x):iv=I(x);return [str(iv.lower().exact_rational()),str(iv.upper().exact_rational())]
 width=max(I(value.real()).absolute_diameter(),I(value.imag()).absolute_diameter())
 assert width<QQ(2)**(-bits),('precision not achieved',width,bits)
 return {'receiver':'classical'if b==2 else 'matrix','b':b,'d':d,'t':[str(re),str(im)],'requested_absolute_bits':bits,'working_bits':prec,'K':K,'global_tail_bound':str(tail),'quadrature':integrals,'value_ball':str(value),'real_interval':enc(value.real()),'imag_interval':enc(value.imag()),'certified_width_below_requested':True,'automatic_promotions':0,'native_composition':False}

def main():
 rows=[trace(-4,1,b,55)for b in (2,4)]+[trace(QQ(3)/2,QQ(2)/3,b,45)for b in (2,4)]
 hostile=[]
 for args in [(QQ(1)/2,0,2,40),(1,0,4,40),(1,0,3,40),(1,0,2,5)]:
  try:trace(*args)
  except ValueError as e:hostile.append({'input':list(map(str,args)),'rejected':str(e)})
  else:raise AssertionError('hostile accepted')
 out={'schema':'Theory394CertifiedGlobalTrace-v1','rows':rows,'hostile':hostile,'authority':'rigorous Arb quadrature plus independent written global-tail majorants; separate checked instance','public_invocation':'OPENBLAS_NUM_THREADS=1 ./campaign-code/theory361/run-python.sh campaign-code/theory394/analytic/trace_service_v1.py','automatic_promotions':0,'native_composition':False}
 (D/'trace-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('certified trace rows',len(rows),'hostile rejected',len(hostile))
def checked_instance(payload):
 if not isinstance(payload,dict) or set(payload)!={'schema','receiver','t','absolute_bits'}:raise ValueError('exact schema keys required')
 if payload['schema']!='Theory394TraceRequest-v1':raise ValueError('unknown schema')
 if payload['receiver'] not in ('classical','matrix'):raise ValueError('unknown receiver')
 if not isinstance(payload['t'],dict) or set(payload['t'])!={'real','imag'}:raise ValueError('rational complex input keys required')
 for v in payload['t'].values():
  if not isinstance(v,str) or regex.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',v) is None:raise ValueError('exact rational strings only')
 bits=payload['absolute_bits']
 if type(bits)is not int:raise ValueError('integer precision required')
 return trace(payload['t']['real'],payload['t']['imag'],2 if payload['receiver']=='classical'else 4,bits)

if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--input');parser.add_argument('--output');args=parser.parse_args()
 if args.input:
  payload=json.load(open(args.input))
  try:out={'status':'checked-instance','result':checked_instance(payload),'automatic_promotions':0,'native_composition':False}
  except ValueError as e:out={'status':'rejected','reason':str(e),'automatic_promotions':0,'native_composition':False}
  data=json.dumps(out,indent=2)+'\n'
  if args.output:Path(args.output).write_text(data)
  else:print(data)
 else:main()
