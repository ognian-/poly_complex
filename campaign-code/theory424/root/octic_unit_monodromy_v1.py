"""Exact graph pairing and character convolution for the actual octic degeneration."""
from sage.all import *
import json,pathlib,itertools,collections
D=pathlib.Path(__file__).resolve().parent
# Main vertices0,1; four tail vertices2..5. All8 nodes have thickness1.
edges=[(a,i+2)for i in range(4)for a in range(2)]
boundary=matrix(ZZ,6,8)
for j,(a,b)in enumerate(edges):boundary[a,j]=-1;boundary[b,j]=1
cycles=matrix(ZZ,3,8)
for i in range(3):cycles[i,2*i]=1;cycles[i,2*i+1]=-1;cycles[i,6]=-1;cycles[i,7]=1
assert cycles*boundary.transpose()==0 and cycles.row_module()==boundary.right_kernel()
pairing=cycles*cycles.transpose();assert pairing==2*(identity_matrix(ZZ,3)+ones_matrix(ZZ,3))
snf=pairing.smith_form(transformation=False);assert list(snf.diagonal())==[2,2,8]
sigma=matrix(ZZ,8,8)
for i in range(4):sigma[2*i,2*i+1]=sigma[2*i+1,2*i]=1
assert cycles*sigma==-cycles
# Positive plumbing weights imply fullrank. Wrong uniform thickness2 doublesSmith.
assert list((2*pairing).smith_form(transformation=False).diagonal())==[4,4,16]
# Character convention: scalar μ8 action, inversion changes no −1 character.
binary=collections.Counter(sum(a)%8 for a in itertools.product(range(1,8),repeat=2))
target=collections.Counter(sum(a)%8 for a in itertools.product(range(1,8),repeat=4))
full=collections.Counter(sum(a)%8 for a in itertools.product(range(1,8),repeat=6))
assert binary[0]==7 and all(binary[j]==6 for j in range(1,8))
assert target[0]==301 and all(target[j]==300 for j in range(1,8))
assert full[0]==14707
rank=3*target[4];assert rank==900
b4=full[0]+1;nonunit=8404;unit=b4-nonunit
out=dict(schema='Theory424OcticUnitMonodromy-v1',automatic_promotions=0,authority='Exact graph/character computation plus receiver-local comparison proof; independent review pending',receiver='Native degree8 fourfold at selected(s,t)=(2,14), normalized parameterρ^8=(s²−4)/4',coefficient_field='Q for fourfold transfer and ranks; graph pairing computed overZ',graph=dict(vertices=6,edges=edges,cycles=[list(map(int,row))for row in cycles],pairing=[list(map(int,row))for row in pairing],smith=[2,2,8],determinant=32,betti1=3,node_thicknesses=[1]*8,mu8_character_of_graph=-1),affine_binary=dict(rank_H1=49,compact_rank_H1=42,puncture_radical_rank=7,rank_N_rho=3,image_character_mod8=4,proof='PL coefficient functionals factor through compactH1 and have rank3; compact image rank3 gives equality and an equivariant image isomorphism.'),fixed_target_characters={str(j):target[j]for j in range(8)},projective_comparison='H5(M_F,Q)^μ8 ≅ H5(P5 minusX,Q) ≅ H4_prim(X,Q)(−1); natural homogeneous join identifies parameter monodromy with its binary factor',ranks=dict(smooth_b4=int(b4),primitive_b4=int(full[0]),native_nonunit=nonunit,native_generalized_unit=int(unit),T8_minus_I=rank,native_unit_size2_Jordan_blocks=rank,native_unit_size1_Jordan_blocks=int(unit-2*rank),native_unit_invariants=int(unit-rank),T8_invariants=int(b4-rank)),hostile_controls=dict(wrong_trivial_image_character_yields=3*target[0],wrong_thickness2_graph_smith=[4,4,16],local_unit_sum_is_only_bound=1200,integral_projective_transfer_denominator=8),nonclaims=['No explicit original24/Pham marking matrix or integral fourfoldN Smith form.','The graphSmith2,2,8 is not the fourfold monodromySmith.','No projector cone cancellation, Chow comparison, or generalHodge closure.','Parameter monodromy is distinct from homogeneous μ8 deck monodromy; only the latter is projected in the Gysin transfer.'])
(D/'octic-unit-monodromy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['ranks']))
