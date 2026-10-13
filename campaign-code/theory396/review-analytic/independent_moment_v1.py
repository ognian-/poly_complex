"""Independent certificate consumption: rebuild all Jacobians and self-map inequalities.
No import of the primary lane's implementation or optimizer.
"""
from sage.all import QQ, RealIntervalField, RealBallField, matrix, vector
from pathlib import Path
import json, hashlib
OUT=Path(__file__).parent
R=RealIntervalField(220); B=RealBallField(260)
p=Path('campaign-code/theory396/analytic/four-residue-moment-output-v1.json')
data=json.loads(p.read_text()); rows=data['parameter_cells']
exp=[QQ(1),QQ(2),QQ(3),-QQ(5)/2,-QQ(3)/2]
T=R(2*(5*(B.euler_constant()+B(QQ(3)/4).log()/2)).exp()/B.pi().sqrt())
targets=[R(QQ(8)/9),R(QQ(272)/189),R(QQ(23680)/5103),T]
previous=QQ(data['parameter_p1'][0]);max_lip=QQ(0);max_inclusion=QQ(0);max_m4=QQ(0)
for k,row in enumerate(rows):
    lo,hi=map(QQ,row['p1_parameter']);assert lo==previous; previous=hi
    ctr=list(map(QQ,row['center']));rad=list(map(QQ,row['coordinate_radii']))
    box=[R(c-r,c+r) for c,r in zip(ctr,rad)]
    def moments(vals):
        z=vals[:3];w=[vals[3],vals[4],1-vals[3]-vals[4]]
        return vector(R,[sum(w[j]*z[j]**e for j in range(3)) for e in exp])
    def derivative(vals):
        z=vals[:3];w=[vals[3],vals[4],1-vals[3]-vals[4]]
        return matrix(R,[[e*w[j]*z[j]**(e-1) for j in range(3)]+[z[0]**e-z[2]**e,z[1]**e-z[2]**e] for e in exp])
    cvals=list(map(R,ctr));jc=derivative(cvals)
    # This independently chosen 220-bit rational preconditioner need not equal producer C.
    inv=matrix(QQ,5,5,[a.center().exact_rational() for a in jc.list()]).inverse().change_ring(R)
    residual=inv*(moments(cvals)-vector(R,targets+[3*T*R(lo,hi)]))
    defect=matrix.identity(R,5)-inv*derivative(box)
    weights=[box[3],box[4],1-box[3]-box[4]]
    assert all(x.lower()>0 for x in box[:3]+weights)
    for i in range(5):
        lips=sum(abs(defect[i,j]).upper()*rad[j]/rad[i] for j in range(5))
        inclusion=abs(residual[i]).upper()/rad[i]+lips
        assert lips<QQ(1)/2 and inclusion<1, (k,i,lips,inclusion)
        max_lip=max(max_lip,QQ(lips));max_inclusion=max(max_inclusion,QQ(inclusion))
    m4=sum(weights[j]*box[j]**4 for j in range(3));max_m4=max(max_m4,QQ(m4.upper()))
assert previous==QQ(data['parameter_p1'][1]); assert len(rows)==800
assert max_m4<QQ(14279168)/505197
result={'schema':'Theory396IndependentMomentReview-v1','input':{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'boxes':len(rows),'cover_exact_and_gapless':True,'independent_jacobians_and_preconditioners':True,'max_weighted_lipschitz_upper':str(max_lip),'max_self_map_ratio_upper':str(max_inclusion),'max_fourth_moment_upper':str(max_m4),'literal_fourth_moment':str(QQ(14279168)/505197),'status':'PASS','scope':'Every root in the saved boxes fails the fifth residue; no global exclusion of all three-scale mixtures.','automatic_promotions':0}
(OUT/'independent-moment-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS',len(rows),'boxes; max Lipschitz',float(max_lip),'max selfmap',float(max_inclusion),'fourth moment',float(max_m4))
