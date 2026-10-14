"""Independent standard-library check of the sealed Q8 certificate and file pins."""
from pathlib import Path
from fractions import Fraction
from itertools import product
from collections import defaultdict
import gzip, hashlib, json
D=Path(__file__).resolve().parent
s=json.load(open(D/'seal-v1.json'))
for row in s['files']:
 b=Path(row['path']).read_bytes()
 assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256'],row['path']
o=json.load(gzip.open(D/'q8-periodicity-v1.json.gz','rt'))
old=json.load(gzip.open(D.parents[1]/'theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))
mul=old['quotient_multiplication'];e=o['identity'];N=[g for g in o['actual_elements'] if g!=e]
u={tuple(r[:4]):r[4] for r in o['normalized_bar_degree4_sparse']}
q={tuple(r[:3]):Fraction(r[3]) for r in o['normalized_rational_degree3_primitive']}
sep={tuple(r[:4]):r[4] for r in o['order8_separator_on_degree4_cochains']}
def faces(t):
 yield 1,t[1:]
 for j in range(len(t)-1):yield (-1)**(j+1),t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:]
 yield (-1)**len(t),t[:-1]
trans=defaultdict(int)
for t,a in sep.items():
 for sign,z in faces(t):
  if e not in z:trans[z]+=a*sign
assert all(x%8==0 for x in trans.values())
assert sum(a*u.get(t,0) for t,a in sep.items())%8==1
assert all((8*x).denominator==1 for x in q.values())
for t in product(N,repeat=4):assert sum(sign*q.get(z,0) for sign,z in faces(t))==u.get(t,0)
for t in product(N,repeat=5):assert sum(sign*u.get(z,0) for sign,z in faces(t))==0
receipt={'schema':'Theory411IntegralSealAndCertificateCheck-v1','status':'PASS','sealed_file_count':len(s['files']),'all_sealed_pins_match':True,'q8_checker_uses':'Python standard library only; original actual multiplication and exported sparse cochains; no Smith-form implementation','q8_separator_boundary_mod8_zero':True,'q8_separator_value_on_u_mod8':1,'q8_boundary_certificate_8q_integral':True,'q8_dq_equals_u':True,'q8_all_16807_cocycle_checks':True,'authority':'independent certificate reconstruction, not formal kernel proof','automatic_promotions':0}
(D/'seal-certificate-validation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
