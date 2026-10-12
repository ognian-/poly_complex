"""Four previously nominal source actions, now bounded receiver-local probes."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations,combinations
from collections import Counter
import json,hashlib
import sympy as S
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p).resolve();b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

# 25: both orientations of every graphic circuit, after reorienting d and c.
edges={'a':(0,1),'d':(2,1),'b':(2,0),'c':(0,3),'e':(2,3)}
lookup={frozenset(v):k for k,v in edges.items()}
circuits=[]
for n in (3,4):
 for vs in permutations(range(4),n):
  if vs[0]!=min(vs):continue
  if not all(frozenset((vs[i],vs[(i+1)%n]))in lookup for i in range(n)):continue
  word=[];boundary=Counter()
  for i,u in enumerate(vs):
   v=vs[(i+1)%n];g=lookup[frozenset((u,v))];sgn=1 if edges[g]==(u,v)else-1
   word.append([g,sgn]);tail,head=edges[g];boundary[head]+=sgn;boundary[tail]-=sgn
  assert not any(boundary.values());circuits.append(dict(vertices=list(vs),ordered_signed_word=word,edge_addresses=[list(edges[g])for g,_ in word],boundary=dict(boundary)))
assert len(circuits)==6 and Counter(len(c['vertices'])for c in circuits)=={3:4,4:2}
def inverse(w):return [(g,-s)for g,s in reversed(w)]
def rotate_min(w):return min(tuple(w[i:]+w[:i])for i in range(len(w)))
for row in circuits:
 w=[tuple(x)for x in row['ordered_signed_word']];assert any(rotate_min(inverse(w))==rotate_min([tuple(x)for x in r['ordered_signed_word']])for r in circuits)
def reduce_free(w):
 out=[]
 for x in w:
  if out and out[-1]==(x[0],-x[1]):out.pop()
  else:out.append(x)
 return out
def normal_form(w):return [sum(s for g,s in w if g=='b'),reduce_free([(g,s)for g,s in w if g!='b'])]
history=[('a',1),('c',1),('a',-1),('c',-1)]
assert normal_form([('b',1)])==[1,[]] and normal_form(history)[1]
circuit_receipt=dict(source_action=25,changed_receiver='Two triangles 012 and 023, reorient d and c relative to source example',edges=edges,circuits=circuits,all_simple_circuits_covered=True,triangle_only_hostile_missing_circuits=2,central_observer_b=normal_form([('b',1)]),zero_abelian_shadow_nontrivial_history=normal_form(history),remaining='No marked Work2 chain map, original central-loop observer identification, or global graph enumeration theorem is supplied.')

# 26: exact allowed Tietze substitutions and commute/cancel traces in the two cliques.
tree=['a','b','c'];commuting={frozenset(('a','b')),frozenset(('b','c'))}
sub={'a':[('a',1)],'b':[('b',1)],'c':[('c',1)],'d':[('b',1),('a',1)],'e':[('b',1),('c',1)]}
def expand(w):
 out=[]
 for g,s in w:out+=sub[g]if s==1 else inverse(sub[g])
 return out
def legal_reduce(w):
 w=list(w);trace=[]
 while w:
  moved=False
  for i,(g,s)in enumerate(w):
   for j in range(i+1,len(w)):
    if w[j]==(g,-s) and all(frozenset((g,h))in commuting for h,_ in w[i+1:j]):
     for k in range(j-1,i,-1):
      assert frozenset((w[k][0],w[k+1][0]))in commuting
      trace.append(dict(move='clique-commutation',positions=[k,k+1],letters=[w[k],w[k+1]]));w[k],w[k+1]=w[k+1],w[k]
     trace.append(dict(move='adjacent-inverse-cancellation',position=i,letters=w[i:i+2]));del w[i:i+2];moved=True;break
   if moved:break
  if not moved:break
 return w,trace
relators=[[('a',1),('d',-1),('b',1)],[('b',1),('d',-1),('a',1)],[('b',1),('c',1),('e',-1)],[('e',-1),('c',1),('b',1)]]
traces=[]
for r in relators:
 w=expand(r);remainder,trace=legal_reduce(w);assert not remainder;traces.append(dict(original=r,substituted=w,moves=trace))
assert legal_reduce(history)[0]==history
missing_edges=[list(pair)for pair in combinations(range(4),2)if frozenset(pair)not in {frozenset(v)for k,v in edges.items()if k!='b'}]
tree_receipt=dict(source_action=26,tree_edges=tree,cliques=[[0,1,2],[0,2,3]],definitions={'d':'b*a','e':'b*c'},legal_Tietze_sequence=['Add d=b*a from the first oriented triangle relator','Reverse triangle implies [a,b]=1','Add e=b*c from the second oriented triangle relator','Reverse triangle implies [b,c]=1','Substitute d,e in all retained triangle relators, replay displayed legal commutations/cancellations, then eliminate d,e'],relator_traces=traces,resulting_presentation='<a,b,c | [a,b],[b,c]>',missing_edge_hostile=dict(deleted='b=(2,0)',missing_clique_edges=missing_edges,reason='Neither old triangle exists; the new outer-cycle path support is not a clique. The needed commutations are rejected.'),no_AC_or_augmentation_inverse_claim=True,remaining='Original arbitrary clique tree, every source legal move and native augmentation section remain separate obligations.')

# 43: actual integral source monodromy with a changed affine translation.
T=S.Matrix([[-1,-1,-1,0],[2,1,1,0],[0,0,1,0],[0,0,0,1]])
L=T.inv();I=S.eye(4);b=S.Matrix([-1,0,2,0]);e4=S.Matrix([0,0,0,1]);xi=S.Matrix([[0,0,0,1]])
assert T**4==I and L*b==b and L*e4==e4 and xi*L==xi
deck=[]
for k in (1,2):
 a=k*e4/4;t=(b+k*e4)/4;total=S.zeros(4,1);power=I;prefix=[]
 for j in range(4):total+=power*t;power=power*L;prefix.append(dict(turns=j+1,linear=[list(r)for r in power.tolist()],translation=[str(v)for v in total]))
 assert power==I and total==b+k*e4
 deck.append(dict(a=[str(v)for v in a],affine_generator_linear=L.tolist(),affine_translation=[str(v)for v in t],fourth_power_translation=[str(v)for v in total],prefix=prefix,logarithmic_cover_loop_change=[str(v)for v in 4*a],positive_primitive_xi_period=int((xi*e4)[0]),xi_loop_winding=int((xi*(4*a))[0]),degree1_extension_guard=f'2*a3+{k}*a4 is divisible by 4',after_killing_ker_xi_and_base_meridian_group='trivial'if k==1 else'Z/2'))
deck_receipt=dict(source_action=43,source_hypothesis='Original a=e4/4 and xi(a)=1/4. The a=e4/2 case changes this hypothesis.',same_linear_monodromy=True,changed_affine_cocycles=deck,selected_log_branch='Along positive loops use a continuous lifted Log; each covering-loop change is +2*pi*i. Principal Log alone is discontinuous.',local_cocycle_identity='t_(m+n)=t_m+L^m*t_n, including the recorded central fourth power',remaining='The changed integral affine extension is checked; no global compact source threefold, positivity, metric/native cell map or cohomology specialization theorem is imported for the half-period case.')

# 44: compile the literal source binary tag formula to the two-operation DAG.
nodes=[];memo={};construction=[]
def node(op,*args):
 key=(op,)+args
 if key not in memo:memo[key]=len(nodes);nodes.append(key)
 return memo[key]
inp=node('input')
def pw(a,b):return node('pow',a,b)
def lg(a,b):return node('log',a,b) # base, argument
one=lg(inp,inp);minus=lg(inp,lg(pw(inp,inp),inp))
def mul(a,b):return lg(inp,pw(pw(inp,a),b))
def add(a,b):return lg(inp,lg(inp,pw(pw(inp,pw(inp,a)),pw(inp,b))))
def neg(a):return mul(minus,a)
def subn(a,b):return add(a,neg(b))
def inv(a):return pw(a,minus)
def div(a,b):return mul(a,inv(b))
ints={1:one,-1:minus}
def integer(n):
 if n not in ints:
  if n==0:ints[n]=add(one,minus)
  elif n<0:ints[n]=neg(integer(-n))
  elif n%2==0:ints[n]=add(integer(n//2),integer(n//2))
  else:ints[n]=add(integer(n-1),one)
 return ints[n]
two,four=integer(2),integer(4)
def J(u):
 half=div(one,two);theta=subn(one,mul(two,u));unit=pw(minus,theta)
 return add(subn(u,half),mul(half,lg(minus,unit)))
quot=J(div(inp,four));length=J(lg(two,inp));digit=subn(inp,mul(two,J(div(inp,two))))
production=add(mul(digit,subn(integer(2),integer(12))),integer(12))
final=add(quot,mul(pw(two,subn(length,two)),subn(production,one)))
class E:
 def __init__(self,x):self.x=x
 def __repr__(self):return 's^('+str(self.x)+')'
class Circle:
 def __init__(self,t):self.t=S.simplify(t)
 def __repr__(self):return 'exp(i*pi*('+str(self.t)+'))'
def ordinary(v):
 assert not isinstance(v,(E,Circle));return S.simplify(v)
def product_value(a,b,s):
 if isinstance(a,E)and isinstance(b,E):return E(S.simplify(a.x+b.x))
 if isinstance(a,E) and not isinstance(b,(E,Circle)):
  assert b>0;return E(S.simplify(a.x+S.log(b)/S.log(s)))
 if isinstance(b,E) and not isinstance(a,(E,Circle)):
  assert a>0;return E(S.simplify(b.x+S.log(a)/S.log(s)))
 assert not isinstance(a,(E,Circle))and not isinstance(b,(E,Circle)), (a,b)
 return S.simplify(a*b)
def exact_floor(v):
 v=S.simplify(v)
 if v.is_Rational:return int(S.floor(v))
 # Here the only nonrational floor operand is log_2(s), with s positive rational.
 return int(S.floor(v))
def evaluate(s):
 s=S.Rational(s.numerator,s.denominator);values=[];audit=[]
 for ix,n in enumerate(nodes):
  op=n[0]
  if op=='input':v=s;domain='s>1';assert s>1
  else:
   a,b=values[n[1]],values[n[2]]
   if op=='pow':
    if isinstance(a,E):v=E(product_value(a.x,b,s));domain='strictly positive transport power base'
    elif a==s:v=E(b);domain='input transport base s>1'
    elif a==-1 and b!=-1:v=Circle(b);domain='nonzero power base -1, exact principal convention'
    else:
     a,b=ordinary(a),ordinary(b);assert a!=0;v=S.simplify(a**b);domain='nonzero real power base; rational or positive-base exponent'
   else:
    if a==s and isinstance(b,E):v=b.x;domain='base s>1, strictly positive transport-power argument'
    elif isinstance(a,E):
     assert ordinary(a.x)!=0
     if b==s:v=S.simplify(1/a.x)
     elif isinstance(b,E):v=S.simplify(b.x/a.x)
     else:raise AssertionError((ix,a,b))
     domain='positive transport-power base distinct from 1; nonzero argument'
    elif a==-1 and isinstance(b,Circle):
     u=S.simplify((1-b.t)/2);f=exact_floor(u);v=S.simplify(1-2*(u-f));domain='base -1, nonzero unit circle argument; Arg in (-pi,pi] including -1 endpoint'
    else:
     a,b=ordinary(a),ordinary(b);assert a!=0 and a!=1 and b!=0
     v=S.simplify(S.expand_log(S.log(b)/S.log(a),force=True));domain='explicit nonzero argument/base and base !=1'
  if isinstance(v,E) and not isinstance(v.x,(E,Circle)):
   x=S.simplify(v.x)
   if x in (-1,0):v=S.simplify(s**x)
  if not isinstance(v,(E,Circle)):v=S.simplify(S.expand_log(v,force=True))
  values.append(v);audit.append(dict(node=ix,op=op,children=list(n[1:]),domain=domain,value=str(v)))
 return values,audit
tag_rows=[]
for q in [Q(4),Q(5),Q(6),Q(7),Q(63,16),Q(65,16)]:
 vals,audit=evaluate(q);v=ordinary(vals[final]);accepted=q.denominator==1 and q>=4
 if accepted:
  n=q.numerator.bit_length()-1;bits=[(q.numerator>>j)&1 for j in range(n)];P0=[0,0,1];P1=[0];nextbits=bits[2:]+(P0 if bits[0]==0 else P1);direct=2**len(nextbits)+sum(b*2**j for j,b in enumerate(nextbits));assert v==direct
 else:bits=None;nextbits=None
 tag_rows.append(dict(input=str(q),machine_domain_accepted=accepted,initial_bits=bits,next_bits=nextbits,quotient=str(vals[quot]),length=str(vals[length]),first_digit=str(vals[digit]),output=str(v),all_subterms=audit))
assert tag_rows[0]['output']==tag_rows[2]['output']=='12'
tag_receipt=dict(source_action=44,machine='Literal source binary example: deletion2, P(0)=001, P(1)=0',smallest_valid_prehalting_encoding=4,source_primitive_signature=['principal power','principal logarithm'],compiled_DAG=[dict(id=i,op=n[0],args=list(n[1:]))for i,n in enumerate(nodes)],root=final,unique_nodes=len(nodes),rows=tag_rows,inverse_hostile='States 00(code4) and 01(code6) both map to001(code12); inverse state recovery requires retaining the deleted second bit. No original tag inverse is claimed.',floor_seam='s=4 is the exact right endpoint value; rational 63/16 and65/16 test both sides but are rejected by the encoded-integer machine domain.',remaining='All nodes of this literal finite source formula are audited at the changed minimal boundary tests. A universal native compiler, all machines/all floor seams and a faithful history extension remain open; this is distinct from source376 recorder validation.')

sources=[pin(ROOT/'../poly-assist/sources/arxiv/2609.16345v1/source/main.tex'),pin(ROOT/'../poly-assist/sources/arxiv/2609.33826/source/S6_arxiv.tex'),pin(ROOT/'../poly-assist/sources/arxiv/2609.10592v2/source/cappallo_log-exp_tags_v2.tex')]
out=dict(schema='Theory385IndependentSourceActionSupplements-v1',status='checked',source_pins=sources,source_lines={'25':[790,822],'26':[1380,1436],'43':[[742,767],[825,845],[1316,1333]],'44':[[118,190],[209,345],[445,514]]},circuits=circuit_receipt,tree=tree_receipt,deck=deck_receipt,tag=tag_receipt,authority='review-generated exact computational probes plus source-scoped derivations; root admission pending',automatic_promotions=0,native_composable=False,effort=dict(protected_implementation_units=4,administrative_reading_credit=0))
(D/'source-action-supplements-v1.json').write_text(json.dumps(out,indent=2,default=str))
print('Four source supplements checked;',len(nodes),'tag DAG nodes at',len(tag_rows),'inputs',flush=True)
