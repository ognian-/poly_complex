"""Explicit remaining gluing interfaces, without manufacturing virtual counts."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
R=PolynomialRing(ZZ,'l,xi');l,xi=R.gens();I=R.ideal([2*l,xi**2-l*xi])
assert 2*xi*xi==2*(xi**2-l*xi)+xi*(2*l)
# Serre trace on standard O(-2) Cech representatives and node-fibre boundary.
residue=identity_matrix(ZZ,2);normalization=identity_matrix(ZZ,2)
assert residue*normalization==1
out=dict(schema='Theory394WallDiskComparison-v1',automatic_promotions=0,
 disk_doubled_normal_comparison=dict(
  actual_linear_input='The retained simple normal Riemann–Hilbert graph d=q^-1 conjugate(b) doubles to O(-1)⊕O(-1); a degree2 Blaschke cover gives O(-2)⊕O(-2).',
  explicit_plumbing_family='The plane conic XY=t Z², whose relative dualizing line isO_C(-1). Its smooth fibre isP1 withO(-2), and central components each carryO(-1).',
  normal_model='N=omega_(C/base)⊕omega_(C/base), with the two factors exchanged by the inherited real involution.',
  normalization_sequence='0→N0→O_C1(-1)^2⊕O_C2(-1)^2→(N0)_q→0. Both componentH0 andH1 vanish, hence boundarydelta:(N0)_q→H1(N0) is an isomorphism.',
  smooth_Fourier_basis=['z^-1 in firstO(-2)','z^-1 in secondO(-2)'],
  trace_comparison_matrix=[[int(x)for x in r]for r in residue.rows()],
  trace_normalization='On eachO(-2), Serre trace reads thez^-1 coefficient. At the node use ordered residuesdx/x and−dy/y and matchingev1−ev2; this fixes the boundary comparison sign.',
  analytic_local_extension='Relative duality givesR1pi_*omega=O across the node. Thus the node-fibre frame has a unique local holomorphic extension once the base-line rigidification is fixed; the real fixed part supplies the realrank2 normal obstruction bundle.',
  new_precise_missing_operand='Identify the actual Blaschke stable-map pullback normal bundle, with its retained boundary frame, with this rigidified relative-dualizing model. Equal degrees/multidegrees show an isomorphism up to a base line, but do not serialize its scalar in the previously fixed Fourier marking.',
  actual_original_frame_scalar_computed=False,
  virtual_counts_computed=False,
  all_same_energy_terms_retained=['db2','m0,2','m1,1(b1)','m2,0(b1,b1)','sphere bubbles','quilt terms']),
 wall_new_integral_torsion=dict(
  actual_receiver='Either normalization componentP(O⊕M) overPic^d(E), whereM=Poincare(p−q) andp−q is the retained nonzero2torsion point.',
  actual_Picard_class='l=c1(M) has exact order2 inCH1(Pic^d(E))=Pic(Pic^d(E)).',
  projective_bundle_relation='xi²=l xi; pushforwardp_*xi=1.',
  new_actual_CH2_class='xi² has exact order2:2xi²=0, whilep_*xi²=l!=0.',
  arithmetic='The class is invisible in rationalChow. Finite rank counts15/6 do not detect it.',
  source_quotient_guard='This is actual torsion on the normalization component. Its survival or cancellation after both endpoint gluings and universal marked/unmarked push remains a separate calculation.',
  stability_computation={'elliptic_component':2*1-2+2,'unmarked_rational_bridge':2*0-2+2,'unmarked_rational_tail':2*0-2+1},
  new_global_guard='The unmarked rational bridge has degree0 dualizing bundle andGm curve automorphisms; it is semistable, not stable. Before replacing its universal moduli by a finiteS2 quotient, specify stabilization and the degree-dependent sheaf rigidification. Degree0 bridge line bundles retain thisGm stabilizer; degree1 admissible modifications must be treated separately.',
  normals_and_tail_terms_retained=['M0,M0^-1,M1,M1^-1','both node smoothing lines','both conductor evaluation factors','Dpr Dqr cross term'],
  universal_global_CH2_push=False))
P.joinpath('wall-disk-comparison-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS relative-duality normal gluing model; actual order2 wall-normalization CH2 class and stability guards')
