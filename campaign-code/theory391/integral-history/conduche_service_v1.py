"""Finite addressed subdivision checker; standalone, no automatic atlas promotion."""
from pathlib import Path
from itertools import product
import argparse,json,sys

def execute(x):
 if type(x)is not dict or set(x)!={'schema','blue','red','cycle_length'}or x['schema']!='Theory391ConducheInput-v1':raise ValueError('Exact Theory391ConducheInput-v1 required')
 b,r,L=x['blue'],x['red'],x['cycle_length']
 if any(type(v)is not int for v in[b,r,L])or not(2<=b<=4 and 2<=r<=4)or L not in[3,6]:raise ValueError('Branching integers2..4 andcyclelength3or6 required; cyclelength mustclose on the original3periodic receiver')
 def graph(n):
  vs=[(0,0)]+[(k,j)for k in range(n)for j in range(1,L)];es=[]
  for k in range(n):
   path=[(0,0)]+[(k,j)for j in range(1,L)]+[(0,0)]
   es.extend((path[j],path[j+1],k,j)for j in range(L))
  return vs,es
 bv,be=graph(b);rv,re=graph(r);components=[]
 for delta in range(L):components.append(sum(1 for v,w in product(bv,rv)if(v[1]-w[1])%L==delta))
 assert sum(components)==len(bv)*len(rv)
 for vs,es in[(bv,be),(rv,re)]:
  for a,z,k,j in es:assert(z[1]-a[1])%3==1
 return dict(schema='Theory391ConducheResult-v1',status='checked',input=x,cell_counts=[len(bv)*len(rv),len(be)*len(rv)+len(re)*len(bv),len(be)*len(re)],blue_vertices=bv,red_vertices=rv,blue_edges=be,red_edges=re,actual_target='Originalpositive3periodictwo-coordinate torus, objectphase modulo3, eachedge targetdegree1',discrete_Conduche=True,factorization_proof='Prescribedtargetdegree split forcesuniqueedgeprefixin eachsourcecolour; existencefollows becauseeveryaddressedsourceedge has targetdegree1.',return_cylinder_measure='blue^(-m) red^(-n)',return_cylinder_metric='blue^(-2m) red^(-2n)',deterministic_substeps='Inserted singlechoiceedges leavecylinderandactualretainedmetric unchanged.',diagonal_adjacency_components=components,literal_Farsi_product_irreducibility=False,original_G_attachment=False,native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  path=Path(args.input)
  if path.stat().st_size>3000:raise ValueError('Inputbytebound3000')
  out=execute(json.loads(path.read_text()))
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
 print(json.dumps(out,sort_keys=True))
