"""Declared signed binary register-tape interpreter; no original seven-rule native claim."""
from pathlib import Path
from fractions import Fraction
import json
D=Path(__file__).parent

def norm(a):
 s,b=a[0],list(a[1])
 while b and b[-1]==0:b.pop()
 return (s if b else 1,b)
def encode(n):
 n=int(n);return norm((-1 if n<0 else 1,[int(c)for c in bin(abs(n))[2:][::-1]]))
def decode(a):return a[0]*sum(v*(2**i)for i,v in enumerate(a[1]))
def cmpmag(a,b):return (len(a)>len(b))-(len(a)<len(b)) if len(a)!=len(b)else next(((x>y)-(x<y)for x,y in zip(a[::-1],b[::-1])if x!=y),0)
def addmag(a,b):
 out=[];c=0
 for i in range(max(len(a),len(b))):
  x=(a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0)+c;out.append(x%2);c=x//2
 if c:out.append(c)
 return out
def submag(a,b):
 if cmpmag(a,b)<0:raise ValueError('unsigned subtraction order')
 out=[];borrow=0
 for i,x in enumerate(a):
  z=x-(b[i]if i<len(b)else 0)-borrow;out.append(z%2);borrow=int(z<0)
 assert borrow==0;return out
def plus(a,b):
 if a[0]==b[0]:return norm((a[0],addmag(a[1],b[1])))
 if cmpmag(a[1],b[1])>=0:return norm((a[0],submag(a[1],b[1])))
 return norm((b[0],submag(b[1],a[1])))
def minus(a,b):return plus(a,(-b[0],b[1]))
def times(a,b):
 out=[]
 for i,v in enumerate(b[1]):
  if v:out=addmag(out,[0]*i+a[1])
 return norm((a[0]*b[0],out))
def compare(a,b):
 if a[0]!=b[0]:return(a[0]>b[0])-(a[0]<b[0])
 return a[0]*cmpmag(a[1],b[1])
def power(a,n):
 r=encode(1)
 for _ in range(n):r=times(r,a)
 return r
def execute_tape(nodes):
 registers=[];head=0;maxcells=0
 for pc,n in enumerate(nodes):
  op=n['op'];args=n['args']
  if any(type(i)is not int or i<0 or i>=pc for i in args):raise ValueError('forward/uninitialized register')
  if op=='integer':
   if args:raise ValueError('constant arity')
   v=encode(n['value'])
  else:
   if len(args)!=2:raise ValueError('binary arity')
   a,b=[registers[i]for i in args]
   if op=='add':v=plus(a,b)
   elif op=='sub':v=minus(a,b)
   elif op=='mul':v=times(a,b)
   else:raise ValueError('unsupported original/declared opcode')
  registers.append(v);head+=len(v[1])+2;maxcells=max(maxcells,head)
 return [decode(v)for v in registers],{'halt_pc':len(nodes),'retained_registers':len(registers),'binary_tape_cells':maxcells,'language':'declared signedbinary constant/add/sub/mul register machine','no_original_native_admission':True}
def fifth_root_tape(x,bits):
 x=Fraction(x)
 if not 0<x<1 or type(bits)is not int or bits<1:raise ValueError('interior rational and positive bits')
 lo,hi=encode(0),encode(2**bits);X=encode(x.numerator);Y=encode(x.denominator);right=times(power(X,2),encode(2**(5*bits)));steps=[]
 for pc in range(bits):
  sm=plus(lo,hi);mid=norm((1,sm[1][1:]));left=times(power(mid,5),power(Y,2));sg=compare(left,right)
  if sg<=0:lo=mid
  else:hi=mid
  steps.append({'pc':pc,'mid':str(decode(mid)),'comparison':sg})
 assert decode(hi)-decode(lo)==1
 return [str(Fraction(decode(lo),2**bits)),str(Fraction(decode(hi),2**bits))],steps

def run():
 src=json.load(open('campaign-code/theory401/analytic/native-integer-tapes-v1.json'));rows=[]
 # Changed primitive log tapes are built without executing the old module's example driver.
 p=Path('campaign-code/theory401/analytic/native_arithmetic_v1.py');s=p.read_text();ns={'__file__':str(p)};exec(s[:s.index('rows=[];allnodes=[]')],ns)
 for x in[Fraction(7,81),Fraction(46,243),Fraction(728,729)]:
  lo,hi,nodes,meta=ns['logpair'](x,terms=17);vals,receipt=execute_tape(nodes);assert all(str(v)==n['value']for v,n in zip(vals,nodes));oi=meta['output_pair_nodes'];assert Fraction(vals[oi[0]],vals[oi[1]])<=0
  root,steps=fifth_root_tape(x,47);r0,r1,_=ns['root'](x,bits=47);assert root==[str(r0),str(r1)];rows.append({'input':str(x),'negative_log_bounds':[str(lo),str(hi)],'log_tape':receipt,'root_bounds':root,'root_steps':steps,'nodes':nodes,'output_pair_registers':oi})
 # Actual shared-register and signed carry controls.
 for a in range(-19,20):
  for b in range(-19,20):
   assert decode(plus(encode(a),encode(b)))==a+b;assert decode(minus(encode(a),encode(b)))==a-b;assert decode(times(encode(a),encode(b)))==a*b
 shared=[{'op':'integer','args':[],'value':'7'},{'op':'mul','args':[0,0],'value':'49'},{'op':'add','args':[1,1],'value':'98'}];assert execute_tape(shared)[0][-1]==98
 bad=[]
 for nodes in[[{'op':'mul','args':[0,0],'value':'0'}],[{'op':'divide','args':[],'value':'0'}]]:
  try:execute_tape(nodes)
  except ValueError as e:bad.append(str(e))
 assert len(bad)==2
 out={'schema':'Theory402ConcreteRetainedBinaryTape-v1','changed_inputs':rows,'signed_arithmetic_hostiles':1521,'shared_register_square':98,'guard_rejections':bad,'stream_rule':'Registers store exact data and never imply stochastic independence. LawU/V/W/event addresses must be disjoint in a supplied product measure.','retained_carry_rule':'Every addition/subtraction records data in a fresh immutable register; both original sum carries remain separately observable when supplied.','guards':['Declared finite binary-tape extension, separately callable. No compilation into original seven-rule recorder is asserted.','Log and root approximations retain finite deterministic error; finite midpoint outputs are not an exact diffuse law.','Initial histories, physicalclock, force and original readout remain separate.'],'automatic_promotions':0,'native_ports':0};(D/'binary-tape-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE changedlogtapes',len(rows),'binarytape',sum(r['log_tape']['binary_tape_cells']for r in rows))
if __name__=='__main__':run()
