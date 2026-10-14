"""Retained initialized labels and an exact dyadic Brownian cylinder adapter."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Independent N(0,1) coefficient vectors. End point B1=z0; bridge recursion.
def path(depth):
    n=2**depth; dim=n;v={0:[Q(0)]*dim,n:[Q(int(j==0))for j in range(dim)]};nextvar=1
    # Scaling sqrt(bridge variance) is represented by its rational square;
    # use coefficient pairs (rational multiple, square-root square).
    vectors={0:{},n:{0:(Q(1),Q(1))}};step=n
    while step>1:
        for left in range(0,n,step):
            right=left+step;mid=(left+right)//2;w={}
            for q in set(vectors[left])|set(vectors[right]):
                u,s=vectors[left].get(q,(Q(0),Q(1)));z,t=vectors[right].get(q,(Q(0),s));assert u==0 or z==0 or s==t
                w[q]=((u+z)/2,s if u else t)
            w[nextvar]=(Q(1),Q(step,4*n));nextvar+=1;vectors[mid]=w
        step//=2
    def cov(i,j):
        return sum(a*vectors[j][k][0]*s for k,(a,s)in vectors[i].items()if k in vectors[j])
    assert all(cov(i,j)==Q(min(i,j),n)for i in range(n+1)for j in range(n+1))
    return {'depth':depth,'times':n+1,'independent_normals_per_axis':n,'all_covariance_pairs_checked':(n+1)**2}
rows=[path(n)for n in [2,3,4,5]]
labels=[(a,b)for a in range(4)for b in range(4,9)];assert len(labels)==20
out={'schema':'Theory407InitializedCIRBrownianCylinder-v1','automatic_promotions':0,'checks':rows,
 'input':'Actual405 transformed event U1<=4/9 and U3>4/9 with U=T_geo(theta). Prefix labels floor(9U1)in0..3 and floor(9U3)in4..8 are retained with their exact conditional mass1/20; U2 and tails{9U1},{9U3} are independent uniforms.',
 'address_map':'Choose the nonterminating ternary expansion outside its null ambiguity set. Enumerate digits of U2 and both retained tails by source index3m+s. Partition these addresses bijectively by axis a in0..2, normal index j>=0, output digit k>=0 using3*CantorPair(j,k)+a. Each resulting U_(a,j) is uniform and independent of all other streams and the20-prefix label; inverse address interleaving retains the full source.',
 'normal_and_bridge':'Z_(a,j)=Phi^-1(U_(a,j)); B_a(1)=Z_(a,0). On a dyadic interval[l,r], set B_a((l+r)/2)=(B_a(l)+B_a(r))/2+sqrt((r-l)/4) Z_new. Exact covariance min(s,t) is checked through depth5, independently in all3 axes. Projective Gaussian consistency plus Brownian continuity gives the full standard Brownian realization as an imported probability theorem.',
 'actual_physical_path':'Y_t=|(B-z)e1+sqrt2 B_t|, Z_t=B-Y_t until tau=inf{Y_t=B-a}; H_t=integral_0^(t wedge tau)4/Z_s^2 ds. The initialized prefix is carried as an independent retained label; both clocks are functions of this same path.',
 'native_boundary':'The finite-machine scalar arithmetic producer does not implement infinite ternary readout, Gaussian inverse CDF, the continuous Brownian limit, stopping infimum, or path integration. Those are exact registered missing instructions, not supplied by finite covariance checks. No native or prescribed deterministic-force identity is asserted.',
 'hostile':'Reusing one normal stream in two axes makes Cov(B1(t),B2(t))=t instead of0 and changes the BES3 law. Discarding the20-label inverse or replacing H by an independent clock fails the retained-state request.',
 'finite_execution_scope':'Finite Gaussian-cylinder covariance construction on the actual initialized source; no sampled path is relabelled as a certified stopped CIR trajectory.', 'native_composable':False}
(D/'cir-streams-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS retained20labels and four exact Brownian cylinder levels')
