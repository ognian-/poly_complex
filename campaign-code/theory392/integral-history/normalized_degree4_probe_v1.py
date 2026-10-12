from pathlib import Path
import json,gzip,time
from sage.all import matrix,vector,QQ
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,add,br,var,f3,sg,G3=[ns[k]for k in('sub','add','br','var','f3','sg','G3')]
s4=[{g:var(f's{i}_{g}')for g in G3}for i in range(4)];f4=[]
for k in range(5):
 m={}
 for i in range(4):
  for g in G3:m[f's{i}_{g}']=sub(f3[k][g],sg[i-1])if k<i else(var(g)if k in[i,i+1]else sub(f3[k-1][g],sg[i]))
 f4.append(m)
r=json.load(gzip.open(D/'two-independent-fillings-v1.json.gz','rt'));target={tuple(w):c for w,c in r['difference']};cols=[];fillers=[];labels=[]
for i in range(4):
 for j in range(i+1,4):
  w=br(var(f's{i}_Z0'),var(f's{j}_Z1'))
  for k in[3,2,1,0]:w=add(w,sub(sub(w,f4[k+1]),s4[k]),-1)
  assert all(not sub(w,f4[k])for k in[1,2,3,4]);d=sub(w,f4[0]);assert all(not sub(d,f)for f in f3)
  cols.append(d);fillers.append(w);labels.append([i,j]);print('normalized4pair',i,j,'terms',len(w),'boundary',len(d),flush=True)
words=sorted(set(target).union(*(set(c)for c in cols)));A=matrix(QQ,len(words),len(cols),{(i,j):c[w]for j,c in enumerate(cols)for i,w in enumerate(words)if w in c});b=vector(QQ,[target.get(w,0)for w in words]);out=dict(schema='Theory392NormalizedDegree4Probe-v1',tests=[4],labels=labels,column_count=len(cols),coordinate_words=len(words),rank=A.rank(),augmented_rank=A.augment(b).rank(),automatic_promotions=0)
if out['rank']==out['augmented_rank']:
 co=A.solve_right(b);den=__import__('sage.all',fromlist=['lcm']).lcm(c.denominator()for c in co);fill={}
 for c,w in zip(co,fillers):fill=add(fill,w,c)
 assert sub(fill,f4[0])==target and all(not sub(fill,f4[k])for k in[1,2,3,4]);out.update(status='explicitnormalizeddegree4comparison',coefficients=list(map(str,co)),denominator=int(den),filler=[[list(w),str(c)]for w,c in sorted(fill.items())],integral=den==1)
else:
 # Independent leftkernelwitness on a basis ofrows givesexactspanobstruction.
 piv=list(A.transpose().pivots());rr=A.matrix_from_rows(piv);co=rr.solve_right(vector(QQ,[b[i]for i in piv]));res=b-A*co;ix=next(i for i,v in enumerate(res)if v);out.update(status='exactboundedobstructiontosixactualnormalizeddegeneracybrackets',coordinate_witness_word=words[ix],residual=str(res[ix]),coordinates_agree_on_pivot_rows=piv,unique_pivot_solution=list(map(str,co)),reopening='Otherdegree4Lie words, additionalindependentgenerators oractualhigherattachment mayfill; thissixcolumnspanisnotuniversalnonconfluence.')
(D/'normalized-degree4-comparison-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print(out['status'],out['rank'],out['augmented_rank'])
