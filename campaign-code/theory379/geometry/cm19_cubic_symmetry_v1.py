import json,pathlib,itertools
P=pathlib.Path(__file__).parent;Phi={1,2,4,5,7,8,9,13,16};rows=[];hits=[];induced=[]
for a,b in itertools.product(range(1,19),repeat=2):
 if (a+3*b)%19==0:continue
 buckets=[[],[],[]]
 for j in range(1,19):
  f=j*a//19;D=j*(a+3*b)//19-f-3*(j*b//19)
  for m in range(D):buckets[(f+m+1-a*j)%3].append((-j)%19)
 assert list(map(len,buckets))==[9,9,9]
 ind=set(buckets[1])==set(buckets[2]);matches=[]
 for u in range(1,19):
  if {u*k%19 for k in buckets[0]}==Phi:matches.append(['quotient',u])
  if ind and {u*k%19 for k in buckets[1]}==Phi:matches.append(['Prym',u])
 if matches:hits.append([a,b,matches])
 if ind:induced.append([a,b])
 rows.append(dict(a=a,b=b,quotient_type=sorted(buckets[0]),Prym_two_buckets=[sorted(x)for x in buckets[1:]],Prym_induced_from_E19=ind,matches=matches))
assert len(rows)==306 and len(induced)==18 and not hits
(P/'cm19-cubic-symmetry-v1.json').write_text(json.dumps(dict(curve='y^19=x^a(x^3-1)^b',genus=27,quotient_genus=9,Prym_dimension=18,rows=rows,induced_pairs=induced,hits=hits,target_type=sorted(Phi),all_CM19_seed_cycles_excluded=False,automatic_promotions=0),indent=2))
print('PASS306new five-branch curves;18 induced Pryms;zero target matches')
