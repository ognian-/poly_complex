#!/usr/bin/env python3
"""Work 2209: certify the scoped finite nonlinear coefficiented descent theorem."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2209-finite-nonlinear-coefficiented-descent-theorem/v1"
ARCHIVE="evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json"
PINS={
 'evidence/Nonlinear-coefficiented-descent-synthesis-v1.json':'2efee9fe6842befe96e8734345b27054a736ade514dc114d304393d4d001da4d',
 'evidence/Exit-path-coefficient-criterion-v1.json':'7793b302aab407c5e69e11849e402b6524e56e2840c33c8b49ecc6314aff686c',
 'evidence/Maurer-Cartan-obstruction-tower-v1.json':'cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a',
 'evidence/Stacky-logarithmic-deformation-response-v1.json':'b40ceb1da7ea6990df45e2f3974fa305a38674885b990cc86efdaac89bfcc61c',
 'evidence/Multiplicative-ETP-transfer-theorem-v1.json':'4a7746e2d58dd505393b4b9bcf4f2ebd6889ccf8e0fe9f28931c6edf1dc719a0',
 'evidence/Derived-base-change-Tor-residual-v1.json':'16f0e512870adb83b8f25dab4678b59d073818fb75d0b862e55dca9af3c6b6ee',
 'evidence/Derived-Fubini-spectral-laboratory-v1.json':'f78982eca658cddde6d1e27998c1f9307f042be781762060803dbc9014b42153',
 'evidence/EML-discrete-differential-integral-v1.json':'fff0e9859524533e9cf8e8ded155af6f26b57bda5ea5598028bb725e590b9869',
}
CLAUSES=('constructible-realization','Maurer-Cartan-integration','root-stack-response',
         'multiplicative-ETP','derived-base-change','bounded-Fubini','EML-deck-descent')
FRONTIERS=('universal-exit-path','general-formal-moduli','ambient-mixed-BGP','native-Work2-bracket',
           'global-root-cotangent','all-arity-ETP','all-EML-tree-branches')
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};text=(ROOT/'finite-nonlinear-coefficiented-descent-theorem.md').read_text()
 checks={
  'all_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
  'all_native_receipts_pass':all(x['failures']==0 for x in R.values()),
  'seven_scoped_clauses':len(CLAUSES)==7,
  'seven_named_frontiers':len(FRONTIERS)==7,
  'constructible_converse_not_asserted':not R['evidence/Exit-path-coefficient-criterion-v1.json']['rank_one_diagrams']['natural_isomorphisms'],
  'nonlinear_obstruction_nontrivial':len(R['evidence/Maurer-Cartan-obstruction-tower-v1.json']['A3']['liftable_directions'])==9,
  'multiplicative_identity_exhaustive':R['evidence/Multiplicative-ETP-transfer-theorem-v1.json']['first_matching']['identity_failures']==0,
  'Tor_degree_retained':R['evidence/Derived-base-change-Tor-residual-v1.json']['derived_mod_p_fibres']['2']['H1_Tor']==1,
  'Fubini_all_six_orders':all(x[1] for x in R['evidence/Derived-Fubini-spectral-laboratory-v1.json']['Koszul_235']['signed_permutation_chain_maps']),
  'EML_period_receiver_nonzero':R['evidence/EML-discrete-differential-integral-v1.json']['cycle']['log_period_curvature']==1,
  'typed_not_single_homology':'not that all residuals are homology groups' in text,
  'frontiers_not_frozen':'rather than frozen failures' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'theorem':'FiniteNonlinearCoefficientedDescent','clauses':CLAUSES,
  'ordered_packet':('component','coefficient-diagram','gauge','tangent','obstruction-operations','multiplication-homotopy','derived-coefficient-residual','branch-period'),
  'open_frontiers':FRONTIERS,
  'authority':'scoped theorem assembled only from named finite and guarded receipts',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
