from pathlib import Path
src=(Path(__file__).parent/'independent_cm11_v1.py').read_text()
replacement=r'''rowsd=[{j:ZZ(v)for j,v in enumerate(row)if v}for row in M.rows()]
pivots=[];bezout_ops=[]
def sumrow(a,b,s,t):return {j:v for j in set(a)|set(b)if (v:=s*a.get(j,0)+t*b.get(j,0))}
while any(rowsd):
 choices=[(len(row),i,j)for i,row in enumerate(rowsd)for j,v in row.items()if abs(v)==1]
 if not choices:
  _,i,j=min((abs(v),i,j)for i,row in enumerate(rowsd)for j,v in row.items())
  while abs(rowsd[i][j])!=1:
   for k,row in enumerate(rowsd):
    if k==i or j not in row:continue
    a=rowsd[i][j];b=row[j];g,s,t=xgcd(a,b);old=rowsd[i].copy();other=row.copy()
    rowsd[i]=sumrow(old,other,s,t);rowsd[k]=sumrow(old,other,-b//g,a//g);bezout_ops.append(['row',i,k,int(s),int(t),int(-b//g),int(a//g)])
   for l in list(rowsd[i]):
    if l==j:continue
    a=rowsd[i][j];b=rowsd[i][l];g,s,t=xgcd(a,b)
    for row in rowsd:
     u=row.get(j,0);v=row.get(l,0);w=s*u+t*v;z=(-b//g)*u+(a//g)*v
     if w:row[j]=w
     else:row.pop(j,None)
     if z:row[l]=z
     else:row.pop(l,None)
    bezout_ops.append(['column',j,l,int(s),int(t),int(-b//g),int(a//g)])
   if abs(rowsd[i][j])==1:break
   if any(k!=i and j in row for k,row in enumerate(rowsd)):continue
   d=rowsd[i][j];bad=[(k,l)for k,row in enumerate(rowsd)for l,v in row.items()if v%d]
   assert bad,'remaining elementary divisor is nonunit'
   k,l=bad[0];rowsd[i]=sumrow(rowsd[i],rowsd[k],1,1);bezout_ops.append(['row-add',i,k])
  choices=[(len(rowsd[i]),i,j)]
 _,i,j=min(choices);pivot=rowsd[i];sg=pivot[j];ops=[]
 for k,row in enumerate(rowsd):
  if k==i or j not in row:continue
  q=row[j]/sg;ops.append([k,int(q)])
  for l,v in pivot.items():
   row[l]=row.get(l,0)-q*v
   if not row[l]:del row[l]
 pivots.append({'row':i,'column':j,'unit':int(sg),'row_operations':ops,'preceding_bezout_operations':bezout_ops});bezout_ops=[];rowsd[i]={}
 assert len(pivots)<=60
assert len(pivots)==60;diag=[1]*60
(P/'unit-pivot-certificate-v1.json').write_text(json.dumps(pivots))'''
src=src.replace("D=M.transpose().smith_form(transformation=False);diag=[abs(int(D[i,i]))for i in range(min(D.dimensions()))if D[i,i]];assert diag==[1]*60",replacement)
src=src.replace("'integer_transpose_smith':True","'integer_unit_pivot_and_bezout_elimination':True")
exec(compile(src,__file__,'exec'))
