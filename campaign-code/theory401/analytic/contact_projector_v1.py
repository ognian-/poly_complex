"""Explicit theta-label pullback projectors on the whole Heisenberg crossing."""
from sage.all import QQ,matrix,vector
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for d in [2,3,4,5]:
 n=d*d;v=vector(QQ,[int(j%d==0)for j in range(n)]);P=v.column()*v.row()/d;Q=matrix.identity(QQ,n)-P
 assert P*P==P and Q*Q==Q and P*Q==0 and P.rank()==1 and Q.rank()==n-1
 src=[(a,b)for a in range(-5,6)for b in range(-5,6)if a*a+b*b==17]
 target=[(a,b)for a in range(-5*d,5*d+1)for b in range(-5*d,5*d+1)if a*a+b*b==17*d*d]
 image={(d*a,d*b)for a,b in src};missing=[x for x in target if x not in image]
 rows.append({'cover_d':d,'charged_labels_each_sign':list(range(n)),'pullback_theta_support':list(range(0,n,d)),'normalized_pullback_vector':'1/sqrt('+str(d)+') on those labels, zero elsewhere','image_projector_each_sign':[[str(x)for x in row]for row in P.rows()],'complement_rank_each_sign':int(Q.rank()),'additional_toral_labels':missing,'whole_crossing_rank':len(target)+2*n,'image_rank':10,'missing_rank':len(missing)+2*(n-1),'horizontal_force_factor':d*d,'vertical_force_factor':d**4})
out={'schema':'Theory401WholeContactThetaProjector-v1','tests':[12,59,52,64],'rows':rows,'theta_proof':'In the standard fixed lattice theta convention, psi_(1,0)(d x,d y,d² z) splits its integer summation index k=d ell+a. It is the sum of targetm=d² labelsj=d a, a0..d-1, with normalization1/sqrt(d). The negative-charge sector is its complex conjugate. Therefore averaging selects the rank-one rational projector vv*/d in each charged block, and the whole target crossing uses identity_(d²).','d3_result':'The full26-dimensional crossing has the8toral labels andtwo9-dimensionalchargedblocks. The originalrank10 pullback hasrank1in eachchargedblock; an explicit16-dimensionalorthogonalchargedcomplement is now retained.','guards':'This is the standard compact Heisenberg theta normalization and specified spectral crossing. It doesnot identifythe originalH/E81stateorphysicalforcing. Thedilation cover neednot be regular; no full deck-group invariant assertion is used. Normalizedtheta coefficientsinvolve sqrt(d),while theprojector hasrational1/d entries.','original_clock':'With bothhorizontalandcentralcomponents nonzero, factorsd² andd^4 cannotbe a single unchangedclock. Fullprojector completiondoesnot remove thatforce defect.','next':'Compute marked force/state coefficients on the retained complementary theta channels and the full Riesz projector variation through the degenerate crossing.','automatic_promotions':0,'native_ports':0}
(D/'contact-projector-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['cover_d'],r['whole_crossing_rank'],r['missing_rank'])for r in rows])
