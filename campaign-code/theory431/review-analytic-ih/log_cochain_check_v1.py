from sage.all import *
from pathlib import Path
import json,sys
D=Path('campaign-code/theory431/review-analytic-ih');sys.path.insert(0,str(Path.cwd()/'apoly'));import theory348_integral as C
x=json.load(open('campaign-code/theory431/integral-history/log-blowup-output-v2.json'));F=QuadraticField(-3,'r');r=F.gen();fil=matrix(F,x['F2_84_basis']);co=matrix(F,x['actual_cochain_F2_basis']);H=matrix(F,x['compact_F2_columns']);assert fil.rank()==82 and co.rank()==82
# Reconstruct actual marked cycles and directly evaluate every published cochain.
b=C.top_basis(0);cycles=[]
for i in range(4):cycles.append((-1)**i*vector(QQ,324,b['torus',tuple(j for j in range(4) if j!=i)]))
for j in range(1,81):cycles.append(vector(QQ,324,b['boundary',j]))
Cyc=matrix(QQ,cycles).T;actual=co*Cyc;assert actual==fil.T
W3=block_matrix(F,[[identity_matrix(F,4)],[zero_matrix(F,80,4)]]);assert 82+4-fil.augment(W3).rank()==2
# Independently recompute exterior minors from actual one forms.
a,b=[vector(F,row) for row in x['holomorphic_oneforms']];conj=F.hom([-r]);forms=[a,b]
newH=matrix(F,4,2)
for c,col in [(vector(F,list(map(conj,a))),0),(vector(F,list(map(conj,b))),1)]:
 mat=matrix(F,[a,b,c])
 for i in range(4):newH[i,col]=(-1)**i*mat.matrix_from_columns([j for j in range(4) if i!=j]).det()
assert newH==H
res=matrix(ZZ,81,80,lambda i,j:int(i==j+1)-int(i==0));assert res.smith_form()[0].diagonal()==[1]*80
result={'schema':'Theory431IndependentLogCochainReview-v1','status':'PASS','actual_marked_cycle_evaluations':82*84,'matrix_dimensions':[82,324,84],'published_cochain_evaluations_equal_F2_coordinates':True,'exterior_minors_reconstructed':True,'F2_rank':82,'W3_rank':4,'F2_intersection_W3':2,'primitive_residue_difference_rank':80,'retained_hypothesis':'The inherited root429 rational MHS splitting supplies the interpretation; no global filtered chain map is inferred.','automatic_promotions':0};(D/'log-cochain-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS 6888 actual cochain evaluations')
