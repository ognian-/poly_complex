"""Integral bar-to-cellular comparison on an actual changed nonabelian source."""
from pathlib import Path
from itertools import product
from math import comb
import json,gzip
D=Path(__file__).parent
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def b2(x):return x*(x-1)//2
def alpha(g,h):return g[0]*h[2]+b2(g[0])*h[1]
def beta(g,h):return g[2]*h[1]+g[0]*b2(h[1])
def theta(g,h,k):return -alpha(g,h)*k[1]
def delta2(f,g,h,k):return f(h,k)-f(mul(g,h),k)+f(g,mul(h,k))-f(g,h)
def delta3(f,g,h,k,l):return f(h,k,l)-f(mul(g,h),k,l)+f(g,mul(h,k),l)-f(g,h,mul(k,l))+f(g,h,k)
gs=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,2,1),(2,-1,3),(-2,-2,-1)]
for g,h,k in product(gs,repeat=3):
 assert delta2(alpha,g,h,k)==delta2(beta,g,h,k)==0
 assert delta2(lambda a,b:a[0]*b[1],g,h,k)==0
for g,h,k,l in product(gs,repeat=4):assert delta3(theta,g,h,k,l)==0
old=json.load(gzip.open('campaign-code/theory388/integral-history/heisenberg-cycle-v1.json.gz','rt'))
cycle=old['normalized_bar_cycle'];value=sum(r['coefficient']*theta(*r['triple'])for r in cycle);assert value==1
def dil(n,g):return(n*g[0],n*g[1],n*n*g[2])
covers=[]
for n in (2,4,5):
 correction=-n**3*(n-1)//2
 for g,h,k in product(gs,repeat=3):
  assert theta(dil(n,g),dil(n,h),dil(n,k))-n**4*theta(g,h,k)==correction*delta2(lambda a,b:a[0]*b2(b[1]),g,h,k)
 covers.append(dict(n=n,degree=n**4,orientation_image=sum(r['coefficient']*theta(*(dil(n,g)for g in r['triple']))for r in cycle),cochain_correction=correction,normalized_transfer='1/'+str(n**4)))
 # Wrong n^3 degree is rejected by the actual top cycle.
 assert covers[-1]['orientation_image']==n**4!=n**3
a,b,c=(1,0,0),(0,1,0),(0,0,1)
assert alpha(a,c)-alpha(c,a)==1 and beta(c,b)-beta(b,c)==1
out=dict(schema='Theory390HeisenbergIntegralComparison-v1',automatic_promotions=0,tests=[28,37,58],actual_group='H(Z) with (x,y,z)(x\',y\',z\')=(x+x\',y+y\',z+z\'+xy\')',actual_nonabelian_source='N x S1, N=H(Z)\\H(R), with projection to N. Presentation <a,b,c,d | [a,b]c^-1,[a,c],[b,c],[a,d],[b,d],[c,d]>. This replaces the original abelian attaching relations; the original Work2 map remains a distinct obligation.',geometric_realization='N is the mapping torus of the integral torus shear (y,z)->(y,z+y). Its mapping-cylinder CW chain complex has ranks(1,3,3,1), d2 sends the shear prism(ab) to -c, all other cellular differentials zero; orientation dx^dy^dz. Product with S1 supplies the declared four-dimensional source and literal cellular projection.',cellular_basis=dict(C1=['a','b','c'],C2=['ac','cb','ab-shear-prism'],C3=['positive-oriented-fundamental-cell']),integral_bar_map=dict(degree1='[g] -> (x_g,y_g,z_g)',degree2='[g|h] -> (alpha(g,h),beta(g,h),x_g*y_h)',degree3='[g|h|k] -> theta(g,h,k)',alpha='x_g*z_h+binom(x_g,2)*y_h',beta='z_g*y_h+x_g*binom(y_h,2)',theta='-(x_g*z_h+binom(x_g,2)*y_h)*y_k',higher_degrees='0'),chain_proof='delta(z)=-x cup y; delta(binom(x,2))=-x cup x. Hence alpha=x cup z+binom(x,2) cup y and beta=z cup y+x cup binom(y,2) are 2-cocycles. theta=-alpha cup y is a 3-cocycle. The third C2 coordinate x cup y has differential -c matching bar degree1. This proves all chain equations for arbitrary integer coordinates, including dF4=F3d=0.',homology_comparison='x,y give primitive H1; commutation tori ac and cb pair1 with alpha,beta; supplied singular fundamental cycle pairs+1 with theta. The finite cellular ranks then make the comparison an integral quasi-isomorphism on this nilmanifold. No inference identifies it with the original abelian Work2 source.',old_cycle_value=value,old_cycle_term_images=[dict(coefficient=r['coefficient'],triple=r['triple'],image=theta(*r['triple']))for r in cycle],exact_controls=dict(triple_cases=len(gs)**3,four_tuple_cases=len(gs)**4,cover_cases=3*len(gs)**3),covers=covers,cover_proof='D_n^*theta-n^4theta=-(n^3(n-1)/2) delta(x cup binom(y,2)). Thus top-degree n^4 is exact in integral cohomology; pointwise cochain equality is false in general. Cover transfer normalized by n^-4 respects the primitive class.',residual='An explicit nonoverlapping simplicial subdivision of every sheared fundamental-cube face is not supplied. This actual CW and integral comparison solve chain/orientation/cover data; source15 semisimplicial gluing still requires full vertex bijections if triangulated. Original physical/marked-map and arbitrary sevenary attachments remain pending.',advisory_only=True)
(D/'heisenberg-integral-comparison-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('orientation',value,'covers',[x['orientation_image']for x in covers])
