#!/usr/bin/env python3
"""Work 2208: synthesize the nonlinear coefficiented descent evidence."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2208-nonlinear-coefficiented-descent-synthesis/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-synthesis-v1.json"
PINS={
'evidence/Finite-constructible-coefficients-v1.json':'b21ae554345da10b551ab7b5da347671697daad5ff00c13b18bc6e86b9fee889',
'evidence/Finite-derived-sections-v1.json':'38fbf94a1884cb6189da36c9030eee6487e687aaacd9bf9579fe30f4557436de',
'evidence/Exceptional-constructible-realization-v1.json':'43a219b676a41f19031cc5a9980c451c51e6542d55e57be915c6f4f67a423dce',
'evidence/Exit-path-coefficient-criterion-v1.json':'7793b302aab407c5e69e11849e402b6524e56e2840c33c8b49ecc6314aff686c',
'evidence/Finite-deformation-groupoids-v1.json':'2d1ff559a74fada0a04abdfd7e507f0f4a310462e0dd40049064b80bd4428711',
'evidence/Maurer-Cartan-obstruction-tower-v1.json':'cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a',
'evidence/Work2-first-order-deformation-v1.json':'749b908b770196be158ce2f519146e365bcca5cacf87f2b17acfdd28273f45f1',
'evidence/Work2-higher-obstruction-envelope-v1.json':'652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794',
'evidence/BGP-ambient-component-obstruction-v1.json':'a6ab71e53656dbb3d2e153535f01b459d122f02bbbdc50ce46b7532746bcd6da',
'evidence/Nonlinear-native-lift-packet-v1.json':'d0226c5dc951cfd616ff8df7d3deb001c841232fcf4317a1f38809674064a91c',
'evidence/Root-stack-cotangent-inertia-v1.json':'65bae0654a1a151e80337308a5ef07018c444bc029250bb891e54cd5fa33e6d2',
'evidence/Quotient-stack-tangent-complex-v1.json':'53ef3ae6ed0a4a818eb864b66858f438a73f3b270ac1ec2b9da04df671964575',
'evidence/Stacky-logarithmic-deformation-response-v1.json':'b40ceb1da7ea6990df45e2f3974fa305a38674885b990cc86efdaac89bfcc61c',
'evidence/C5-Taylor-DGA-v1.json':'b6e38ab16c85bf845349795115255b4dbbdddc40b1badac355981cb1a0056dc2',
'evidence/C5-homotopy-multiplication-transfer-v1.json':'ee4df1e530a846fd413a3b48c2f1b5005abbbbaf684994d2f57c750ab5db42ce',
'evidence/C5-two-contraction-multiplicative-comparison-v1.json':'e870a7c6dc2f3a71ef250d22c2b63ecc3634b22d389215a516c95399085a0c8b',
'evidence/Multiplicative-ETP-transfer-theorem-v1.json':'4a7746e2d58dd505393b4b9bcf4f2ebd6889ccf8e0fe9f28931c6edf1dc719a0',
'evidence/Derived-base-change-Tor-residual-v1.json':'16f0e512870adb83b8f25dab4678b59d073818fb75d0b862e55dca9af3c6b6ee',
'evidence/Derived-Fubini-spectral-laboratory-v1.json':'f78982eca658cddde6d1e27998c1f9307f042be781762060803dbc9014b42153',
'evidence/Rectangular-prime-Tor-Fitting-strata-v1.json':'6d4d6c8de7a08a7f4c70f92cb697fb15ed6e4b31a629579f415c2f5d14c69759',
'evidence/Coefficiented-EML-branch-descent-v1.json':'a8724769e0702e2a3ecd0fa56d56fb31b8866dca191815f1db44964ce8640b28',
'evidence/EML-jet-monodromy-descent-v1.json':'a4d92bfbf7292eccb3144c9494d53945e73684990565ff862aade8c15adb7083',
'evidence/EML-discrete-differential-integral-v1.json':'fff0e9859524533e9cf8e8ded155af6f26b57bda5ea5598028bb725e590b9869',
}
DISCOVERIES=(
'derived-sections-nonconservative','exceptional-costalk-realization','oriented-exit-symmetry',
'tangent-versus-integrability','Work2-quadratic-envelope','BGP-pi0-obstruction',
'root-inertia-cotangent-separation','Taylor-DGA','multiplicative-fold-proof-memory',
'Fitting-Tor-factorization-stratum','derived-Fubini-page-separation','EML-jet-curvature-descent')
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};text=(ROOT/'nonlinear-coefficiented-descent-synthesis.md').read_text()
 # Pin cross-statements to their native receipts.
 mc=R['evidence/Maurer-Cartan-obstruction-tower-v1.json'];two=R['evidence/C5-two-contraction-multiplicative-comparison-v1.json'];rect=R['evidence/Rectangular-prime-Tor-Fitting-strata-v1.json']
 checks={
  'all_23_inputs_content_pinned':len(PINS)==23 and all(sha(p)==d for p,d in PINS.items()),
  'all_inputs_pass':all(x['failures']==0 for x in R.values()),
  'twelve_discoveries':len(DISCOVERIES)==12,
  'tangent_25_integrable_9':mc['A2']['objects']==25 and len(mc['A3']['liftable_directions'])==9,
  'two_contractions_same_m2':two['operation_comparison']['m2_differences']==0,
  'two_contractions_different_corrections':len(two['binary_corrections']['different_inputs'])==8,
  'Tor_bad_primes_two_three':all(rect['prime_fibres'][str(p)]['homology']['1']==1 for p in (2,3)),
  'EML_period_curvature_one':R['evidence/EML-discrete-differential-integral-v1.json']['cycle']['log_period_curvature']==1,
  'Work2_not_overpromoted':R['evidence/Work2-higher-obstruction-envelope-v1.json']['native_higher_generator_hits']==0,
  'ontology_not_frozen':'None is declared the unique global' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'inputs':tuple({'path':p,'sha256':d,'authority':R[p]['authority']} for p,d in PINS.items()),
  'discoveries':DISCOVERIES,
  'lineages':('poly-factorization','ETP-fold','Work2','BGP','toric-stacky','EML','object-per-dimension'),
  'residual_layers':('component','gauge','tangent','obstruction','higher-operation','comparison-cone','coefficient-Tor','branch-period'),
  'authority':'audited synthesis of 23 passing native finite receipts',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
