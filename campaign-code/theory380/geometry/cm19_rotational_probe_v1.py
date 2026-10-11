import itertools,json,pathlib,math
P=pathlib.Path(__file__).parent;Phi={1,2,4,5,7,8,9,13,16};rows=[];hits=[]
for n in (4,6,9,18):
 for a,b in itertools.product(range(1,19),repeat=2):
  if (a+n*b)%19==0:continue
  lift=a*pow(19,-1,n)%n;buckets=[[]for k in range(n)]
  for j in range(1,19):
   f=j*a//19;D=j*(a+n*b)//19-f-n*(j*b//19)
   for m in range(D):buckets[(f+m+1-lift*j)%n].append((-j)%19)
  assert sum(map(len,buckets))==9*n
  assert all(buckets[k].count(a)+buckets[(-k)%n].count((-a)%19)==1 for k in range(n)for a in range(1,19))
  # Q(zeta19)-rational summand for each cyclotomic factor of tau.
  for d in range(1,n+1):
   if n%d:continue
   inds=[k for k in range(n)if n//math.gcd(k,n)==d]
   assert len(inds)>0
   same=all(sorted(buckets[k])==sorted(buckets[inds[0]])for k in inds)
   match=[u for u in range(1,19)if same and {u*k%19 for k in buckets[inds[0]]}==Phi and len(buckets[inds[0]])==9]
   if match:hits.append(dict(n=n,a=a,b=b,order=d,indices=inds,type=buckets[inds[0]],scalings=match))
  rows.append(dict(n=n,a=a,b=b,bucket_dimensions=list(map(len,buckets)),holomorphic_character_buckets=[sorted(x)for x in buckets]))
(P/'cm19-rotational-probe-v1.json').write_text(json.dumps(dict(family='normalization y19=x^a(x^n-1)^b',n_values=[4,6,9,18],receivers=len(rows),hits=hits,rows=rows,automatic_promotions=0),indent=2));print('receivers',len(rows),'hits',len(hits));print(hits[:4])
