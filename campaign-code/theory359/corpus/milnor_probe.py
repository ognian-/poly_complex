from pathlib import Path
import json
ell=5;p=2
k1=p%ell;k2=p*p%ell
inv1=pow(k1,-1,ell);inv2=pow(k2,-1,ell)
correct=inv2*k2%ell;wrong=inv1*k2%ell
r={"schema":"Theory359NamedMilnorScalarProbe-v1","automatic_promotions":0,"fields":{"F":"F2(s,t)","E":"F2(s,u)"},"ell":ell,"exponent":1,"degree1_scalar":k1,"degree2_scalar":k2,"degree1_inverse":inv1,"degree2_inverse":inv2,"iterated_tame_residue_of_symbol":1,"correct_degree2_composite":correct,"wrong_degree2_composite":wrong,"iterated_residue_of_wrong_minus_identity":(wrong-1)%ell,"full_milnor_quotient_implemented":False,"foundations":"written proof uses standard tame residue and Milnor bimultiplicativity"}
assert (correct,wrong,r['iterated_residue_of_wrong_minus_identity'])==(1,2,1)
Path(__file__).with_name('milnor-probe.json').write_text(json.dumps(r,indent=2)+'\n')
print('PASS named field scalar/residue witness; not full Milnor quotient implementation')
