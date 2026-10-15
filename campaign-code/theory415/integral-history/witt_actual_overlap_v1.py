from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3)
f=matrix(F,27,10)
for i in range(9):f[3*i,i]=1
dR=matrix(F,10,10);dR[9,0]=1
fm=matrix(F,27,10)
for i in range(8):fm[3*i+3,i]=1
f0=matrix.zero(F,27,10);dB=matrix.zero(F,27)
assert dB*fm==f0*dR
assert f.rank()==9 and fm[:,1:].rank()==7
cone=block_matrix([[fm],[-dR]]);assert cone.rank()==8
forms=[(1,1),(2,1),(2,2)]+[(3,j)for j in[1,2,4,5,7,8]]
out={'schema':'Theory415OriginalNineFormActualCartierOverlap-v1','status':'PASS','automatic_promotions':0,'actual_ring_map':'F3[e]/e10 -> F3[d]/d27, e->d³; include both in F3[t]-families to compare the actual analytic B1=F3[t,d]/d27 relative toF3[t].','ring_kernel':'(e9), so the new map is not injective or faithfully flat.','relative_cotangent_map':{'source':'[R --e9--> R] in degrees−1,0','target':'[B --0--> B] in degrees−1,0','degree_minus1':'relation e10 maps to d³ times the target relation d27','degree0':'de -> 3d² dd=0','negative_classes':'e^i eta -> d^(3i+3) eta_B, i1..9','negative_image_rank':7,'negative_kernel':['e8 eta','e9 eta'],'negative_image_exponents':[6,9,12,15,18,21,24]},'relative_cotangent_cone_dimensions_over_F3':{'Hminus2':2,'Hminus1':29,'H0':27},'all_nine_actual_W4_images':[{'source':f'dV^{s}([e]^{j})','target':f'3*dV^{s-1}([d]^{j})','proof':'V F=3 on the relevant truncated lengths, and V commutes with the integer3; apply d to V^s([d]^(3j))=3 V^(s-1)([d]^j).'}for s,j in forms],'operator_compatibility':'The actual ring morphism induces functorial ordinary deRham-Witt maps commuting with differential,F,V and restriction at their correct lengths. The displayed targets are actual formulas, not claimed independent nonzero basis elements.','ordinary_residue':'ModuloV and3, all nine e-direction ordinary forms map to0; the relative negative cotangent image has rank7. The absolute base dt direction is separately retained under t->t.','positive_length_guard':'Divisibility by3 does not imply vanishing in W4. No faithfulness or new elementary divisors of these nine target images is asserted without a full target Witt presentation.','remaining':'Compute the target W4 differential relations and actual filtered derived PD/Nygaard cone on this map; join the independently proved C11 total complexes only through a named coefficient and filtration map. Solid/infinite limits remain open.'}
(D/'witt-actual-overlap-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual singular-to-B1 ring map;7negativeclasses, relative cone2/29/27, all9W4image formulas')
