"""Main-agent source-contact adjudication; exact addresses are not typed inputs."""
import json
from collections import Counter
from theory257_adjudication import ROOT, install, json_data, file_sha

# Main review of all 80 visible contacts. Classification measures relevance to
# the frozen question, not correctness or new authority of the historical claim.
USEFUL = {
 'Q1': {'P14726','P14922','T177-ROUTE-WORK-11656','T178-ROUTE-WORK-11821'},
 'Q2': set(),
 'Q3': {'T175-ROUTE-WORK-11052','t175-e-work-11053','t175-e-work-11057','t175-work-11052','P14253'},
 'Q4': {'P44851','P44866','coord-t314-boundary-energy'},
 'Q5': {'P44952','T144-WORK-5620'},
 'Q6': {'T132-WORK-4107','T244-RESIDUAL-01','P4735'},
 'Q7': {'P45103','T238-RESIDUAL-SUCCESSOR-13','T238-RESIDUAL-HODGE-GLOBALIZATION'},
 'Q8': {'P45105','P45117','T131-OPEN-06','T133-OPEN-08','t178-cell-polynomial-SDR'},
 'Q9': {'P45097','coord-t241-integral','krr-e006'},
 'Q10': {'P45111','T317-ROUTE-corner','t317-corner','NCD-R10','NCD-LEAN-02'},
}
REASONS = {
 'Q1':'Older trace/Euler addresses expose arithmetic history, not the new actual square-zero operator or a native primitive. Finite field trace is a different receiver.',
 'Q2':'All eight contacts are off-target for closed L2 range: weight-zero Hodge, pipe dreams, KMS naming and primitive labels supply no multiplication-operator domain. The threshold comes from manual operator analysis.',
 'Q3':'The differential-chart history is a useful precedent for explicit comparison maps. New nonconstant gauges and the connection Leibniz term require actual formulas, not chart or Weil labels.',
 'Q4':'Native ruler declarations and the integral correction coordinate are genuine nearby receivers; neither gives the exact repaired Gram or proves the all-point bound. Cusp chain-correction vocabulary is not metric certificate repair.',
 'Q5':'The actual306 deformation is the necessary native input. Historical third-order plane obstruction is a method-level reopening: first nonzero cokernel jet matters. Generic second-order candidate hashes are not constructions.',
 'Q6':'Period/Thom and principal-cap debt are relevant guards. Relative Tate/Fitting and pro-Cech names do not create supported caps; the190 E2-Thom spectrum is a distinct target from divisor Thom support.',
 'Q7':'The current native constructor and octic descent residuals identify the real field gap. Weyl apartment descent and Galois orbit counts do not transport the literal elliptic channels.',
 'Q8':'Current filtered comparison and explicit arbitrary-cycle gates retain the right debt. The polynomial-SDR higher cell is a grouping, not a chain homotopy; projective Cartan root energy is another receiver.',
 'Q9':'The inherited integral Schur rule is directly useful; Smith coordinates and lax quotient transfer warn against loss. Nearby lattices, Euler and finite congruence graph coordinates do not implement this integer minimizer.',
 'Q10':'The native corner and Cech-period spine are useful antecedents. Tropical balanced fans and balanced plane lattices share words but not the middle algebra or local primitive incidence.',
}

def build():
    source=json.loads((ROOT/'theory318-source-probes.json').read_text());rows=[];pins={}
    for q in source['questions']:
        for arm in ('metadata','reviewed_roles'):
            for c in q['result'][arm]['portfolio']:
                p=c['source']['path'];h=c['source']['sha256']
                if p not in pins:pins[p]=file_sha(ROOT/p)
                assert pins[p]==h,(p,h)
                rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],
                  'source':c['source'],'visible_passage':c['text'],
                  'verdict':'useful scoped antecedent/obligation' if c['id'] in USEFUL[q['id']] else 'nonresponsive or label-only contact',
                  'reason':REASONS[q['id']], 'native_record_binding':False,
                  'proof_authority_recertified':False,'automatic_promotions':0})
    assert len(rows)==80
    deep=['theory177-bridge-triangle.md','theory178-Euler-trace.md','theory175-chart-overlap.md',
      'theory144-third-order-plane-obstruction.md','theory186-chain-correction.md','theory190-thom-source-contract.md',
      'theory306-deformation.md','theory317-hodge.md','theory317-corner.md','theory317-transfer.md','theory316-metric.md']
    for p in deep:pins[p]=file_sha(ROOT/p)
    install('theory318-source-adjudication.json',json_data({'schema':'Theory318SourceAdjudication-v1',
      'contacts':rows,'source_pins':pins,'counts':dict(Counter(r['verdict'] for r in rows)),
      'per_arm':{arm:dict(Counter(r['verdict'] for r in rows if r['arm']==arm)) for arm in ('metadata','reviewed_roles')},
      'source_probe_pin':file_sha(ROOT/'theory318-source-probes.json'),
      'mathematical_first_origin':'manual and blind-subagent derivations, conditioned source method transfer; no source-retrieval first-origin theorem',
      'automatic_promotions':0}))
    print('PASS 80 capped source contacts, no record-to-port bindings')

if __name__=='__main__':build()
