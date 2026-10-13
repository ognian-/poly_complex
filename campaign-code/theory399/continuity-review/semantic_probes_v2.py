"""Current root v3 producer comparisons; sealed preparation stays historical."""
from common_v1 import *
from semantic_probes_v1 import consumer_probe as old_consumer_probe, qualification as old_qualification

def load_semantic_profiles():
    d=read(OUT/'manual-semantic-profiles-v4.json');p=d['profiles']
    assert {d['id']for d in read('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json')['discoveries']}==set(p)
    return p

def qualification(n):
    add={
      56:'The distinct six-label partition has exact hidden Krylov ranks5,9,9 and minimal LTI memory9 with6-state Gram; two extra wrap edges remain. First-moment rank5 is not minimalmemory9, and this does not prove nonlinear/physical minimality.',
      66:'SingleJ11(F9) has5-primary rational point order5 and one rational5-torsion direction; the no3-to1 injection/equivariance result is restricted to the stated rational-point/Albanese target overF9, not all Chow groups or fields.',
      70:'The exact-P-tail variational O(e_n) norm-resolvent estimate with uniform density/kernel errors and both buffers divergent is an adopted completed input. Stronger multiplier/form-domain transport, other continuations and nondivergent-buffer defects remain separate.',
      72:'Full conditional DPP is reduced Palm plus selected deterministic sites; singleton-only selected blocks give unchanged full process, whereas a selected nonsingleton block violates the tested constant-vector condition. No general DPP impossibility follows.'}
    return add.get(n,old_qualification(n))

_root_comparisons=None
def consumer_probe(d,n,current,profiles):
    global _root_comparisons
    out=old_consumer_probe(d,n,current,profiles);out['receiver_specific_qualifications']=qualification(n)
    if _root_comparisons is None:
      p='campaign-code/theory399/root/cantor-discovery-consumer-results-v1.json'
      _root_comparisons={(r['discovery_id'],r['consumer_test_ordinal']):(i,r,p)for i,r in enumerate(read(p)['rows'])}
    key=d['id'],n
    if key in _root_comparisons:
      i,r,p=_root_comparisons[key]
      out['individual_root_receiver_comparison']=r['producer_specific_comparison']
      out['individual_root_receiver_comparison_ref']=ptr(p,'/rows/'+str(i))
    return out
