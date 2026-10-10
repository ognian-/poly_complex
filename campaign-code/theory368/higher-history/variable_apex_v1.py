"""Full-map relative coherence between changed apex choices of actual G5/G7."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory367/higher-history'))
import theory350_geometry as M
import theory352_geometry as W
import theory353_geometry as A
import general5_kernel_seams_v1 as G
import general_filler_lift_probe_v1 as L
def neg(c):return tuple((-n,v)for n,v in c)
def main():
    rows=[]
    for triple in [(2,3,2),(3,2,4),(1,2,3),(1,1,1)]:
        D,K=G.domain(*triple);_,E,_=G.kernel_correct(D,K)
        Z=D+neg(E);assert not M._domain_boundary(Z)
        aa=(Q(0),Q(0),Q(1));bb=(Q(1,3),Q(2,7),Q(1))
        Ca=M._cone(aa,Z);Cb=M._cone(bb,Z);H=M._cone(bb,Ca)
        assert M._domain_boundary(H)==G.collect(Ca,neg(Cb))
        Fa=L.target(Ca,K);Fb=L.target(Cb,K);FH=L.target(H,K)
        assert M.boundary(FH)==M.chain_dictionary(Fa+neg(Fb))
        rows.append(dict(triple=triple,total_winding=K,apex_a=list(map(str,aa)),apex_b=list(map(str,bb)),six_simplices=len(H),full_domain_and_target_boundary=True,formula='H6=F_K#cone_b(cone_a(D-E)); dH6=G5_a-G5_b',integral=True))
        print('apex6',triple,'full map simplices',len(H),'PASS',flush=True)
    # Tensor boundary with actual nonlinear maps and even sphere factor.
    f,g,h=[1,2],[2,1],[2,1]
    parts=[];six=[]
    for k,l,m in [(h[0],g[0],f[0]),(h[1],g[1],f[1])]:
        D,K=G.domain(k,l,m);_,E,_=G.kernel_correct(D,K);Z=D+neg(E)
        Ca=M._cone((Q(0),Q(0),Q(1)),Z);Cb=M._cone((Q(1,3),Q(2,7),Q(1)),Z)
        parts.append((W._first_factor(L.target(Ca,K)),W._first_factor(L.target(Cb,K))))
        six.append(W._first_factor(L.target(M._cone((Q(1,3),Q(2,7),Q(1)),Ca),K)))
    m,n=f;p,q=g;r,s=h;K2=W.sphere_cycle();middle=A.reduction_terms(f,g,h)[1]
    Ga=((1,parts[0][0],W.factor_power(K2,s*q*n)),(r*p*m,K2,parts[1][0]))+middle
    Gb=((1,parts[0][1],W.factor_power(K2,s*q*n)),(r*p*m,K2,parts[1][1]))+middle
    H8=((1,six[0],W.factor_power(K2,s*q*n)),(r*p*m,K2,six[1]))
    expected=Ga+tuple((-c,a,b)for c,a,b in Gb)
    assert A.tensor_dictionary(A.term_boundary(H8))==A.tensor_dictionary(expected)
    result=dict(schema='Theory368LiteralApexChoiceCoherence-v1',automatic_promotions=0,rows=rows,ambient8=dict(powers=f,after=g,third=h,formula='H8=H6(first) shuffle p#K + rpm K shuffle H6(second)',full_factor_map_boundary=True,expanded_simplices=A.expanded_count(H8)),written_all_positive_degrees_scope=True,original_Work2_cell_added=False,universal_coherator_operation_claimed=False,guards=['Z=D-E is literally closed in convex positive-exponent domain.','Both apex images use identical full F_K and retain every seam/cap.','Unnormalized constant simplices are retained.','Signed shuffle product is used with degree6/2.'])
    (OUT/'variable-apex-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
