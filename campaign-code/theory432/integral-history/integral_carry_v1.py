"""SourceF/Z integral filling with explicit coherentadditivity carries on actualsignedstrand25."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];o=json.loads(gzip.decompress((R/'campaign-code/theory429/integral-history/signed25-matrices-v1.json.gz').read_bytes()))
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']},sparse=True)
d2,d3=unpack(o['d2']),unpack(o['d3']);N=d2.nrows();roundv=lambda a:vector(ZZ,[floor(x+QQ(1)/2)for x in a]);carry=lambda a,b:roundv(a+b)-roundv(a)-roundv(b);rows=[]
for seed in[7,17,29]:
 aa=[vector(QQ,[QQ(((seed+j)*i)%19-9)/(5+2*j)if i%11==0 else 0 for i in range(N)])for j in range(3)];a,b,c=aa;cab=carry(a,b);assert max(abs(x)for x in cab)<=1
 defect=d2.T*cab;assert defect and d3.T*defect==0
 assert carry(a,b)+carry(a+b,c)==carry(b,c)+carry(a,b+c)
 lhs=d2.T*roundv(a+b);rhs=d2.T*roundv(a)+d2.T*roundv(b);assert lhs-rhs==defect
 rows.append(dict(seed=seed,carry_nonzero_coordinates=len(cab.nonzero_positions()),actual_degree2_additivity_defect_nonzeros=len(defect.nonzero_positions()),carry_infinity_norm=int(max(abs(x)for x in cab)),exact_degree1_integral_filler=[[i,int(x)]for i,x in enumerate(cab)if x],coherent_three_input_carry_identity=True,uncorrected_additivity_hostile=True))
 print('carry',seed,len(defect.nonzero_positions()),flush=True)
out=dict(schema='Theory432IntegralFillingCarryCoherence-v1',status='PASS',rows=rows,source='2610.02987 Propositionintegralcohomologicalfillings, proofmodF/Z andcenteredlift',actualreceiver='Originalsignedstrand25 markedcochains andliteral d2^t,d3^t',universalformula='R(a)=floor(a+1/2), C(a,b)=R(a+b)-R(a)-R(b) inZ. IntegralizedcochainT(f0+deltaa)=f0+deltaR(a). Itsadditivitydefect=deltaC(a,b), andC(a,b)+C(a+b,c)=C(b,c)+C(a,b+c) exactly.',boundedconclusion='The nonadditive sourceintegerization nowhasexplicitintegraladditivityhomotopies andassociativitycoherenceonitsstructuredinputfamily. Thisisnotalinearmodulemap. Noadditive mapR:Q->Z extendingidentityonZ canexist, since1=R(1)=nR(1/n) for alln.',remaining='Uniformoriginalmodulelinearresolution/diagonal andactualarithmetic4cells; arbitraryinputcohomologylifts andsource liftingvolume boundsremain.',automatic_promotions=0)
(D/'integral-carry-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
