"""Certified character periods on the actual old C49 closed lifts (Sage)."""
from sage.all import *
from pathlib import Path
import json,sys,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
BASIS=ROOT/'campaign-code/theory422/root/ns-elliptic-rr-output-v2.json'
R=RealBallField(192);C=ComplexBallField(192);I=C(0,1);P=PolynomialRing(QQ,'v')

def values(theta,name,r):
 z=C(r)*(I*theta).exp()
 if name=='A':
  v=z;factors=[1+1/v**2,1+v**2/9]
  if not all(f.real()>0 for f in factors):return None
  w=3*v*factors[0].sqrt()*factors[1].sqrt()
 else:
  v=2*I+z;factors=[1+1/z**2,1+z/(3*I),1+z/(5*I)]
  if not all(f.real()>0 for f in factors):return None
  w=I*R(15).sqrt()*z*prod(f.sqrt() for f in factors)
 if v.contains_zero() or w.contains_zero():return None
 t=((v*v+1)*w-8*v)/(16*v)
 if t.contains_zero():return None
 return v,w,t

def one(name='A',radius='2',segments=1024,basis_index=0):
 if name not in ['A','B']:raise ValueError('Literal A or B geometric loop required')
 if type(segments)is not int or not 1024<=segments<=8192:raise ValueError('Operational subdivision cap1024..8192')
 if type(basis_index)is not int:raise ValueError('Genuine integer basis index required')
 r=QQ(radius);j,k=(0,1)if name=='A'else(1,1)
 if not(QQ(19)/10<=r<=QQ(21)/10 if name=='A'else QQ(6)/5<=r<=QQ(4)/3):raise ValueError('Outside named annular isotopy range')
 data=json.loads(BASIS.read_text());block=next(b for b in data['blocks']if(b['epsilon'],b['s_exponent'],b['p_exponent'])==(0,j,k))
 row=block['basis'][basis_index];aa,bb,dd=[P(row[t])for t in ['a','b','denominator']]
 def cube(v,w,t):return (2*t+1)/t if name=='A'else (2*t+1)/t**2
 initial=values(C(0),name,r);v,w,t=initial
 # Exactly the principal individual roots retained by425 at theta=0.
 q=(((2*t+1)/t).log()/3).exp()
 if name=='B':q*=((1/t).log()/3).exp()
 q0=q;answer=C(0);maxrad=R(0);guardcount=0
 for n in range(segments):
  lo=2*R.pi()*n/segments;hi=2*R.pi()*(n+1)/segments
  anchor=values(C(lo),name,r);c0=cube(*anchor)
  interval=R(RealIntervalField(192)(lo.lower(),hi.upper()))
  span=values(C(interval),name,r);assert span is not None,(name,n,'radical box')
  ratio=cube(*span)/c0;assert ratio.real()>0,(name,n,'root ratio not in right halfplane',ratio)
  qanchor=q
  def integrand(theta,analytic):
   z=values(theta,name,r)
   if z is None:return C(NaN)
   v,w,t=z;ratio=cube(*z)/c0;den=dd(v)
   if ratio.real()<=0 or den.contains_zero():return C(NaN)
   branch=qanchor*(ratio.log(analytic=analytic)/3).exp()
   return branch*(aa(v)+bb(v)*w)/den/w*I*(v if name=='A'else v-2*I)
  piece=C.integral(integrand,C(lo),C(hi),abs_tol=QQ(1)/10**22,rel_tol=QQ(1)/10**22,eval_limit=12000,depth_limit=35)
  assert piece.real().is_finite() and piece.imag().is_finite(),(name,n,piece)
  answer+=piece;guardcount+=1
  q=qanchor*((cube(*values(C(hi),name,r))/c0).log()/3).exp()
 zeta=(-C(1)+I*R(3).sqrt())/2
 assert(q-q0).contains_zero() and all(not(q-zeta**j*q0).contains_zero()for j in [1,2]),('endpoint root not uniquely initial',q,q0)
 answer*=6
 diffs=[(zeta-1)*answer,(zeta*zeta-1)*answer]
 assert not answer.contains_zero() and all(not z.contains_zero()for z in diffs)
 # Two real period coordinates distinguish the two integral p-translated differences.
 det=diffs[0].real()*diffs[1].imag()-diffs[0].imag()*diffs[1].real()
 assert not det.contains_zero()
 # Exact projected branch values are0,+/-i,+/-3i and roots of v^4+6v^2-3.
 # None intersects the closed annulus between this radius and the literal425radius.
 Abar=QQbar;ii=Abar.gen();vv=polygen(QQ);branch=[Abar(0),ii,-ii,3*ii,-3*ii]+(vv**4+6*vv**2-3).roots(Abar,multiplicities=False)
 center=Abar(0)if name=='A'else 2*ii;low,high=(QQ(19)/10,QQ(21)/10)if name=='A'else(QQ(6)/5,QQ(4)/3)
 assert all(abs(b-center)**2<low**2 or abs(b-center)**2>high**2 for b in branch)
 box=lambda z:[str(z.real().lower().exact_rational()),str(z.real().upper().exact_rational()),str(z.imag().lower().exact_rational()),str(z.imag().upper().exact_rational())]
 return dict(loop=name,radius=str(r),segments=segments,basis_index=basis_index,character=[0,j,k],basis_expression=row,closed_lift_turns=6,one_turn_combined_character_closes=True,endpoint_initial_root_uniquely_isolated=True,annular_isotopy_range=list(map(str,[low,high])),exact_branch_values_avoided=True,primitive_period=str(answer),primitive_period_rational_box=box(answer),two_prym_difference_periods=list(map(str,diffs)),prym_difference_rational_boxes=list(map(box,diffs)),real_period_minor=str(det),minor_rational_interval=[str(det.lower().exact_rational()),str(det.upper().exact_rational())],analytic_halfplane_guards=guardcount,period_precision_bits=192,coefficient_authority='Arb complex-ball analytic integration with interval whole-arc root-ratio guards; exact dyadic endpoint conversion',automatic_promotions=0)

if __name__=='__main__':
 name=sys.argv[1]if len(sys.argv)>1 else'A';radius=sys.argv[2]if len(sys.argv)>2 else('2'if name=='A'else'5/4');idx=int(sys.argv[3])if len(sys.argv)>3 else 0
 segments=int(sys.argv[4])if len(sys.argv)>4 else 1024
 out=one(name,radius,segments,idx)
 print(json.dumps(out,indent=2),flush=True)
