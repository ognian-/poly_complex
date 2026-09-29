"""Manual relevance adjudications; source addresses are not mathematical bindings."""
import json
from collections import Counter
from theory315_source_review import find
from theory257_adjudication import ROOT,install,json_data,file_sha

V={
't148-h-phase-K2-cap':('irrelevant','K2 cap coherence is not a supplied simplicial triple-cap homotopy.'),
't148-work-6350':('useful-partial','Conormal triple-overlap memory is an analogous higher-coherence warning; no cap primitive is supplied.'),
't149-work-6568':('useful-partial','Triple-overlap check suggests an explicit third obstruction; different native carrier.'),
'va-p1179':('irrelevant','Apartment overlap is not the terminal simplicial cap receiver.'),
'P1330':('irrelevant','This fan explicitly has no triple overlaps; it supplies no three-face filler.'),
't152-h-monoidal':('irrelevant','Sampled character associativity does not supply cap homotopy coherence.'),
'T118-WORK-3096':('useful-partial','Actual coordinate-ideal strict cube retains the triple correction; it motivates a comparison question, not a cast into cap chains.'),
'T118-WORK-3102':('useful-partial','Same three-branch theorem family as Work3096; duplicate proof address is not independent input.'),
't135-h-bridge-04':('useful-partial','Galois descent is a relevant comparison shape; supplied generators and Galois action still required.'),
't140-weyl':('irrelevant','Weyl flag descent is not elliptic-cycle root normalization.'),
't140-work-5096':('irrelevant','Same Weyl receiver; no native elliptic map or cycle is bound.'),
't135-work-4448':('useful-partial','Stable relative cycles are a useful descent criterion; actual field/action and realization remain debt.'),
'P23346':('irrelevant','Common cycle space is H1 of a210-edge graph, not a common number field.'),
'T202-ROUTE-WORK-19125':('irrelevant','Duplicate graph-cycle claim; no elliptic field descent.'),
'P23348':('irrelevant','Guard companion to the graph-cycle claim, not a common-field adapter.'),
'P23349':('irrelevant','Atlas companion to graph-cycle claim, not an additional mathematical input.'),
'P45075':('known-input','Predecessor same-object filtered path naturality; coefficient differential extension remains the new question.'),
'P14249':('useful-partial','Rational contraction constructor shape applies only with an actual differential and all SDR identities supplied.'),
'T315-ROUTE-transfer':('known-input','Existing path transfer proof, same family asP45075.'),
't315-transfer':('known-input','Existing transfer node, not a new independent discovery.'),
'T232-RESIDUAL-DB-GEOMETRIC':('missing-input','Actual geometric mixed-Hodge diagram and all-degree comparison remain missing.'),
'T231-RESIDUAL-DB-GEOMETRIC':('missing-input','Literal path-cdga map and compatible filtered retract still have to be supplied.'),
'NCD-HDELTA-1':('useful-partial','Endpoint equality can forget contraction-history differences; useful hostile shape for endpoint transfer.'),
'NCD-HDELTA-2':('useful-partial','Same homotopy-difference family, not a second independent theorem.'),
't146-result-22':('useful-partial','Positive Schur recovery supplies the continuous elimination mechanism; integer congruence remains missing.'),
't158s-work-8341':('useful-partial','Integral unimodularity is the right guard; not a supplied basis for this lattice.'),
'RTOK-0043':('useful-partial','Exact lattice-index warning survives equal rational dimension; directly relevant to the Schur residual question.'),
't146-result-13':('useful-partial','Feedback Schur elimination is an alternative route; no integer minimizer guarantee.'),
't129-h-phase-motivic-externality':('irrelevant','Organizational motivic/index grouping does not supply a metric lattice comparison.'),
't176-cell-global-lattice':('irrelevant','Descriptors and phase incidence alone do not supply a lattice isometry or Schur map.'),
'P348':('useful-partial','Guarded integral section schema requires actual dual module/law lattice; warns that unimodularity is a coinput, not a label.'),
'RCNL-0013':('useful-partial','Correct warning: linear repair is not nonlinear native realization; the current law tensor and neighborhood must be supplied.'),
'P1106':('irrelevant','Large historical synthesis signature does not instantiate the real-octonion fold.'),
'ncd-meta-multiplicative-derived-transfer':('irrelevant','Heuristic meta-operator name supplies no multiplicative map.'),
'ncd-p1098':('useful-partial','Two-contraction multiplicative comparison retains missing nonlinear data; different receiver and no automatic transfer.'),
'ncd-p1116':('useful-partial','Multiplicative proof-difference memory is relevant as a residual language, not a supplied G2 comparison.'),
'nc-comparison-h00070':('irrelevant','Trace-correspondence incidence descriptor is not a measured law operator.'),
't132-work-4140':('useful-partial','Finite spectral trace is a contrast client; cannot recover diffuse spectrum without a measure.'),
't282-coord-free-corners':('useful-partial','Addressed corner trace preserves module normalization; actual corner action must still be supplied.'),
't254-cell-spectral':('missing-input','Finite gap and trace moments do not supply a native tube or diffuse analytic operator.'),
't200-e-work-18169':('useful-partial','Bass-Serre root distribution demonstrates trace normalization depends on the actual action; distinct from octonion fibres.'),
'P22258':('useful-partial','Same trace/root-law guard family, not new fieldwise spectral data.'),
'T200-ROUTE-WORK-18170':('useful-partial','Verification companion of the trace/root-law family; no new independent discovery.'),
't200-e-work-18171':('useful-partial','Same normalization guard; phase edge is not a mathematical map.'),
't140-work-5065':('irrelevant','Flag-quotient differential/metric context is not invariant polynomial one-forms.'),
't152-work-7166':('irrelevant','q=2 residual quotient is not logarithmic residue descent on an algebraic quotient.'),
't151-work-6922':('useful-partial','Logarithmic connection remembers residues; useful boundary to polynomial primitive construction.'),
't140-work-5051':('irrelevant','Closed-base A2 flag descent is not differential closedness.'),
'P1419':('useful-partial','Finite kernel and logarithmic monodromy are different; branch-aware EML does not remove residues.'),
'T221-RESIDUAL-BENCHMARK-2':('irrelevant','Closed Hilbert-chain operator is a different meaning of closed than a polynomial one-form.'),
'P21058':('irrelevant','Reduction modulo3 with zero differential is not characteristic-zero closed-form descent.'),
't197-work-17118':('irrelevant','Same characteristic3 companion; no quotient one-form adapter.'),
'P27298':('useful-partial','Projection spectrum returns a measure only on its supplied packet; cannot infer a diffuse input or completion law.'),
't152-work-7169':('useful-partial','Finite quotient spectral-measure loss identifies exactly why atom-only observers are insufficient.'),
'coord-t202-tube-spectrum':('useful-partial','Finite D(Z2) measure is a contrast, not equal to a diffuse module spectrum.'),
't214-e-work-21665':('useful-partial','Actual infinite-circle non-atomic measure is a useful orthogonal spectral client; no same-operator comparison supplied.'),
't214-work-21665':('useful-partial','Duplicate circle spectral family; not independent evidence.'),
'P26170':('useful-partial','Circle measure verification companion, same family.'),
'P26171':('useful-partial','Circle measure guard companion, same family.')}

def build():
    deck=json.loads((ROOT/'theory316-source-probes.json').read_text());cache={};rows=[]
    for q in deck['questions']:
        for arm in ('metadata','reviewed_roles'):
            for r in q['result'][arm]['portfolio']:
                src=r['source'];path=src['path'];assert file_sha(ROOT/path)==src['sha256']
                if path not in cache:
                    raw=(ROOT/path).read_text()
                    cache[path]=[json.loads(x) for x in raw.splitlines()] if path.endswith('.jsonl') else json.loads(raw)
                matches=list(find(cache[path],r['id']));assert matches,(path,r['id'])
                verdict,reason=V[r['id']]
                rows.append({'question':q['id'],'arm':arm,'id':r['id'],'source':src,'exact_record':matches[0],
                  'verdict':verdict,'reason':reason,'authority_change':False,'native_binding_verified':False})
    assert len(rows)==62
    by_arm={a:dict(Counter(r['verdict'] for r in rows if r['arm']==a)) for a in ('metadata','reviewed_roles')}
    install('theory316-source-adjudication.json',json_data({'schema':'Theory316SourceAdjudication-v1',
      'contacts':rows,'counts':dict(Counter(r['verdict'] for r in rows)),
      'by_arm':by_arm,'review_reservations':64,'unfilled_reservations':2,
      'unique_records':len({r['id'] for r in rows}),'all_exact_source_records_checked':True,
      'new_source_supported_construction':0,'automatic_promotions':0,
      'first_origin':'pre-frozen questions; source retrieval exposes historical mechanisms and guards; manual mathematics supplies new receivers',
      'comparison_limit':'equal displayed reservations, not equal deep-proof work; small deck, no global recall estimate'}))
    print('PASS source review',by_arm)

if __name__=='__main__':build()
