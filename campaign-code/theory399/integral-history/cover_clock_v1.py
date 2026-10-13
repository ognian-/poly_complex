"""New3-primary Heisenberg cover and exact obstruction to a single retained physical clock."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent
mul=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
def scale(x,m):return(m*x[0],m*x[1],m*m*x[2])
def inverse(x,m):return(x[0]/m,x[1]/m,x[2]/(m*m))
reps=list(product(range(3),range(3),range(9)));points=[(Q(2,7),Q(5,11),Q(3,13)),(Q(7,19),Q(2,5),Q(11,23))];checks=0
for x in points:
 for g in reps:
  y=inverse(mul(g,x),3);assert scale(y,3)==mul(g,x);checks+=1
for g,h in product(reps,repeat=2):
 dx,dy=g[0]-h[0],g[1]-h[1];dz=g[2]-h[2]-dx*h[1];assert(dx%3==dy%3==dz%9==0)==(g==h)
for p in points:assert scale(scale(p,2),3)==scale(scale(p,3),2)==scale(p,6)
rows=[]
for k in range(1,19):
 # Sum_j exp(2pi i*k*j/9) vanishes unless9|k; use exact cyclotomic reduction.
 coeff=[sum(1 for j in range(9)if(k*j)%9==i)for i in range(9)]
 # Phi9(t)=t6+t3+1.
 for i in range(8,5,-1):
  a=coeff[i];coeff[i]=0;coeff[i-3]-=a;coeff[i-6]-=a
 assert all(c==0 for c in coeff)if k%9 else coeff[0]==9
 rows.append({'charge':k,'central_transfer_zero':k%9!=0,'reduced_root_sum':coeff})
out={'schema':'Theory399ChargedTernaryCoverClock-v1','receiver':'Original compact Gamma\\Heisenberg scalar smooth charged core, with changed D3 cover; tensor same actualPF module only through Phi_W conjugation','cover_degree':81,'all_coset_representatives':reps,'exact_preimage_checks':checks,'transfer':'U3* f(x,y,z)=1/81 sum_i,j=0..2;k=0..8 f((x+i)/3,(y+j)/3,(z+k+i*y)/9)','charge_tests':rows,'commuting_endomorphism_tower':'U2 U3=U3 U2=U6; adjoint transfers commute likewise. No unproved E2E3 equality is used.','closed_generator_identity':'For T=-(aX²+bY²+cZ²), T U3=U3 T_(9a,9b,81c) on the whole smooth core, hence the associated closed operators by closure.','physical_clock_obstruction':'If a or b is positive and c>0, a single time rescaling lambda satisfying T U3=lambda U3 T forces lambda=9 from horizontal principal symbol and lambda=81 from central symbol. No such lambda exists. The same argument gives m² versus m4 for every m>1. A multi-rate changed generator is eligible; the original prescribed force and clock cannot be identified by this cover alone.','retained_conditional_variance':'For horizontal unit characterf=e^(2pi ix), E3f=0 while E3(f*f)=1. Finite observation loses an actual smooth-core product; retained detail/memory is mandatory.','Farsi_guard':'The actual geometric generator anisotropy9/81 differs from a declared one-parameter Bratteli Laplacian eigenvalue law; a Cantor or higher-path identification does not supply its original metric/state normalization.','automatic_promotions':0}
(D/'charged-ternary-cover-clock-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('D3 degree81;charge18checks;physicalclock9versus81')
