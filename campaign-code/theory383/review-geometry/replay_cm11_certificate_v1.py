from pathlib import Path
src=(Path(__file__).parent/'independent_cm11_v1.py').read_text();src=src.split("D=M.transpose().smith_form(transformation=False);diag=[abs(int(D[i,i]))for i in range(min(D.dimensions()))if D[i,i]];assert diag==[1]*60")[0]
exec(compile(src,__file__,'exec'))
rows=[{j:int(v)for j,v in enumerate(row)if v}for row in M.rows()]
cert=json.loads((P/'unit-pivot-certificate-v1.json').read_text());opcount=0
for pivot in cert:
 for op in pivot['preceding_bezout_operations']:
  opcount+=1
  if op[0]=='row-add':
   _,i,k=op;old=rows[i];other=rows[k];rows[i]={j:old.get(j,0)+other.get(j,0)for j in set(old)|set(other)if old.get(j,0)+other.get(j,0)}
  else:
   typ,i,j,s,t,u,v=op;assert s*v-t*u==1
   if typ=='row':
    a,b=rows[i],rows[j];keys=set(a)|set(b);rows[i]={k:s*a.get(k,0)+t*b.get(k,0)for k in keys if s*a.get(k,0)+t*b.get(k,0)};rows[j]={k:u*a.get(k,0)+v*b.get(k,0)for k in keys if u*a.get(k,0)+v*b.get(k,0)}
   else:
    for row in rows:
     a,b=row.get(i,0),row.get(j,0);w,z=s*a+t*b,u*a+v*b
     if w:row[i]=w
     else:row.pop(i,None)
     if z:row[j]=z
     else:row.pop(j,None)
 i,j,unit=pivot['row'],pivot['column'],pivot['unit'];assert abs(unit)==1 and rows[i][j]==unit
 want=[[k,row[j]//unit]for k,row in enumerate(rows)if k!=i and j in row];assert want==pivot['row_operations']
 for k,q in want:
  for col,a in rows[i].items():
   rows[k][col]=rows[k].get(col,0)-q*a
   if not rows[k][col]:del rows[k][col]
 assert all(j not in row for k,row in enumerate(rows)if k!=i)
 rows[i]={}
assert len(cert)==60 and not any(rows)
out={'status':'PASS','unit_pivots':60,'unimodular_bezout_operations_replayed':opcount,'remaining_matrix_zero':True,'coefficient_ring':'Z','automatic_promotions':0}
(P/'certificate-replay-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
