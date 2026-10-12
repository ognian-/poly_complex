"""Independent integer replay of coordinate splitting; no Smith/elimination call."""
from sage.all import matrix,ZZ,identity_matrix
from pathlib import Path
import gzip,json,sys,itertools,collections,time,hashlib
P=Path(__file__).parent;kind=sys.argv[1];start=time.time()
def get(s):return json.loads(gzip.decompress((P/s).read_bytes()))
a=get(kind+'-matrix-v1.json.gz');c=get(kind+'-coordinate-split-certificate-v1.json.gz');nr,nc=a['shape'];ids=c['selected_ambient_rows'];r=len(ids)
M=matrix(ZZ,c['restricted_matrix']);U=matrix(ZZ,c['left']);W=matrix(ZZ,c['right_first_columns']);I=identity_matrix(ZZ,r)
assert M.dimensions()==(r,nc) and U.dimensions()==(r,r) and W.dimensions()==(nc,r)
assert all(dict(a['rows'][i])=={j:int(x)for j,x in enumerate(M[k])if x}for k,i in enumerate(ids))
R=W*U;assert M*R==I
bad=matrix(ZZ,R);row=next(j for j in range(nc)if any(M[:,j]));bad[row,0]+=1;assert M*bad!=I
# Weights of the actual five-pair norm-one Hodge torus on the ten embeddings.
w=[tuple(int(i==j)for i in range(5))for j in range(5)]+[tuple(-int(i==j)for i in range(5))for j in range(5)]
degs=(3,3)if kind=='A2-33'else(2,2,2);tot={(0,)*5:1}
for deg in degs:
 local=collections.Counter(tuple(sum(w[j][i]for j in S)for i in range(5))for S in itertools.combinations(range(10),deg));new=collections.Counter()
 for x,n in tot.items():
  for y,m in local.items():new[tuple(x[i]+y[i]for i in range(5))]+=n*m
 tot=new
assert tot[(0,)*5]==r
out=dict(block=kind,ambient_shape=[nr,nc],invariant_weight_dimension=r,integral_identity='M*(W*U)=I',exact_integer_right_inverse=True,selected_entries_independently_matched=True,all_primes_saturated_including=[2,3],changed_single_entry_rejected=True,right_inverse_max_bit_length=max(abs(int(x)).bit_length()for x in R.list()),elapsed_seconds=time.time()-start,authority='Exact integer replay plus written invariant-subspace proof; no root admission',automatic_promotions=0)
(P/(kind+'-independent-replay-v1.json')).write_text(json.dumps(out,indent=2));print(json.dumps(out))
