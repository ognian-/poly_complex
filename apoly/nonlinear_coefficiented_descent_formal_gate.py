#!/usr/bin/env python3
"""Work 2213: compile and pin the nonlinear coefficiented descent Lean spine."""
from __future__ import annotations
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2213-nonlinear-coefficiented-descent-formal-gate/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json"
LEAN='env-lean/EnvLean/NonlinearCoefficientedDescent.lean'
LEAN_SHA='13a103161fcaf85f62589f607e72fb16faf72e6611046163f8d49454e7bd46e1'
PINS={
 'evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json':'f4a285064266050f3addb9636ae585eff149b93e8f46412406b5db7994e19322',
 'evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json':'3a21573fab9236552ff8084f1b1c338220dbf00cc969b6e6c4530843f1565f24',
}
EXPECTED=('period_cechDelta_zero','zero_period_has_primitive','cechDelta_kernel','unit_winding_not_exact','exact_branch_example',
'discrete_stokes_triangle','orientation_reverses_period','interval_fundamental_theorem','tangent_plane_card','mc_axes_card',
'mc_origin_card','mc_x_axis_card','mc_y_axis_card','mc_axes_partition','mc_scaling_preserves_obstruction',
'work2_full_quadratic_count','work2_intersection_quadratic_count','work2_path_quadratic_count','work2_resolution_count_order',
'bgp_four_orientations','bgp_two_admissible_orientations','mixed_orientation_not_repaired_by_scalar',
'root_six_bad_in_characteristic_two','root_six_bad_in_characteristic_three','root_six_good_in_characteristic_five',
'rectangular_syzygy','maximal_minor_support_six','homotopy_difference_closed','additive_residual_annihilator',
'derived_exceptional_root_profile','product_algebra_four_idempotents','dual_numbers_two_idempotents',
'cohomology_rank_does_not_determine_product','finite_triple_fubini')
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def compile_lean():
 lr=Path('/home/ogi-agent/.local/lean-4.33.0');glibc=Path('/home/ogi-agent/.local/glibc-chroot');packages=sorted((ROOT/'env-lean/.lake/packages').glob('*/.lake/build/lib/lean'))
 env=dict(os.environ);env['LEAN_PATH']=':'.join(str(x) for x in ((ROOT/'env-lean/.lake/build/lib/lean',lr/'lib/lean')+tuple(packages)))
 prefix=(str(glibc/'lib64/ld-linux-x86-64.so.2'),'--library-path',f'{glibc}/lib64:{glibc}/usr/lib64:{lr}/lib/lean',str(lr/'bin/lean'))
 run=subprocess.run(prefix+('-DwarningAsError=true',LEAN),cwd=ROOT,env=env,text=True,capture_output=True);version=subprocess.run(prefix+('--version',),cwd=ROOT,env=env,text=True,capture_output=True)
 return {'exit_code':run.returncode,'stdout':run.stdout,'stderr':run.stderr,'version':version.stdout.strip(),'version_exit_code':version.returncode}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};source=(ROOT/LEAN).read_text();names=tuple(re.findall(r'^theorem\s+([A-Za-z0-9_]+)',source,re.MULTILINE));compiled=compile_lean()
 checks={
  'Lean_source_digest_exact':sha(LEAN)==LEAN_SHA,
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'Lean_4_33_detected':compiled['version_exit_code']==0 and 'version 4.33.0' in compiled['version'],
  'Lean_compiles_warning_free':compiled['exit_code']==0 and compiled['stdout']==compiled['stderr']=='',
  'thirty_four_theorems_exactly_named':names==EXPECTED and len(names)==34,
  'no_sorry_admit_or_axiom':not re.search(r'\b(sorry|admit)\b|^\s*axiom\b',source,re.MULTILINE),
  'branch_exact_sequence_formalized':{'period_cechDelta_zero','zero_period_has_primitive','cechDelta_kernel'}<=set(names),
  'nonlinear_axis_formalized':{'mc_axes_card','mc_axes_partition','mc_scaling_preserves_obstruction'}<=set(names),
  'proof_cocycle_and_annihilator_formalized':{'homotopy_difference_closed','additive_residual_annihilator'}<=set(names),
  'derived_and_product_controls_formalized':{'derived_exceptional_root_profile','cohomology_rank_does_not_determine_product'}<=set(names),
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'Lean_source':LEAN,'Lean_compilation':compiled,'theorem_names':names,
  'formal_scope':'finite branch cochains, MC axes, Work2 counts, BGP components, root primes, proof cocycles, derived tensor Betti, algebra control, finite Fubini',
  'excluded_scope':'analytic exponential, global stack/exit equivalence, proof-cocycle nontriviality, native nonlinear Work2, unbounded convergence',
  'authority':'warning-free Lean formalization of the stable finite nonlinear descent spine',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
