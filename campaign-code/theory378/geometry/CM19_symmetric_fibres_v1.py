"""Exact new special-fibre quotient/Prym type sieve for all symmetric residues."""
import json,pathlib,hashlib,itertools
P=pathlib.Path(__file__).parent;Phi={1,2,4,5,7,8,9,13,16};rows=[];hits=[]
for a,b in itertools.product(range(1,19),repeat=2):
 d=(-a-2*b)%19
 if not d:continue
 plus=[];minus=[];multiplicities=[]
 for j in range(1,19):
  f=j*a//19;D=j*(a+2*b)//19-f-2*(j*b//19);multiplicities.append(D)
  for m in range(D):(plus if (f+m+1-a*j)%2==0 else minus).append((-j)%19)
 assert len(plus)==len(minus)==9 and len(set(plus))==len(set(minus))==9
 assert all((k in plus)!=((19-k)in plus)for k in range(1,19));assert all((k in minus)!=((19-k)in minus)for k in range(1,19))
 matches=[]
 for tag,v in [('quotient',plus),('Prym',minus)]:
  for u in range(1,19):
   if {(u*k)%19 for k in v}==Phi:matches.append(dict(factor=tag,Galois_multiplier=u))
 if matches:hits.append(dict(a=a,b=b,matches=matches))
 rows.append(dict(a=a,b=b,infinity_residue=d,quotient_type=sorted(plus),Prym_type=sorted(minus),matches=matches))
assert len(rows)==306 and hits==[]
(P/'CM19-all-symmetric-special-fibres-v1.json').write_text(json.dumps(dict(schema='Theory378CM19ActualSymmetricFibreSieve-v1',curve='Smooth projective normalization of y^19=x^a(x^2-1)^b, 1<=a,b<=18 and a+2b nonzero mod19',actual_automorphism='tau(x,y)=(-x,(-1)^a*y)',actual_quotient='u=x^2, v=y/x^a; v^19=u^(-9a)*(u-1)^b',source_genus=18,quotient_and_Prym_dimensions=[9,9],parameter_pairs=306,Galois_factor_tests=306*2*18,target_type=sorted(Phi),rows=rows,hits=hits,all_special_fibres_excluded=False,nondeck_correspondences_excluded=False,automatic_promotions=0),indent=2)+'\n');print('PASS306actual symmetric fibres;11016 factor type tests;0hits')
