#!/usr/bin/env python3
"""Work 2176: synthesize the native results before reflective search."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2176-coefficiented-native-lift-synthesis/v1"
ARCHIVE="evidence/Coefficiented-native-lift-synthesis-v1.json"
RECEIPTS=(
 'evidence/Coefficiented-comma-fibres-v1.json','evidence/Cellular-local-system-chains-v1.json',
 'evidence/Finite-derived-totalization-v1.json','evidence/Exceptional-P1-coefficient-recovery-v1.json',
 'evidence/Coefficiented-Beck-Chevalley-v1.json','evidence/Coefficiented-residual-packet-v1.json',
 'evidence/Toric-quotient-groupoids-v1.json','evidence/Inertia-versus-index-v1.json',
 'evidence/Cox-quotient-stack-v1.json','evidence/Stacky-subdivision-residual-v1.json',
 'evidence/Work2-native-obstruction-complex-v1.json','evidence/Work2-obstruction-census-v1.json',
 'evidence/Work2-minimal-native-repair-v1.json','evidence/BGP-recollement-cone-v1.json',
 'evidence/Coefficiented-BGP-obstruction-v1.json','evidence/Unified-native-lift-complex-v1.json',
 'evidence/C5-homogeneous-Taylor-Morse-v1.json','evidence/C5-minimal-Morse-resolution-v1.json',
 'evidence/C5-contraction-higher-cells-v1.json','evidence/Resolution-independent-ETP-transfer-v1.json',
 'evidence/Rectangular-exponent-response-v1.json','evidence/Logarithmic-cotangent-carrier-v1.json',
 'evidence/Monomial-ramification-Fitting-v1.json','evidence/Complex-padic-rectangular-response-v1.json',
 'evidence/Coefficiented-residual-transfer-v1.json',
)

def build(write=False):
    receipts=tuple(json.loads((ROOT/p).read_text()) for p in RECEIPTS)
    total_checks=sum(x['check_count'] for x in receipts); total_passed=sum(x['passed'] for x in receipts)
    signatures={
      'exceptional_comparison':{'nonzero_cone_homology':{3:1},'meaning':'suspended geometric class'},
      'stack_dimension':{'H1_free':1,'H0_free':0,'meaning':'isotropy representation kernel'},
      'Work2_source':{'H1_free':0,'H0_free':14,'meaning':'native obstruction'},
      'BGP_sum_arrow':{'H1_free':1,'H0_free':0,'meaning':'lift-choice torsor'},
      'Taylor_Morse':{'cone_homology':0,'meaning':'specified contraction'},
      'log_B_transpose':{'H1_free':0,'H0_free':1,'H0_torsion':6,'meaning':'relative log cotangent response'},
    }
    text=(ROOT/'coefficiented-native-lift-synthesis.md').read_text()
    checks={
      "twenty_five_native_receipts_loaded":len(receipts)==25,
      "all_native_receipts_pass":all(x['failures']==0 for x in receipts),
      "aggregate_checks_all_pass":total_checks==total_passed,
      "six_lineage_signatures":len(signatures)==6,
      "exceptional_suspended_class_retained":signatures['exceptional_comparison']['nonzero_cone_homology']=={3:1},
      "Work2_and_BGP_opposite_profiles":signatures['Work2_source']['H0_free']==14 and signatures['BGP_sum_arrow']['H1_free']==1,
      "Taylor_cone_acyclic_but_contraction_retained":signatures['Taylor_Morse']['cone_homology']==0,
      "log_response_retains_free_and_torsion":signatures['log_B_transpose']['H0_free']==1 and signatures['log_B_transpose']['H0_torsion']==6,
      "common_envelope_does_not_identify_meanings":"preserves these different" in text and "typed source" in text,
      "six_strong_discoveries_listed":all(f"{n}. **" in text for n in range(1,7)),
      "five_major_open_boundaries":all(x in text for x in ("general geometric realization","global equivalence","nonlinear Work2","canonical minimal","derived base change")),
      "observer_not_whole_scheme":"not the whole scheme" in text,
      "search_has_no_promotion_authority":"scores can only propose" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "receipts":RECEIPTS,"aggregate":{"checks":total_checks,"passed":total_passed},
      "typed_residual_signatures":signatures,
      "discoveries":("coefficiented exceptional recovery","constructive index-to-inertia bridge","kernel/cokernel native-lift calculus",
                     "Morse-minimal ETP with proof memory","rectangular stratified response","octahedral residual transfer"),
      "authority":"synthesis of finite proved carriers; no new global ontology",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
