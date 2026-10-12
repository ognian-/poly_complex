"""Separately callable actual addressed four-colour product graph constructor."""
from itertools import product,combinations
from math import prod
import json,argparse,sys

def execute(inp):
 if not isinstance(inp,dict)or set(inp)!={'schema','branching','cycle_length'}or inp['schema']!='Theory392FourColourInput-v1':raise ValueError('Exact input schema required')
 bs=inp['branching'];n=inp['cycle_length']
 if not isinstance(bs,list)or len(bs)!=4 or any(type(x)is not int or not 2<=x<=4 for x in bs):raise ValueError('Four integral branching counts2..4 required')
 if type(n)is not int or n!=3:raise ValueError('Cycle length3 required for literal originalT4 section')
 vertices=[];edges=[]
 for r in bs:
  vs=[(0,0)]+[(b,j)for b in range(r)for j in[1,2]];es=[]
  for b in range(r):es.extend([((0,0),(b,1),b,0),((b,1),(b,2),b,1),((b,2),(0,0),b,2)])
  vertices.append(vs);edges.append(es)
 counts=[sum(prod(len(edges[i])if i in I else len(vertices[i])for i in range(4))for I in combinations(range(4),k))for k in range(5)]
 return dict(schema='Theory392FourColourOutput-v1',branching=bs,vertices_by_colour=vertices,edges_by_colour=edges,cell_counts=counts,original_T4_section='Choosebranch0oneachcolour; phaseprojectionisrightinverse, allcubicalfacetspreserved.',unique_factorization='Componentwiseuniqueprefixofprescribedcolourdegreeonactualedgepaths.',native_composable=False,classification='separately-callable-checked-constructor; manualrootadmissionrequired',original_G_globular_map=False,Farsi_global_irreducibility=False,metric_guard='Insertedforcededgesdonotchangecylinderdiameter.',automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=execute(json.load(open(a.input)));print(json.dumps(out,sort_keys=True,indent=2))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status="guard-rejected",rejected=True,reason=str(e),automatic_promotions=0)));sys.exit(2)
