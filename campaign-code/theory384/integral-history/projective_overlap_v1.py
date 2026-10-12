"""Two literal validated branches conjugated by a nonlinear projective chart."""
from pathlib import Path
from fractions import Fraction as Q
import sympy as S
import runpy,json,argparse,sys
D=Path(__file__).resolve().parent;V=runpy.run_path(str(D/'source376_validator_v1.py'));E=runpy.run_path('campaign-code/theory383/integral-history/eml_projective_v1.py')
def pair(q):return[q.numerator,q.denominator]
def execute(z):
 if type(z)is not dict or set(z)!={'schema','first','second_symbol','second_left_symbol','second_direction'}or z['schema']!='ProjectiveOverlapInput-v1':raise ValueError('Exact ProjectiveOverlapInput-v1 schema')
 first=z['first'];a=V['execute'](first);L,R=map(Q,a['numeric']['target_values']);second={**first,'control':a['next_control'],'symbol':z['second_symbol'],'left_symbol':z['second_left_symbol'],'expected_direction':z['second_direction'],'left':pair(L),'right':pair(R)};b=V['execute'](second)
 x,y=S.symbols('x y');u=x/(1+x);v=y;stages=[]
 for r in(a,b):
  p=r['branch_input'];B,l,read,write,d=[p[k]for k in('radix','left_digit','read_digit','write_digit','direction')]
  if d==1:u,v=(write+u)/B,B*v-read
  elif d==0:u,v=u,(write+B*v-read)/B
  else:u,v=B*u-l,(l+(write+B*v-read)/B)/B
  stages.append([S.cancel(u),S.cancel(v)])
 F=S.Matrix([S.cancel(u/(1-u)),v]);point=[Q(*first['left']),Q(*first['right'])]
 if point[0]==1:raise ValueError('Projective chart divisor u=1')
 px=S.Rational(point[0].numerator,point[0].denominator)/(1-S.Rational(point[0].numerator,point[0].denominator));py=S.Rational(point[1].numerator,point[1].denominator);sub={x:px,y:py}
 if any(S.denom(q).subs(sub)==0 for q in F):raise ValueError('Composite chart divisor')
 J=F.jacobian([x,y]);Hs=[S.hessian(q,[x,y])for q in F]
 # Independently factor nonlinearchart Jacobians/Hessians around the composed affine map.
 alpha=S.Rational(a['numeric']['jacobian'][0])*S.Rational(b['numeric']['jacobian'][0]);beta=S.cancel(stages[-1][0]-alpha*x/(1+x));assert not beta.has(x,y)
 denom=(1-beta)+(1-beta-alpha)*x
 expectedJ=alpha/denom**2;expectedH=-2*alpha*(1-beta-alpha)/denom**3
 assert S.cancel(J[0,0]-expectedJ)==0 and S.cancel(Hs[0][0,0]-expectedH)==0
 # Retained pair chart uses original-term arithmetic; no scalar readout term is installed.
 lp=tuple(first['left']);one_minus=E['add']((1,1),(-lp[0],lp[1]));chart=E['mul'](lp,E['inv'](one_minus));assert E['val'](chart)==Q(px)
 return dict(schema='ProjectiveOverlapResult-v1',status='checked',first=a,second=b,chart='C(u,v)=(u/(1-u),v),C^-1(x,y)=(x/(1+x),y)',formulas=[str(q)for q in F],jacobian=[[str(q)for q in row]for row in J.tolist()],hessians=[[[str(q)for q in row]for row in h.tolist()]for h in Hs],value=[str(q.subs(sub))for q in F],overlap_point=[str(px),str(py)],denominator_divisors=['x+1',str(denom)],exact_second_jet_chain_rule=True,projective_chart_pair=list(chart),source_table_and_overlap_validated=True,external_pair_interpretation=True,original_scalar_multiplication_or_reciprocal=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=execute(json.load(open(a.input)))
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
