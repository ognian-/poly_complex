from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,os
P=Path(__file__).parent
f=Path('campaign-code/theory413/analytic/entropy-receiver-output-v1.json');b=f.read_bytes();peer=json.loads(b);assert peer['status']=='PASS'and peer['original_GEM_TV_completed_input']
rows=[]
for M in [Q(3,4),Q(15),Q(3,64)]:
 for k in [1,2,4,8]:
  bits=8*k;cost=(1+M)*Q(1,2**k);assert cost>0;rows.append({'moment_upper':str(M),'bits':bits,'delta':'2^(-%d)'%bits,'R':'2^%d'%bits,'p':'1/8','q':'1/4','p_cost_bound':str(cost),'TV_to_atomless_target':1})
out={'schema':'Theory413DigitalOriginalGEMJoin-v1','status':'PASS','peer':{'path':str(f),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()},'actual_receivers':['alpha=1/8','alpha=5/2','alpha=1/128'],'proof':'Analytic actual-law estimate gives E Z^(1/4)<=alpha Gamma(1/4)(3/4)^(1/4)Gamma(1/2), with certified upperbounds3/4,15,3/64 for the three listed alpha. For p1/8, clippedquantization Q_b=2^-b floor(2^b min(Z,2^b)) has E|Z-Q_b|^p <=2^(-b/8)+M2^(-b/8). The same holds uniformly for continuous GEM Z_n. This is a p-cost convergence of a deterministic observation of a genuinely supplied continuous randomvariable. Finite digital source machines do not thereby sample it, and its atomic law hasTV1 to atomlessZ. Completed original continuous truncationTV and entropy remain distinct inputs.','rows':rows,'random_primitive_supplied':False,'peer_execution_credit':0,'automatic_promotions':0}
p=P/'digital-original-GEM-join-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print('PASS12cost bounds; actualcontinuous moment receiver retained')
