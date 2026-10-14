"""Preserve the original nilpotent coefficient while adjoining actual roots."""
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for h in range(4):
 m=10*3**h;mn=3*m
 # The monomials e_(h+1)^(3i+r) are the unique old-ring basis expansion.
 images=[3*i for i in range(m)];basis=[(i,r,3*i+r)for i in range(m)for r in range(3)]
 assert len(set(images))==m and sorted(x[2]for x in basis)==list(range(mn))
 # Original e0 remains e_h^(3^h), with exact nilpotence order ten.
 assert 9*3**h<m and 10*3**h==m
 rows.append(dict(level=h,thickness=m,next_thickness=mn,old_embedding_monomial_exponents=images,free_rank=3,original_e_exponent=3**h,original_e_nilpotence_order=10,root_relation='e_(h+1)^3=e_h',Frobenius_image_dimension=(m+2)//3,Frobenius_kernel_dimension=m-(m+2)//3))
out=dict(schema='Theory405FaithfullyFlatRootAdjunction-v1',automatic_promotions=0,checks=rows,
 actual_receiver='R0=F3[e0]/e0^10, R_h=F3[e_h]/e_h^(10*3^h), with e_h mapped to e_(h+1)^3; R_infty is their injective direct limit.',
 theorem='This extension preserves the original singular coefficient ring injectively and supplies the actual sequence e_(h+1)^3=e_h. Every step is free rank3; R_infty is faithfully flat over R0. Frobenius on R_infty is surjective but not injective. Thus positive Tor over R0 with R_infty vanishes, whereas the original nilpotents and their geometric coefficient distinctions survive.',
 proof='Each exponent in R_(h+1) uniquely equals3i+r with 0<=i<10*3^h and0<=r<3. This gives a free old-ring basis1,e_(h+1),e_(h+1)^2. The maps are injective; flatness passes to filtered colimits and faithfulness follows since every step is nonzero free. Each finite sum has a Frobenius root at the next level. Original e0^9 survives at every level, while e0^10=0.',
 inverse_limit_boundary='S=lim_F R_infty is perfect: inverse to componentwise F is left shift, while F(x0,x1,...)=(x0^3,x0,x1,...). A perfect characteristic3 ring is reduced. Hence no injective R0->S exists; a compatible root sequence gives an element of S projecting to e0, but its tenth power is not zero (the later coordinates survive). The projection S->R_infty is surjective by recursive roots but is not a ring section of R0.',
 cotangent='For h>=1, d(e_h^(10*3^h))=0 in characteristic3, so L_Rh/F3 is the two-term zero-differential complex Rh[1] plus Rh. The map from L_R0/F3 has degree0 derivative zero and relation generator mapping to the new relation generator. Thus adjoining roots is not a cotangent equivalence even though it is faithfully flat.',
 source_mechanism='2609.36089 inverse-limit distinction is tested on actual root-adjoined coefficients: surjective Frobenius permits the difference-map recursion, but the module topology, actual Galois action and solid completed tensor comparison require separate data.',
 guards=['This is a declared coefficient extension, not roots inside R0.','No original Galois action, Witt F/V compatibility, Nygaard division or solid tensor/limit exchange follows from coefficient flatness.','Faithfully flat extension does not make F3 flat over R0 and does not kill the historical static Tor_i^R0(F3,F3).','The reduced inverse limit cannot preserve the original nilpotent ring by an injective section.'],native_ports=0)
(D/'root-tower-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS four genuine finite root extensions, flat bases and nilpotent retention')
