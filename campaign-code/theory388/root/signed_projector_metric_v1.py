"""Two actual signed CM11 curve choices, retained metrics and Galois orbit."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,ZZ,matrix,vector,lcm

HERE=Path(__file__).resolve().parent;R=HERE.parents[2]
def enc(M):return [[str(x)for x in row]for row in M.rows()]
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())

def main():
    a='campaign-code/theory388/geometry/CM11-order-pairing-v1.json'
    b='campaign-code/theory388/geometry/CM11-integral-composition-v1.json'
    inputs=[pin(a),pin(b)];o=json.loads((R/a).read_text());z=json.loads((R/b).read_text())
    Go=matrix(QQ,o['rosati_gram']);L=matrix(QQ,z['divisor_norm_lattice_basis'])
    G=matrix(QQ,z['norm_gram']);F=matrix(QQ,z['norm_action']).transpose();n=25
    e=vector(QQ,[1]+[0]*24);theta=(e*L.inverse()).column();assert F*theta==theta
    c=Go.row(0);fc=2*c+Go.row(1)
    assert c[0]==5 and fc[0]==9
    choices=[(2,-1),(-7,4)];ells=[matrix(QQ,[(a*c+b*fc)*L.transpose()])for a,b in choices]
    ps=[theta*ell for ell in ells];Id=matrix.identity(QQ,n)
    assert all(ell*theta==matrix(QQ,[[1]])for ell in ells)
    assert all(P*P==P and all(x in ZZ for x in P.list())for P in ps)
    P,Q=ps;delta=Q-P;U=Id-delta
    assert P*Q==Q and Q*P==P and delta*delta==0
    assert U*P*(Id+delta)==Q and U.det()==1
    curves=matrix(QQ,o['curve_pairing_lattice_basis'])
    curve_coords=[curves.transpose().solve_right((a*c+b*fc))for a,b in choices]
    assert all(x in ZZ for v in curve_coords for x in v)
    rows=[]
    for coeff,ell,P in zip(choices,ells,ps):
        orbit=[F**j*P*F**(-j)for j in range(5)]
        cocycle=[orbit[j]-P for j in range(5)]
        assert all(cocycle[(j+k)%5]==F**j*cocycle[k]*F**(-j)+cocycle[j]for j in range(5)for k in range(5))
        assert cocycle[1]!=0
        # Average is theta*C/5 on the full norm-divisor lattice.
        avg=sum(orbit,matrix(QQ,n))/5
        pG=(theta.transpose()*G*theta).inverse()*theta.transpose()*G
        assert avg==theta*pG and avg.denominator()==5
        defect=P.transpose()*G-G*P
        assert defect!=0
        S=G.inverse()*ell.transpose()*(ell*G.inverse()*ell.transpose()).inverse()
        assert ell*S==1
        excess=(theta-S).transpose()*G*(theta-S)
        assert excess[0,0]>0 and theta.transpose()*G*theta-S.transpose()*G*S==excess
        rows.append(dict(curve_coefficients=list(coeff),curve_functional=enc(ell),
            projector=enc(P),galois_cocycle=[enc(x)for x in cocycle],
            invariant_average=enc(avg),average_denominator=5,
            orthogonality_defect=enc(defect),unconstrained_metric_section=enc(S),
            metric_section_denominator=int(S.denominator()),signed_section_energy=str((theta.transpose()*G*theta)[0,0]),
            minimum_section_energy=str((S.transpose()*G*S)[0,0]),signed_section_excess=str(excess[0,0])))
    assert [pin(a),pin(b)]==inputs
    result=dict(schema='Theory388ActualSignedCM11ProjectorMetric-v1',inputs=inputs,
        theta=enc(theta),positive_norm_gram=enc(G),column_action=enc(F),
        choices=rows,parallel_transport=enc(U),square_zero_difference=enc(delta),
        curve_coordinates_in_full_norm_lattice=[list(map(str,v))for v in curve_coords],
        common_image_identities='PQ=Q and QP=P; U=I+P-Q conjugates P to Q.',
        authority='Candidate exact receiver computation on actual signed cycle functionals; root review required.',
        guards=['Projectors describe the action on the actual norm-divisor lattice; this is not equality in Chow.',
            'Signed curve choices are actual over F243, not individual F3-descended correspondences.',
            'The averaged rational action and exact coefficient-complex chain section do not supply a descended integral cycle.'],
        automatic_promotions=0)
    (HERE/'signed-projector-metric-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(choice_energies=[(r['signed_section_energy'],r['minimum_section_energy'],r['signed_section_excess'])for r in rows],average_denominator=5,actual_curve_membership=True)))

if __name__=='__main__':main()
