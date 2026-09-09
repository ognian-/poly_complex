#!/usr/bin/env python3
"""Work 2180: compile and pin the coefficiented native-lift Lean spine."""
from __future__ import annotations
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2180-coefficiented-native-lift-formal-gate/v1"
ARCHIVE="evidence/Coefficiented-native-lift-formal-gate-v1.json"
LEAN_SOURCE='env-lean/EnvLean/CoefficientedNativeLiftFrontier.lean'
LEAN_SHA='eb442111b7a988ee2e03f5dfd36e1cc2c7ee43bccec20e2db64eeab9cf46e33f'
PINS={
 'evidence/Coefficiented-native-lift-independent-reconstruction-v1.json':'9677a0e4730ff9fd548607249c231a95eb1bbdd4ef26d1d90c59fe62840c77c2',
 'evidence/Coefficiented-residual-transfer-v1.json':'a681b29d8bbe33d50ed85e731f55d74f565f8d781634d3570267cf189a616221',
}
EXPECTED=(
 'liftFibre_nonempty_iff_range','lifts_differ_by_kernel','kernel_translates_lift','identity_lift_unique',
 'bgp_sum_surjective','bgp_sum_kernel_shape','bgp_kernel_line_is_sign','double_map_one_has_no_integral_lift',
 'p1_projection_inclusion','p1_contraction_degree_zero','p1_contraction_degree_one','exceptional_comparison_is_chain_map',
 'cellular_stokes_edge','flat_triangle_curvature_zero','nonflat_triangle_curvature_one',
 'total_square_from_commutation','hostile_total_square_one','coefficient_dimension_kernel',
 'coefficient_sign_residual_nonzero','sign_action_origin_fixed','sign_action_nonzero_not_fixed',
 'trivial_action_nonzero_fixed','rectangular_A_kernel','rectangular_B_kernel','rectangular_A_direction',
 'rectangular_B_direction','A_target_two_factorizations','B_target_four_six_factorizations',
 'B_target_one_inaccessible','determinant_two_cone_index','rectangular_response_minor_six',
 'square_monomial_jacobian_formula','rectangular_minor_xy','six_vanishes_in_characteristic_two',
 'six_vanishes_in_characteristic_three','smith_prime_shadows','finite_fubini',
 'semantic_transfer_on_cycles','c5_differential_support_has_ten_automorphisms',
)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def compile_lean():
    lean_root=Path('/home/ogi-agent/.local/lean-4.33.0');glibc=Path('/home/ogi-agent/.local/glibc-chroot')
    packages=sorted((ROOT/'env-lean/.lake/packages').glob('*/.lake/build/lib/lean'))
    env=dict(os.environ);env['LEAN_PATH']=':'.join(str(x) for x in ((ROOT/'env-lean/.lake/build/lib/lean',lean_root/'lib/lean')+tuple(packages)))
    prefix=(str(glibc/'lib64/ld-linux-x86-64.so.2'),'--library-path',f'{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean',str(lean_root/'bin/lean'))
    run=subprocess.run(prefix+('-DwarningAsError=true',LEAN_SOURCE),cwd=ROOT,env=env,text=True,capture_output=True)
    version=subprocess.run(prefix+('--version',),cwd=ROOT,env=env,text=True,capture_output=True)
    return {'exit_code':run.returncode,'stdout':run.stdout,'stderr':run.stderr,
            'version':version.stdout.strip(),'version_exit_code':version.returncode}

def build(write=False):
    receipts={p:json.loads((ROOT/p).read_text()) for p in PINS}
    source=(ROOT/LEAN_SOURCE).read_text(); names=tuple(re.findall(r'^theorem\s+([A-Za-z0-9_]+)',source,re.MULTILINE)); compiled=compile_lean()
    checks={
      'Lean_source_digest_exact':sha(LEAN_SOURCE)==LEAN_SHA,
      'two_authoritative_inputs_pinned_and_passing':all(sha(p)==d and receipts[p]['failures']==0 for p,d in PINS.items()),
      'Lean_4_33_detected':compiled['version_exit_code']==0 and 'version 4.33.0' in compiled['version'],
      'Lean_compiles_with_warnings_as_errors':compiled['exit_code']==0,
      'Lean_output_empty':compiled['stdout']==compiled['stderr']=='',
      'thirty_nine_theorems_exactly_named':names==EXPECTED,
      'no_sorry_admit_or_axiom':not re.search(r'\b(sorry|admit)\b|^\s*axiom\b',source,re.MULTILINE),
      'native_lift_kernel_torsor_formalized':{'liftFibre_nonempty_iff_range','lifts_differ_by_kernel','kernel_translates_lift'}<=set(names),
      'BGP_and_integral_controls_formalized':{'bgp_sum_kernel_shape','bgp_kernel_line_is_sign','double_map_one_has_no_integral_lift'}<=set(names),
      'exceptional_contraction_and_comparison_formalized':{'p1_contraction_degree_zero','p1_contraction_degree_one','exceptional_comparison_is_chain_map'}<=set(names),
      'coefficient_transport_totalization_Stokes_formalized':{'cellular_stokes_edge','flat_triangle_curvature_zero','hostile_total_square_one'}<=set(names),
      'action_inertia_separator_formalized':{'sign_action_origin_fixed','sign_action_nonzero_not_fixed','trivial_action_nonzero_fixed'}<=set(names),
      'rectangular_kernel_and_factorization_formalized':{'rectangular_A_kernel','rectangular_B_kernel','A_target_two_factorizations','B_target_four_six_factorizations'}<=set(names),
      'Jacobian_Fitting_and_prime_shadows_formalized':{'square_monomial_jacobian_formula','rectangular_minor_xy','smith_prime_shadows'}<=set(names),
      'transfer_and_pentagon_formalized':{'finite_fubini','semantic_transfer_on_cycles','c5_differential_support_has_ten_automorphisms'}<=set(names),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      'authority':'warning-free Lean formalization of the stable finite algebraic spine',
      'Lean_source':LEAN_SOURCE,'Lean_compilation':compiled,'theorem_names':names,
      'source_pins':tuple({'path':p,'sha256':sha(p)} for p in PINS),
      'formal_scope':'finite additive lifts, coefficient contractions, transported boundaries, explicit actions, rectangular factorization/response, polynomial Jacobians, finite Fubini, homotopy transfer, C5 automorphisms',
      'excluded_scope':'general derived categories, geometric fibre equivalence, global toric stacks, nonlinear Work2 effectivity, analytic continuation, universal base-changed resolution exactness',
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

