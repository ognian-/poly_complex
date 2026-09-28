"""Main-authored receiver-local disposition of every frozen source contact."""
from theory305_contact_review import resolve
from theory257_adjudication import ROOT,install,json_data,file_sha
import json

J={}
def mark(ids,status,reason):
    for i in ids.split():J[i]=(status,reason)
mark('t142-h-rel-14 t142-all_norm_minimizer','changed receiver','Valued all-norm minimum metadata does not supply the rank175 integral coset problem or a minimizer.')
mark('t130-h-bridge-09 ATLAS:T130:native-adjudication:0012','changed receiver','Earlier radical24 is not the current111-dimensional polar radical; counts cannot be cast.')
mark('coord-t241-integral','changed receiver','Rank49 older displayed lattice is not the rank175 primitive surface lattice.')
mark('coord-t197-elliptic-euler','nonresponsive','Elliptic Euler characteristic does not compute integral coset norms.')
mark('P44674','useful inherited schema','Actual regular sequence and polynomial ideal are needed; the current intersection calculation still requires its own excess bundle.')
mark('P9203','open general obligation','No-filler for arbitrary Hodge classes is not a cycle-producing construction.')
mark('P5656','method contact','Excess self-intersection is relevant, but historical executable flag is not a current receiver binding. Actual embedding and excess bundle were proved separately.')
mark('P19857 T193-ROUTE-WORK-16095 t193-e-work-16095','receipt family only','Three addresses of one earlier pairing receipt; no actual current sixfold intersection matrix follows from this contact.')
mark('t149-work-6654','changed receiver','Moving-support metadata gives no Prym compactified norm-kernel local smoothness proof.')
mark('T305-ROUTE-Prym t305-Prym','direct inherited input','Actual smooth family and precise five-boundary debts are inherited; new normalization and character arguments are manual/source work.')
mark('T114-OPEN-FULL-AG-SINGULAR-SUPPORT','useful separator','Jacobian rank alone does not give scheme-theoretic singular support or moduli smoothness.')
mark('T177-RESIDUAL-4 P14625','different total-space receiver','Earlier smooth-total-space residual/receipt is not this Prym deformation chart; no cross-carrier substitution.')
mark('t128-work-3792 t129-work-3868','different response receiver','Cyclotomic response model is not the current noisy triangle response geometry.')
mark('t148-work-6472','method metadata only','Exact interval kernel is adjacent; its short source record supplies no correlated native witness.')
mark('dcc-Hall','different feasibility theory','Linear cone/Hall-Farkas feasibility does not decide this nonlinear rational measurement problem.')
mark('RCNL-0034 RCNL-0021','useful feasibility separator','A lattice fibre or separate invariants do not pay nonnegative/native feasibility; a single shared geometry is required here.')
mark('T305-ROUTE-refinement t305-refinement','direct inherited input','Actual K7 metric refinement and eliminated pencil are necessary inputs; minimality and composed memory are new manual proofs.')
mark('t148-h-search-10','heuristic record only','RationalMetricRefinement is explicitly heuristic, not a ready native operation.')
mark('RgpiHistoryRefinement','useful coherence warning','Direct versus staged elimination needs explicit substitution coherence; current proof supplies a separate Schur argument.')
mark('Rrjpdet RsorMetric','related residual principle','Boundary/tropical observer loses information; these historical receiver records do not instantiate the current K7 pencil.')
mark('T305-ROUTE-native t305-native','direct inherited input','The actual separate-univariate localization theorem is the parser contract; mixed inverses remain excluded.')
mark('kcn-Jordan-curvature coord-t197-rdic-b2-lazy-ollivier coord-heawood-curvature','wrong curvature meaning','Jordan or graph Ricci curvature is not the noncommutative coefficient commutator used here.')
mark('RS-R06','generic residual only','Orbit-set forgetting automorphisms does not supply the corrected Heisenberg swap.')
mark('P44948 t192-Heisenberg-U3','direct group/schema contact','Existing ordered primitive and integral group law require an actual corrected automorphism; not a generic cochain comparison.')
mark('P14916 T178-ROUTE-WORK-11815','different cochain receipt','Cochain-square-zero receipt is not the requested integral group cocycle and full ambiguity.')
mark('t146-work-6026 t150-work-6732','changed variation receiver','Flow tangent or pure-u second variation is not the marked-ruler relation complex; no native map shown.')
mark('t162-candidate-11 T162-CANDIDATE-011 t158-candidate-2b5356367e2935c4','candidate remains candidate','Historical second-order/resolution question supplies no polynomial syzygy or second-order filler.')
mark('dA23','nonresponsive','Root braid residual is not a marked-ruler relation or tangent correction.')
mark('t143-work-5557 t143-object-EML-Jacobian T157-INTERACTION-07','useful EML mechanism contact','Constraint/Jacobian mechanism is adjacent; actual metric polynomial compilation and gate domains were supplied here manually.')
mark('P8527 t158-h-Schur-factor t158-emlhessian','useful higher-jet bridge','Existing curved EML/Schur interaction points at retained second response. It does not supply the current938-gate DAG or branch proof.')
mark('t192-cell-13','wrong von Neumann meaning','Stone-von-Neumann representation uniqueness is not Murray-von-Neumann module dimension.')
mark('t199-group-von-neumann-rank coord-t199-psl2-chain-dim coord-t201-bass-kernel coord-t199-psl2-betti','useful trace-rank precedent','Actual group module dimensions separate rank from degree; they are not this finite M_n coefficient extension.')
mark('T223-RESIDUAL-BENCHMARK-3','unpaid analytic boundary','Closed Laplacian, determinant class and infinite limit remain absent; finite module checks do not discharge them.')

def build():
    raw=json.loads((ROOT/'theory306-source-probes.json').read_text());rows=[]
    for query in raw['queries']:
        for arm in ('metadata','reviewed_roles'):
            for p in query['result'][arm]['portfolio']:
                record=resolve(p);status,reason=J[p['id']]
                rows.append({'question':query['question']['id'],'arm':arm,'record_id':p['id'],
                  'source':p['source'],'literal_source_record':record,'disposition':status,
                  'main_reason':reason,'record_to_port_binding':False,'automatic_promotions':0})
    assert len(rows)==60 and {r['record_id'] for r in rows}==set(J)
    install('theory306-search-reviewed.json',json_data({'schema':'Theory306ContactReview-v1',
      'probe':{'path':'theory306-source-probes.json','sha256':file_sha(ROOT/'theory306-source-probes.json')},
      'source_occurrences':rows,'unique_records':len(J),'autonomous_new_constructions':0,
      'source_record_bindings':0,'automatic_promotions':0,
      'interpretation':'Main source-record triage; sparse metadata stays sparse. No historical deep proof is inferred from a status label.'}))
if __name__=='__main__':build()
