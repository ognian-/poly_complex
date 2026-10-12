"""Bounded exact affine bar-cycle integration. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,sys
E=(0,0,0)
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def det(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1])
def execute(z):
 if type(z)is not dict or set(z)!={'schema','cycle','orientation'}or z['schema']!='HeisenbergAffineCycleInput-v1' or z['orientation']!='dx^dy^dz':raise ValueError('Exact schema, cycle, orientation dx^dy^dz required')
 if type(z['cycle'])is not list or not 1<=len(z['cycle'])<=64:raise ValueError('1..64 terms')
 bd=Counter();vol=Q(0);simp=[]
 for row in z['cycle']:
  if type(row)is not dict or set(row)!={'triple','coefficient'}or type(row['coefficient'])is not int or not 0<abs(row['coefficient'])<=32:raise ValueError('Strict term fields and nonzero bounded integer coefficient')
  t=row['triple']
  if type(t)is not list or len(t)!=3 or any(type(g)is not list or len(g)!=3 or any(type(a)is not int or abs(a)>128 for a in g)for g in t):raise ValueError('Three bounded integral group triples')
  g,h,k=map(tuple,t);c=row['coefficient']
  if E in(g,h,k):raise ValueError('Normalized bar entries must be nonidentity')
  for pair,sg in[((h,k),1),((mul(g,h),k),-1),((g,mul(h,k)),1),((g,h),-1)]:
   if E not in pair:bd[pair]+=c*sg
  vs=[E,g,mul(g,h),mul(mul(g,h),k)];v=Q(c*det(*vs[1:]),6);vol+=v;simp.append({'vertices':vs,'signed_integral':str(v)})
 bad=[{'pair':p,'coefficient':c}for p,c in sorted(bd.items())if c]
 if bad:return {'status':'guard-rejected','reason':'Nonzero normalized bar boundary','boundary':bad,'automatic_promotions':0}
 return {'schema':'HeisenbergAffineCycleResult-v1','status':'checked','coefficient_ring':'Z','boundary_zero':True,'affine_simplices':simp,'orientation':'dx^dy^dz','normalized_integral':str(vol),'primitive_fundamental_class':abs(vol)==1,'class_multiple':str(vol),'authority':'exact finite computation with written equivariant straightening proof','guard':'Singular fundamentalclass whenintegral±1; no nonoverlappingcellulartriangulation orHodgecycleclaim','native_composable':False,'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>40000:raise ValueError('40000byte limit')
  z=json.loads(f.read_text(),object_pairs_hook=lambda ps:dict_unique(ps));o=execute(z)
 except(ValueError,TypeError,KeyError,OSError)as e:o={'status':'guard-rejected','reason':str(e),'automatic_promotions':0}
 print(json.dumps(o,sort_keys=True));return 0 if o['status']=='checked' else 2

def dict_unique(ps):
 d={}
 for k,v in ps:
  if k in d:raise ValueError('Duplicate JSON key')
  d[k]=v
 return d
if __name__=='__main__':sys.exit(main())
