"""Retained integer-pair log and fifth-root instructions for the original-law perpetuity."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).parent
class Tape:
 def __init__(self):self.nodes=[];self.values=[]
 def put(self,op,args,value):
  i=len(self.nodes);self.nodes.append({'op':op,'args':args,'value':str(value)});self.values.append(value);return i
 def const(self,v):return self.put('integer',[],int(v))
 def add(self,a,b):return self.put('add',[a,b],self.values[a]+self.values[b])
 def sub(self,a,b):return self.put('sub',[a,b],self.values[a]-self.values[b])
 def mul(self,a,b):return self.put('mul',[a,b],self.values[a]*self.values[b])
 def rat(self,v):v=Q(v);return self.const(v.numerator),self.const(v.denominator)
 def radd(self,a,b):return self.add(self.mul(a[0],b[1]),self.mul(b[0],a[1])),self.mul(a[1],b[1])
 def rmul(self,a,b):return self.mul(a[0],b[0]),self.mul(a[1],b[1])
 def decode(self,a):return Q(self.values[a[0]],self.values[a[1]])
 def verify(self):
  vals=[]
  for n in self.nodes:
   vs=[vals[a]for a in n['args']]
   if n['op']=='integer':v=int(n['value'])
   elif n['op']=='add':v=vs[0]+vs[1]
   elif n['op']=='sub':v=vs[0]-vs[1]
   elif n['op']=='mul':v=vs[0]*vs[1]
   else:raise ValueError('op')
   assert str(v)==n['value'];vals.append(v)
  return True
def logpair(x,terms=12):
 if not isinstance(x,Q) or not 0<x<1:raise ValueError('interior uniform rational')
 # Range choice is an explicit host control path, not a native instruction claim.
 y=x;scale=0
 while y<1:y*=2;scale-=1
 T=Tape()
 def core(y):
  t=(y-1)/(y+1);tp=T.rat(t);t2=T.rmul(tp,tp);power=tp;out=T.rat(0)
  for j in range(terms):
   term=T.rmul(power,T.rat(Q(2,2*j+1)));out=T.radd(out,term);power=T.rmul(power,t2)
  tail=Q(2)*t**(2*terms+1)/(Q(2*terms+1)*(1-t*t))
  return out,tail
 a,ea=core(y);b,eb=core(Q(2));s=T.radd(a,T.rmul(T.rat(scale),b));v=T.decode(s);lo=v+min(Q(0),scale*eb);hi=v+ea+max(Q(0),scale*eb)
 assert T.verify();return -hi,-lo,T.nodes,{'range_power':scale,'output_pair_nodes':list(s),'remainder_bounds':[str(ea),str(eb)],'maximum_integer_bits':max(abs(v).bit_length()for v in T.values)}
def root(x,bits=36):
 # y=x^(2/5) on[0,1]; integer comparisons only, fixed dyadic denominator.
 x=Q(x)
 if not 0<x<1:raise ValueError('interior uniform rational')
 den=2**bits;lo=0;hi=den;hist=[]
 while hi-lo>1:
  mid=(lo+hi)//2;left=mid**5*x.denominator**2;right=x.numerator**2*den**5
  if left<=right:lo=mid
  else:hi=mid
  hist.append({'midpoint_numerator':mid,'comparison_sign':(left>right)-(left<right)})
 assert lo**5*x.denominator**2<=x.numerator**2*den**5<=hi**5*x.denominator**2
 return Q(lo,den),Q(hi,den),hist
def mul(a,b):return a[0]*b[0],a[1]*b[1]
def divide(a,b):
 if b[0]<=0:raise ValueError('positive denominator lower bound')
 return a[0]/b[1],a[1]/b[0]
rows=[];allnodes=[]
for N,triples in [(9,[(1,4,7),(2,5,8)]),(27,[(2,7,22),(9,13,25),(17,21,5)])]:
 prod=(Q(1),Q(1));total=(Q(0),Q(0));tr=[]
 for j,(u,v,w)in enumerate(triples):
  U,V,W=[Q(2*k+1,2*N)for k in(u,v,w)];a,b,rootsteps=root(U);ev0,ev1,vt,vm=logpair(V);ew0,ew1,wt,wm=logpair(W)
  prod=mul(prod,(a,b));K=divide((Q(3,4)*ev0,Q(3,4)*ev1),(ew0*ew0,ew1*ew1));term=mul(prod,K);total=total[0]+term[0],total[1]+term[1]
  tr.append({'stream_addresses':{'contraction':f'law-U-{j}','numerator':f'law-V-{j}','denominator':f'law-W-{j}'},'uniform_midpoints':list(map(str,[U,V,W])),'fifth_root_interval':list(map(str,[a,b])),'fifth_root_integer_comparisons':rootsteps,'numerator_log_interval':list(map(str,[ev0,ev1])),'denominator_log_interval':list(map(str,[ew0,ew1])),'log_instruction_metadata':[vm,wm],'summand_interval':list(map(str,term))})
  allnodes.append({'receiver_modulus':N,'term':j,'numerator_log_integer_tape':vt,'denominator_log_integer_tape':wt})
 rows.append({'modulus':N,'terms':len(triples),'term_receipts':tr,'finite_original_perpetuity_interval':list(map(str,total))})
# Compose actual retained three-digit-block additions with both carries, and an independent81-cell event register.
carry=[]
for N in [3,9]:
 counts={}
 for a,b,c in product(range(N),repeat=3):
  c1,r1=divmod(a+b,N);c2,r2=divmod(r1+c,N);assert a+b+c==r2+N*(c1+c2);counts[(r2,c1,c2)]=counts.get((r2,c1,c2),0)+1
 event_mass=Q(20,81);assert sum(counts.values())==N**3
 carry.append({'modulus':N,'all_input_triples':N**3,'all_output_cells':len(counts),'event_register_mass':str(event_mass),'joint_event_each_input_mass':str(event_mass/N**3),'retained_carry_histogram':[{'remainder':r,'carry1':c1,'carry2':c2,'count':n}for(r,c1,c2),n in sorted(counts.items())]})
(D/'native-integer-tapes-v1.json').write_text(json.dumps({'schema':'Theory401IntegerPairTapes-v1','tapes':allnodes,'registered_native':False},indent=2)+'\n')
out={'schema':'Theory401RetainedArithmeticLawInstructions-v1','tests':[8,11,14,30,49,65],'changed_receivers':rows,'retained_carries_and_event':carry,'instruction_language':['integer constant','addition','subtraction','multiplication','integer order comparison'],'exact_lowering':'Rational artanh partial sums use unreduced numerator/positive-denominator pairs with explicit integer tapes. A separate fixed-denominator fifth-root bisection uses only integer-power comparisons. Both are independently evaluated from their recorded instructions.','event_qualification':'The supplied original event has mass20/81. Taking its retained register independent of all later tape blocks gives the displayed product cell law. This retains the event algebraically, but does not construct its original physical initialization or clock.','hostiles':['Identical source addresses do not imply independent uniforms.','Dropping either carry loses the recorded sum reconstruction.','Uniform endpoints0 or1 cause logarithm or denominator failure and are excluded.','A finite collection of midpoint outputs is atomic and remains TV-distance1 from a diffuse law.'],'remaining':'This is executed integer-pair candidate arithmetic, not an admitted original native machine run. Range-control branches, loop scheduling, fifth-root comparisons and all retained source registers must be compiled through the actual native grammar. A mathematical event-product is not an original prescribed-force/physical-time map.','automatic_promotions':0,'native_ports':0}
(D/'native-arithmetic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('executed tapes',len(allnodes),'receivers',len(rows),'integer tape nodes',sum(len(t['numerator_log_integer_tape'])+len(t['denominator_log_integer_tape'])for t in allnodes))
