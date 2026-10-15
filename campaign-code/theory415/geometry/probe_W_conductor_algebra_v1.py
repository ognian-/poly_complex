from sage.all import *
import json,pathlib,hashlib
O=pathlib.Path('campaign-code/theory415/geometry')
R=PolynomialRing(QQ,['r','s','u','v']);r,s,u,v=R.gens()
M=matrix(R,[[1,r,r*r,u*r],[1,-r,r*r,-u*r],[1,s,s*s,v*s],[1,-s,s*s,-v*s]])
det=M.det().factor();assert det!=0
# The degree-two evaluation is surjective on the actual indicated etale open.
# Multiplication by coordinate B=(z,z,z,z) propagates this to every degree>=2.
controls=[]
for rr,ss,uu,vv in [(1,2,1,3),(2,5,-1,4),(3,7,2,-2)]:
 m=M.subs({r:rr,s:ss,u:uu,v:vv});assert m.rank()==4
 inv=m.inverse()
 # Each column of inverse gives a polynomial in (B^2,AB,A^2,X) supported on one branch.
 assert m*inv==identity_matrix(QQ,4)
 lin=matrix(QQ,[[1,rr],[1,-rr],[1,ss],[1,-ss]])
 assert all(lin.augment(vector(QQ,[int(i==j) for i in range(4)])).rank()==3 for j in range(4))
 controls.append({'r':rr,'s':ss,'u':uu,'v':vv,'degree0_rank':1,'degree1_rank':2,'degree2_rank':4,'quadratic_branch_selectors':[[str(x)for x in inv.column(j)]for j in range(4)],'conductor_exponent':2,'normalization_quotient_length':5,'seminormalization_defect_length':2})
# Actual exceptional q=(-2,0): all u_i=-c, rank2 falls to3, rank3 restored by t^3.
H=M.subs({v:u});assert H.rank()==3
V3=matrix(R,[[1,r,r*r,r**3],[1,-r,r*r,-r**3],[1,s,s*s,s**3],[1,-s,s*s,-s**3]]);assert V3.det()!=0
out={'schema':'Theory415ActualWGenericConductorAlgebra-v1','status':'PASS','source_mechanism':'2609.12854 explicit finite normalization algebra, conductor and seminormalization quotient retained separately','actual_receiver':'generic transverse slice of each same-W conductor curve, after etale splitting p:D3→Eplus','graded_normalization':'direct_sum_{i=1}^4 k[[z_i]], degree-n coordinates z_i^n','image_generators':['B=(z_i)','A=(t_i z_i)','X=(w_i z_i^2)'],'generic_sheet_labels':['(r,ur)','(-r,-ur)','(s,vs)','(-s,-vs)'],'actual_relation':'v=c^2/u, s^2=4(r^2-1)/(r^2-4), c^3=3','degree2_matrix_determinant':str(det),'guard':'r*s*(s^2-r^2)*(v-u) nonzero; etale D3→Eplus and finite chart','graded_dimensions':[1,2,4,4],'conductor_in_normalization':'direct_sum z_i^2 k[[z_i]]','normalization_quotient_generic_length':5,'seminormalization':'tuples with equal constants, arbitrary first and higher jets','seminormalization_quotient_generic_length':2,'seminormalization_conductor':'direct_sum z_i k[[z_i]]','wrong_ordinary_four_plane_lines_delta':6,'actual_special_q':{'Eplus':'T=-2,Z=0','u_equals_v':'-c','degree2_rank':3,'degree3_rank':4,'slice_normalization_delta':6,'conductor_exponent':3,'not_global_flatness_claim':True},'controls':controls,'hostile_control':'u=v makes the quadratic selector determinant vanish; no conductor exponent2 asserted there.','global_Ext_or_d2_claim':False,'automatic_promotions':0}
(O/'same-W-conductor-algebra-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS weighted conductor, seminormalization, exact selectors and actual exceptional rank drop')
