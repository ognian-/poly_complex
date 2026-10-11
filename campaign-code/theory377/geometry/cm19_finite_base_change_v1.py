from sage.all import *
import pathlib,json
P=pathlib.Path(__file__).resolve().parent;E=CyclotomicField(19);z=E.gen();A=matrix(E,[[0,-z**31],[1,z**15+z**16]]);B=matrix(E,[[0,-z**13],[1,1+z**13]])
assert A**19==1 and B**19==1
assert all(not (A**n).is_scalar() and not (B**n).is_scalar()for n in range(1,19))
out=dict(schema='Theory377CM19FiniteBaseChangeMonodromy-v1',A_projective_order=19,B_projective_order=19,actual_irreducibility_input='CM19-actual-period-monodromy-v1.json',primary_classification='Y.Hu 2024 Jordan constant of PGL3(K), Theorem3.1 DOI10.1007/s40879-024-00792-8',finite_projective_orbit_cases=['1:common invariant line contradicts exact irreducibility','2:odd-order19 generators cannot swap two points, so both lines invariant','>=3:faithful finite permutation action makes projectivegroup finite; cyclic/dihedral/A4/S4/A5 classification rejects irreducible order19 generators'],finite_base_change_rank_one_subsystem=False,individual_special_fibre_exclusion=False,automatic_promotions=0)
(P/'CM19-finite-base-change-monodromy-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
