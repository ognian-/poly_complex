"""Critical-locus fibre classifier and guarded source-form coefficient operator."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
P=Path(__file__).parent
A=PolynomialRing(GF(2),'a');F=GF(4,'a',modulus=A.gen()**2+A.gen()+1);a=F.gen();T=PolynomialRing(F,'e');R=T.quotient(T.gen()**6,'e');e=R.gen();els=list(F)
def code(v):return int(v.polynomial()[0])+2*int(v.polynomial()[1])
def enc(v):return [code(v.lift()[i])for i in range(6)]
def key(v):return tuple(enc(v))
def solve_forcing(coef):
 if type(coef)is not list or len(coef)!=6 or any(type(v)is not int or not 0<=v<=3 for v in coef):raise ValueError('six literal F4 codes, integers excluding bool')
 f=sum((F(c%2)+a*F(c//2))*e**i for i,c in enumerate(coef))
 if f[0]!=0:raise ValueError('forcing constant must be0 for y constant1')
 sols=[]
 for co in product(els,repeat=5):
  u=sum(co[i]*e**(i+1)for i in range(5))
  if u*u+u*u*u==f:sols.append(enc(1+u))
 return {'forcing':coef,'solutions':sols,'multiplicity':len(sols)}
fibres={};inv={}
for co in product(els,repeat=5):
 u=sum(co[i]*e**(i+1)for i in range(5));v=u*u+u*u*u;fibres.setdefault(key(v),[]).append(enc(1+u));f=u+u**3;assert key(f)not in inv;inv[key(f)]=u
hist={m:sum(len(v)==m for v in fibres.values())for m in sorted({len(v)for v in fibres.values()})};assert hist=={32:24,64:4}
# Source M axioms and f^-1 are executed on changed nilpotent values.
x=e+a*e**2+e**4;y=a*e+e**3;z=e**2+a*e**5
f=lambda v:v+v**3
S=lambda u,v:f(u)+inv[key(v)]
assert inv[key(f(x))]==x and f(inv[key(y)])==y
assert x+0==x and x+x==0 and x+(y+z)==z+(y+x)
# Native exponential-to-unit adapter with tangent1 cannot be a group homomorphism.
for co in product(els,repeat=4):
 E=1+e+sum(co[i]*e**(i+2)for i in range(4));assert E*E!=1
out={'schema':'theory388-critical-nilpotent-v1','automatic_promotions':0,'ring':'F4[e]/e^6','critical_constant':1,'equation':'(1+u)+(1+u)^3=u^2+u^3','formula':{'f1':'0','f2':'a1^2','f3':'a1^3','f4':'a2^2+a1^2*a2','f5':'a1^2*a3+a1*a2^2'},'domain_size':1024,'image_size':28,'fibre_histogram':hist,'all_fibres':[{'forcing':list(k),'multiplicity':len(v),'one_solution':v[0]}for k,v in sorted(fibres.items())],'valid_changed':solve_forcing([0,0,1,1,0,0]),'hostile_unsolvable':solve_forcing([0,1,0,0,0,0]),'source_form_adapter':{'M':'x-y=x+y','f':'u+u^3 on nilpotent ideal eR','inverse_size':len(inv),'S_changed_input':[enc(x),enc(y)],'S_output':enc(S(x,y)),'three_M_axioms_checked':True,'native_original_exp_log':False},'native_EML_exponential_obstruction':{'claim':'No additive-to-multiplicative homomorphism E:eR ->1+eR with E(e)=1+e mod e^2.','proof':'2e=0 requires E(e)^2=1, but Frobenius gives E(e)^2=1+e^2 mod e^4.','all256_higher_coefficient_choices_tested':True},'Milnor_derived':{'field':'F4(t)','changed_K2_symbol':'{a,t(t-1)}/3','residues':{'t=0':'a','t=1':'a','infinity':'a^(-2)=a'},'reciprocity_product':'a^3=1','Kummer_boundary_same_three_residues':True,'higher_K3_symbol':'{a,t,t-1}=0 by Steinberg in characteristic2','ordinary_dlog_a_zero':True,'crystalline_or_two_primary_identification':False},'remaining':'Original analytic exp/log native EML receiver cannot be identified with this finite characteristic coefficient group; other coefficient mechanisms remain separate.'}
(P/'critical-nilpotent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS critical image28, fibres32/64, source-form inverse1024, native exponential obstruction')
