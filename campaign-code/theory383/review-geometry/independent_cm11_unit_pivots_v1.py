# Same independently built exterior matrices, but saturation uses exact unit elimination.
from pathlib import Path
src=(Path(__file__).parent/'independent_cm11_v1.py').read_text()
src=src.replace("D=M.transpose().smith_form(transformation=False);diag=[abs(int(D[i,i]))for i in range(min(D.dimensions()))if D[i,i]];assert diag==[1]*60",'''rowsd=[{j:ZZ(v)for j,v in enumerate(row)if v}for row in M.rows()]
pivots=[]
while any(rowsd):
 choices=[(len(row),i,j)for i,row in enumerate(rowsd)for j,v in row.items()if abs(v)==1]
 if not choices:
  nz=[row for row in rowsd if row];active=sorted(set(j for row in nz for j in row));N=matrix(ZZ,[[row.get(j,0)for j in active]for row in nz])
  print('unit pivots before residual',len(pivots),'residual',N.dimensions(),'gcd',gcd(list(N.list())),flush=True)
  S=N.transpose().smith_form(transformation=False);rest=[abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]]
  assert rest==[1]*(60-len(pivots));pivots.extend([{'remaining_smith_factor':x}for x in rest]);break
 _,i,j=min(choices);pivot=rowsd[i];sg=pivot[j];ops=[]
 for k,row in enumerate(rowsd):
  if k==i or j not in row:continue
  q=row[j]/sg;ops.append([k,int(q)])
  for l,v in pivot.items():
   row[l]=row.get(l,0)-q*v
   if not row[l]:del row[l]
 pivots.append({'row':i,'column':j,'unit':int(sg),'row_operations':ops});rowsd[i]={}
 assert len(pivots)<=60
assert len(pivots)==60;diag=[1]*60
(P/'unit-pivot-certificate-v1.json').write_text(json.dumps(pivots))''')
src=src.replace("'integer_transpose_smith':True","'integer_unit_pivot_elimination':True")
exec(compile(src,__file__,'exec'))
