from sage.all import matrix,GF,ZZ
from pathlib import Path
import gzip,json,sys,time
P=Path(__file__).parent;kind=sys.argv[1];start=time.time();d=json.loads(gzip.decompress((P/(kind+'-matrix-v1.json.gz')).read_bytes()));nr,nc=d['shape'];print('loaded',nr,nc,flush=True)
piv={};ids=[]
for i,row in enumerate(d['rows']):
 x=0
 for j,v in row:
  if v%2:x^=1<<j
 while x:
  j=x.bit_length()-1
  if j in piv:x^=piv[j]
  else:piv[j]=x;ids.append(i);break
rank=len(ids);print('mod2 rank',rank,flush=True)
M=matrix(ZZ,rank,nc,{(k,j):v for k,i in enumerate(ids)for j,v in d['rows'][i]});print('restricted',M.dimensions(),flush=True)
S,U,V=M.smith_form();diag=[abs(int(S[i,i]))for i in range(rank)];print('Smith factors',sorted(set(diag)),flush=True)
raw=json.dumps(dict(block=kind,selected_ambient_rows=ids,restricted_matrix=[list(map(int,r))for r in M.rows()],smith=diag,left=[list(map(int,r))for r in U.rows()],right_first_columns=[list(map(int,r))for r in V[:,:rank].rows()]),separators=(',',':')).encode();(P/(kind+'-coordinate-split-certificate-v1.json.gz')).write_bytes(gzip.compress(raw,mtime=0))
out=dict(block=kind,shape=d['shape'],mod2rank=rank,restricted_smith=diag,saturated_coordinate_split=all(x==1 for x in diag),elapsed_seconds=time.time()-start,automatic_promotions=0);(P/(kind+'-coordinate-split-result-v1.json')).write_text(json.dumps(out));print('DONE',out,flush=True)
