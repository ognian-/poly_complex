from pathlib import Path
import json,runpy,argparse,sys,itertools
import sympy as S
L=runpy.run_path('campaign-code/theory385/integral-history/source_law_prism_v1.py')
def execute(z):
 if type(z)is not dict or set(z)!={'schema','initial','scale'}or z['schema']!='MixedJetsInput-v1' or type(z['initial'])is not int or z['initial']not in(0,1)or type(z['scale'])is not int or not 1<=z['scale']<=20:raise ValueError('Exact mixed jet object, literal initial0/1 scale1..20')
 law=L['execute'](dict(schema='InitializedPrismInput-v1',probability=[1,3],steps=4,frontier=2));run=law['runs'][z['initial']];states=run['states'];V=L['V'];M=L['M'];*_,symbols,digits,controls=V['machine'](M);B=law['radix']
 x,y=S.symbols('x y');u=x/(1+x);v=y/(1+x);stages=[]
 # Chart1 C1(u,v)=(u/(1-u),v/(1-u)); chart2 C2(u,v)=(u/(1-v),v/(1-v)).
 for state in states[:3]:
  t=state['transition'];l=digits[tuple(state['left_symbol'])];a=digits[tuple(state['read'])];b=digits[tuple(t['symbol'])];d=t['direction']
  if d==1:u,v=(b+u)/B,B*v-a
  elif d==0:u,v=u,(b+B*v-a)/B
  else:u,v=B*u-l,(l+(b+B*v-a)/B)/B
  stages.append([S.cancel(u),S.cancel(v)])
 F=[S.cancel(u/(1-v)),S.cancel(v/(1-v))];jets=[]
 for f in F:
  N,D=S.fraction(f);ni=[S.diff(N,a)for a in(x,y)];di=[S.diff(D,a)for a in(x,y)];J={}
  for idx in itertools.product(range(2),repeat=3):
   i,j,k=idx;direct=S.diff(f,(x,y)[i],(x,y)[j],(x,y)[k]);form=2*(ni[i]*di[j]*di[k]+ni[j]*di[i]*di[k]+ni[k]*di[i]*di[j])/D**3-6*N*di[i]*di[j]*di[k]/D**4;assert S.cancel(direct-form)==0;J[''.join('xy'[i]for i in idx)]=str(S.factor(direct))
  jets.append(J)
 point=list(map(S.Rational,states[0]['code']));p={x:point[0]/(1-point[0]),y:point[1]/(1-point[0])};assert all(S.denom(f).subs(p)!=0 for f in F)
 scale=z['scale']; reps=[[int(v.p),int(v.q)]for v in(p[x],p[y])]; scaled=[[scale*n,scale*d]for n,d in reps]; pp={x:S.Rational(*scaled[0]),y:S.Rational(*scaled[1])}; assert all(S.cancel(f.subs(pp)-f.subs(p))==0 for f in F)
 # Literal source polynomial congruence with singleton1: evaluation at2 in N[X].
 # X~2; exponent extension is source E(X), not rational chart extraction.
 congruence=dict(representatives=['X','1+1'],relation='evaluation at X=2 in N[X]',singleton_one=True,addition_descends=True,multiplication_descends=True,large_exponential_extension_hostile='X~2 under evaluation at2, but2^X=infinity and2^2=4; also3^X=infinity and3^2=9. Any exponential congruence extending this theta would identify4 and9, impossible under evaluation. Singleton{1} is insufficient for this literal operation rule; require extra exponent-compatibility hypotheses.',reciprocal_hostile='For the polynomial congruence X~2, inverse is not an operation N[X]->N[X]; 1/2 is outside the source carrier. Rational localization changes the carrier and requires a multiplicative-set guard.',projective_relation='(n,d)~(lambda*n,lambda*d), lambda nonzero, d nonzero; add,multiply,negate,nonzero inverse and fixed integer power descend by cross multiplication.',variable_exponent_counterexample=dict(equal_pairs=[[2,1],[4,2]],component_power_values=[4,64]))
 return dict(status='checked',initial=z['initial'],three_validated_rules=[s['transition']['rule']for s in states[:3]],charts=['C1(u,v)=(u/(1-u),v/(1-u))','C2(u,v)=(u/(1-v),v/(1-v))'],final_map=list(map(str,F)),all_mixed_third_jets=jets,point={str(k):str(v)for k,v in p.items()},values=[str(f.subs(p))for f in F],denominator_guards=[str(S.denom(f))for f in F]+['1-u','1-v','1+x'],scaling_equivalence_checked=z['scale'],representatives=reps,scaled_representatives=scaled,scaled_values=[str(f.subs(pp))for f in F],pair_signature=['integer constants','pair add','pair multiply','pair negate','pair inverse guarded numerator nonzero','fixed integer powers','cross-multiplication equality'],literal_HSI_congruence=congruence,original_scalar_signature_obstruction='No scalar readout n/d is added. Original mod3/analytic EML nondefinability remains; rational pair field is an external receiver.',automatic_promotions=0,native_composable=False)
def main():
 import signal
 signal.signal(signal.SIGALRM,lambda *args:(_ for _ in()).throw(TimeoutError("120second public bound")));signal.alarm(120)
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000byte bound')
  out=execute(json.loads(f.read_text()))
 except TimeoutError as e:print(json.dumps(dict(status="bounded-resource-stop",reason=str(e))));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out));return 0
if __name__=='__main__':sys.exit(main())
