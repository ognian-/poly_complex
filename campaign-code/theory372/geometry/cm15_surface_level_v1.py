"""Concrete principal-three ball carrier and both exceptional switch line forms."""
import json,pathlib,hashlib,datetime
from sage.all import QQ,ZZ,PolynomialRing,NumberField,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
R=PolynomialRing(QQ,'T');T=R.gen();f=T**4-T**3-4*T**2+4*T+1;F=NumberField(f,'t');t=F.gen();Sigma=[1,2,4,7];inverse={u:pow(u,-1,15)for u in Sigma};
intervals=[(-2,-1),(-1,0),(1,QQ(3)/2),(QQ(3)/2,2)]
st=[f,f.derivative()]
while st[-1].degree()>0:
 st.append(-(st[-2]%st[-1]))
def variations(x):
 s=[1 if p(x)>0 else -1 for p in st if p(x)];return sum(s[i]!=s[i+1]for i in range(len(s)-1))
assert all(variations(a)-variations(b)==1 for a,b in intervals)
# Real root order corresponds to Sigma in reverse order7,4,2,1.
factors=[T+1,2*T-1,2*T-3];coefficients={}
for a in [1,2,3,4,5,6]:
 ds=[1 if (inverse[u]*a)%15<=7 else -1 for u in Sigma];sg=[-x for x in ds];ordered=list(reversed(sg));pol=-R(1)
 for i,fac in enumerate(factors):
  if ordered[i]!=ordered[i+1]:pol*=fac
 assert all((1 if pol((lo+hi)/2)>0 else -1)==s for (lo,hi),s in zip(intervals,ordered));coefficients[a]=dict(label=a,theta_inverted_signs=ds,Hermitian_line_polynomial=str(pol),coefficient_vector=[str(x)for x in pol],exact_embedding_signs=sg)
switches=[]
for support,labels in [([1,6,10,13],[1,6,5,2]),([1,6,11,12],[1,6,4,3])]:
 d=[coefficients[a]['theta_inverted_signs']for a in labels];assert all(d[0][i]+d[1][i]==d[2][i]+d[3][i]for i in range(4));b=[F(R(coefficients[a]['coefficient_vector']))for a in labels];ratio=b[0]*b[1]/(b[2]*b[3]);normroot=t+1 if len(switches)==0 else(t+1)*(2*t-1);assert ratio==normroot**2
 switches.append(dict(exceptional_eigen_support=support,normalized_holomorphic_source_labels=labels,source_theta_inversion_labels=Sigma,coefficient_line_ids=labels,determinant_ratio_norm_root=str(normroot),determinant_ratio_norm_identity='b1*b2/(b3*b4)=Norm_E/F(normroot)=normroot^2',sign_sums_match_at_all_places=True,actual_rational_Hodge_maps_supplied=False,nonzero_common_surface_period_supplied=False))
out=dict(schema='Theory372CM15PrincipalThreeSurfaceCarrierAndLineForms-v1',status='PASS-GEOMETRIC-CARRIER-AND-SOURCE-INPUTS',before_constructor=pin(P/'before-constructor-seal-v1.json'),primary_CM_proof_reads=pin(P/'literal-primary-proofs-before-constructor-v1.json'),real_field_polynomial=str(f),real_embedding_intervals=[[str(a),str(b)]for a,b in intervals],real_embedding_order=[7,4,2,1],E='Q(zeta15)',delta='zeta15-zeta15^-1, positive imaginary sign atSigma1,2,4,7',actual_V_Hermitian_form='diag(2,2,3-2t)',actual_lattice='O_E^3 as rank24 integral Z lattice',concrete_group='Gamma3=SU(diag(2,2,3-2t),O_E) intersect kernel(GL24(Z)->GL24(F3))',level=3,torsion_free_by_integral_principal3_argument=True,actual_surface='S3=Gamma3 quotient B2; smooth connected compact projective complex surface, via anisotropic arithmetic compactness and ample canonical metric/Kodaira',projectivity_import='Arithmetic lattice compactness and Kodaira embedding are theorem inputs, not exact matrix computations',selected_surface_may_require_deeper_theta_cover=True,theta_line_coefficients=[coefficients[a]for a in sorted(coefficients)],exceptional_switches=switches,rational_pair_isometry_only_classification_candidate=True,actual_pair_isometry_matrix_supplied=False,actual_finite_Schwartz_inputs_supplied=False,exceptional_cycle_supplied=False,standing_Hodge_gate_discharge=False,automatic_promotions=0)
(P/'CM15-principal3-surface-and-both-switch-inputs-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status=out['status'],principal_level=3,switch_families=2,actual_surface_q_not_computed=True,pin=pin(P/'CM15-principal3-surface-and-both-switch-inputs-v1.json'))))
