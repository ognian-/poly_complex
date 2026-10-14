"""Static nonflatness survives, but Frobenius kills its positive Tor transitions."""
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for m in [2,5,10,11]:
 # R=F3[e]/e^m. Resolution alternates e and e^(m-1).
 mul=lambda a,b:a+b if a+b<m else None
 frob=lambda a:3*a if a is not None and 3*a<m else None
 coeff=lambda i:0 if i==0 else (2 if i==1 and 2<m else None)
 tests=[]
 for i in range(1,13):
  di=1 if i%2 else m-1
  lhs=mul(di,coeff(i))if coeff(i)is not None else None
  rhs=mul(frob(di),coeff(i-1))if frob(di)is not None and coeff(i-1)is not None else None
  assert lhs==rhs
  tests.append(dict(degree=i,coefficient_exponent=coeff(i),chain_square=True,mod_e_map=0))
 rows.append(dict(thickness=m,checks=tests))
out=dict(schema='Theory404FrobeniusDerivedTransition-v1',automatic_promotions=0,actual_receiver='R=F3[e]/e10 and actual absolute Frobenius, augmentation toF3',checks=rows,
 chain_map='The standard free resolution ... --e-->R--e^(m-1)-->R--e-->R ofF3 has a Frobenius-semilinear chain map f0=F, f1=e²F, fi=0 fori>=2. Since F(e)=e³ and F(e^(m-1))e²=e^(3m-1)=0, every square commutes.',
 consequence='Static Tor_i^R(F3,F3)=F3 remains for everyi>=0. However the induced Frobenius transition on these groups is identity indegree0 andzero in everypositive degree. Therefore their Frobenius direct colimit is zero inpositive degrees. The old static derived defect alone does not obstruct this direct-colimit comparison.',
 cotangent='On the two-term cotangent presentation R --m e^(m-1)-->R, absolute Frobenius induces zero inbothdegrees: d(e³)=0 and the relation(e^m)^3 has coefficient e^(2m)=0. For m10 this agreeswith the two surviving finite-stage9-dimensional groups being killed in the directlimit.',
 guards=['Direct Frobenius colimits are not the original inverse-Frobenius Witt/Galois tower or solid completed inverse limit.','No natural inverse-Frobenius roots inR were constructed.','A finite-stage nonflatness result cannot be promoted into a failure of every derived directlimit.'],native_ports=0)
(D/'derived-transition-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS four thicknesses,48 exact chain squares; positive Tor transitions vanish')
