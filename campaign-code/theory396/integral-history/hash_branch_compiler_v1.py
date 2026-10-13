from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent
class Compiler:
 def __init__(self):self.nodes=[]
 def const(self,q):self.nodes.append(dict(op='input-or-constant',value=str(q)));return Q(q)
 def hash(self,a,b):
  if a==b:raise ValueError('hashzero denominator')
  q=1/(a-b);self.nodes.append(dict(op='hash',a=str(a),b=str(b),denominator=str(a-b),result=str(q)));return q
 def inv(self,a):return self.hash(a,Q(0))
 def sub(self,a,b):
  if a==b:self.nodes.append(dict(op='guarded-equality-branch',result='0'));return Q(0)
  return self.inv(self.hash(a,b))
 def add(self,a,b):return self.sub(a,self.sub(Q(0),b))
 def square(self,a):
  if a in[0,1]:self.nodes.append(dict(op='guarded-unit-branch',value=str(a)));return a
  return self.sub(a,self.inv(self.add(self.inv(a),self.inv(self.sub(Q(1),a)))))
 def mul(self,a,b):
  # polarization with2^-1 remains a hash/arithmeticmacro; exactdivisionby2 =hash inversion of doubled inverse.
  p=self.sub(self.sub(self.square(self.add(a,b)),self.square(a)),self.square(b))
  return Q(0)if not p else self.inv(self.add(self.inv(p),self.inv(p)))
rows=[]
for a,b in product([Q(-2),Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1),Q(2),Q(3)],repeat=2):
 c=Compiler();v=c.mul(a,b);assert v==a*b;rows.append(dict(a=str(a),b=str(b),result=str(v),trace=c.nodes))
# Exactprincipal-logfloor semantics as rationalturns, avoidingnumericbranchcutrounding.
def J(u):
 n=u.numerator//u.denominator;f=u-n;theta=Q(1,2)-f;assert -Q(1,2)<theta<=Q(1,2);return u-Q(1,2)+theta
seams=[]
for k in range(-3,4):
 for e in[-Q(1,10**8),Q(0),Q(1,10**8)]:
  u=Q(k)+e;v=J(u);assert v==u.numerator//u.denominator;seams.append(dict(u=str(u),J=str(v),at_cut=e==0))
# Actualchangedternarytagproduction throughsource'sexactmarkedintegerencoding.
P={0:[1,2],1:[2,0,1],2:[]};tag=[]
for n in range(2,5):
 for w in product(range(3),repeat=n):
  s=3**n+sum(a*3**i for i,a in enumerate(w));front=s%3;append=P[front];out=list(w[2:])+append;expected=3**len(out)+sum(a*3**i for i,a in enumerate(out));q=s//9;marker=3**(n-2);prodcode=sum(a*3**i for i,a in enumerate(append));got=q+marker*(prodcode+3**len(append)-1);assert got==expected;tag.append(dict(word=w,input=s,output=out,encoded_output=got))
out=dict(schema='Theory396HashHuaAndPrincipalBranchCompilation-v1',test=44,source_actions=[24,27,44],hash_primitive='a#b=1/(a-b) withterminals0,1andexplicitguardedequality/unitdispatch',changed_arithmetic_inputs=rows,hash_compilation='Subtractionis reciprocal(a#b)wherea!=b; squareusesHua(a,1), witha0,1 dispatched; multiplicationusespolarizationandhashdivisionby2. Everyintermediatehashdenominatorissaved. Thiscompilesarithmeticintothedeclaredchangedpartialhashlanguage.',actual_principal_branch_seams=seams,changed_ternary_tag_inputs=tag,real_output_guard='Thehashlanguagewithrationalterminalsremainsrationalvalued. Exactexp1 needs acomputable-realname ortranscendentalprimitive; finitehashmacrodoesnotproveoriginalEMLcompleteness.',signature_guard='Equality/unitdispatchandhashareexplicitnewprimitives. Theoriginalbinarytagtable isunchanged anditscanonicalreciprocallengthobstructionpersists. SourceHSI signature +,* ,power,1 doesnotincludehash orbranchdispatch.',source44_guard='Theternaryproductionis a changedexactsource-eligible taginstance. Itsintegerformula isverifiedatallmarkedlength2..4inputs; sourceprincipalLogendpointsemanticsischeckedexactly. ThisisnotanactualTMcompilation oftheoriginalregisterlanguage noraphysicalclocksemiconjugacy.',automatic_promotions=0)
(D/'hash-branch-compiler-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('hash64,branch21,ternarytags',len(tag))
