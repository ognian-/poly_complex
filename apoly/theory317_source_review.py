"""Main-agent per-contact adjudication of the frozen source-only deck."""
import json
from collections import Counter
from theory315_source_review import find
from theory257_adjudication import ROOT,install,json_data,file_sha
V={
'P572':('useful-partial','Actual Hermitian complement requires a supplied kernel chart/metric; no projective overlap cocycle is supplied.'),
't148-h-search-10':('useful-partial','Metric refinement is an appropriate comparison obligation, not the P2 transition map.'),
't148-work-6487':('useful-partial','Same metric refinement family, not an independent chart constructor.'),
't150-work-6856':('useful-partial','Metric/algebraic interaction suggests preserving both types; actual overlap still required.'),
'T164-RES-RESULT-012':('useful-partial','Bounded Cech vanishing has explicit scope; cannot discharge arbitrary chart descent.'),
'T119-OPEN-BASIS-DIAGONAL-COCYCLE':('missing-input','Basis scaling/shear is exactly a warning that dimension does not give presentation descent.'),
'T209-RESIDUAL-02':('irrelevant','Integral stabilization tower cocycle is not the holomorphic projective overlap receiver.'),
'T148-OPEN-09':('missing-input','Metric-algebraic comparison is registered as missing, not an executable identification.'),
't135-h-bridge-04':('useful-partial','Relative Galois descent shape; native curve and resolution maps still need fields.'),
'P45082':('known-input','Theory316 common-field constructor is the inherited normalized-product input, not already the native quotient.'),
't132-h-bridge-31':('useful-partial','Character quotient mechanism is relevant but belongs to a different deformation receiver.'),
't132-work-4100':('useful-partial','Suspended character is a comparison template; no native elliptic-root binding.'),
'coord-t247-explicit-orbits':('useful-partial','Actual Fermat orbit bookkeeping is relevant to keeping full character orbits, not a new field theorem.'),
'T163-RES-RESULT-027':('missing-input','Resolution-fibre normalization requires a witness; title alone cannot provide it.'),
'T186-ROUTE-WORK-13939':('irrelevant','Cusp normalization is a different cycle receiver from degree16 elliptic channels.'),
't186-work-13939':('irrelevant','Duplicate cusp normalization family; no quotient/resolution field transport.'),
'P45073':('known-input','Two-face cup-one repair is inherited; third-face geometric support remains a new obligation.'),
'RagcMorseShadow':('useful-partial','Chain-homotopy shadow is weaker than an actual supported cap comparison.'),
'P45063':('known-input','Existing two-face relative receiver, not the threefactor geometric chart.'),
't144-h-search-04':('useful-partial','Relative cap construction needs its actual support and orientations supplied.'),
't221-cell-native-gap':('useful-partial','Native cap versus Gram adjoint is an orthogonal warning not to infer maps from numerical forms.'),
'T185-ROUTE-WORK-13577':('irrelevant','Search-round cap is not a geometric Thom-cap operator.'),
'T238-RESIDUAL-THREE-AXIS-CAP':('irrelevant','Three-axis search cap is a budget/relaxation constraint, not a triple chain homotopy.'),
'P4735':('useful-partial','Nontrivial divisor line bundle obstructs a principal cap; supports testing actual cohomology before transporting primitives.'),
'eag-P787':('useful-partial','Finite mixed deRham-Dolbeault model preserves signs, but is not the requested geometric filtered comparison.'),
'eag-h004':('useful-partial','Higher cell in the same finite mixed-model family, not a second geometric theorem.'),
'ctr-P728':('useful-partial','Finite relative fold needs explicit deRham receiver and contraction.'),
't148-work-6313':('useful-partial','Cech-deRham bicomplex supplies rank/sign organization; actual charts/forms still needed.'),
'REAG-003':('useful-partial','Koszul sign guard is necessary, not sufficient for geometric formality.'),
't176-work-11391':('useful-partial','Relative deRham hypercohomology addresses relevant geometry; no same-bundle filtered map bound.'),
'P319':('useful-partial','Torus geometric formality route retains four coinputs; cannot substitute projective bundle by name.'),
'P45097':('known-input','Inherited exact one-coordinate integral Schur residual; next task is coherent iteration.'),
't146-result-22':('useful-partial','Positive Schur recovery controls real elimination, not its integer congruence correction.'),
'P45087':('known-input','Existing native first-coordinate Schur constructor; not the second elimination.'),
'RTOK-0043':('useful-partial','Lattice index survives equal rational dimensions; directly relevant to retained congruence.'),
'Rnpivot':('useful-partial','Range/kernel compatibility guards general Schur folding; native positive block is a separate supplied fact.'),
't146-result-13':('useful-partial','Feedback resolvent is an alternate elimination mechanism, not an integral optimizer.'),
'ATLAS:T132:hostile:020':('irrelevant','Congruence-Lie versus real geometry is not the native positive integer form.'),
't132-work-4140':('useful-partial','Finite trace is a contrast observer; lacks variable weight spectral measure.'),
't132-work-4147':('useful-partial','Trace-determinant response motivates retaining nonzero spectrum, not a determinant-class theorem.'),
'RCNL-0013':('useful-partial','Linear repair does not ensure nonlinear realization; actual local estimate and uniformity must be supplied.'),
'coord-t293-gamma-spectrum':('useful-partial','Existing gamma-spectrum coordinate is a useful different tail client; numerical similarity cannot identify operators.'),
'T183-ROUTE-WORK-13108':('useful-partial','Marked density retains projection/marking choices; another receiver rather than native octonion weighting.'),
't183-e-work-13108':('useful-partial','Companion to the same marked-density family, not independent evidence.'),
'P16375':('useful-partial','Identity-density control is useful for checking loss under trace; distinct coefficient operator.'),
't183-e-work-13107':('useful-partial','Same identity-density guard family; does not provide analytic domain.'),
'ctr-P708':('useful-partial','Finite trace composition mechanism requires actual maps and normalization; no corner balancing supplied.'),
't147-work-6150':('useful-partial','Trace-balanced leakage asks for retained normal data; different geometric receiver.'),
'P708':('useful-partial','Same finite trace-composition declaration, not a second corner construction.'),
'ctr-h013':('useful-partial','Coherence cell in the trace-composition family, not actual bimodule input.'),
'coord-mbar08-lefschetz-shapes':('irrelevant','Chow multiplication matrix sizes are unrelated to balanced noncentral corner composition.'),
'RCTR-027':('irrelevant','Odd ramification trace grades do not supply rank-one/rank-two matrix corners.'),
'T147-WORK-6150':('useful-partial','Same trace-leakage family as metadata contact; source address not map.'),
'ATLAS:T127:adapter:004':('useful-partial','Morita trace-close explicitly requests dualizable bimodule and shadow; the corner pilot must construct those inputs, not infer them.'),
'P6229':('useful-partial','Local-data/cocycle schema requires effective gluing and distinguishes consistency from triviality.'),
't131-h-bridge-09':('useful-partial','Local-period germ relation is relevant to the logarithmic obstruction, not global exactness.'),
'P111':('useful-partial','Pair-channel Cech gluing is a reusable shape; its scalar/channel receiver differs from holomorphic forms.'),
't148-work-6350':('useful-partial','Conormal cocycle preserves overlap information; not a primitive of the current form.'),
'RS-R08':('missing-input','Local cocycle can miss a global component; directly records the needed global check.'),
'P1330':('useful-partial','C4 overlap nerve with period illustrates that no triple defect does not guarantee triviality.'),
'NCD-R10':('useful-partial','Native local primitive/period obstruction is a relevant historical mechanism.'),
'NCD-LEAN-02':('useful-partial','Finite zero-period primitive Lean lemma is an independently formalized spine; not proof of analytic logarithmic gluing.')}
def main():
    d=json.loads((ROOT/'theory317-source-probes.json').read_text());cache={};rows=[]
    for q in d['questions']:
        for arm in ('metadata','reviewed_roles'):
            for r in q['result'][arm]['portfolio']:
                src=r['source'];path=src['path'];assert file_sha(ROOT/path)==src['sha256']
                if path not in cache:
                    raw=(ROOT/path).read_text();cache[path]=[json.loads(l) for l in raw.splitlines()] if path.endswith('.jsonl') else json.loads(raw)
                matches=list(find(cache[path],r['id']));assert matches
                verdict,reason=V[r['id']]
                rows.append({'question':q['id'],'arm':arm,'id':r['id'],'source':src,'exact_record':matches[0],
                  'verdict':verdict,'reason':reason,'authority_change':False,'native_binding_verified':False})
    counts=dict(Counter(r['verdict'] for r in rows))
    out={'schema':'Theory317SourceAdjudication-v1','contacts':rows,'counts':counts,
      'by_arm':{a:dict(Counter(r['verdict'] for r in rows if r['arm']==a)) for a in ('metadata','reviewed_roles')},
      'reservations':64,'returned':len(rows),'unique_records':len({r['id'] for r in rows}),
      'all_exact_source_records_checked':True,'new_source_origin_constructions':0,
      'chronology':'frozen source run preceded new publication; manual mathematical ideas began before all result passages were reviewed',
      'comparison_scope':'source-address and relevance review, not a new proof of inherited results or independent blind discovery gain',
      'automatic_promotions':0}
    install('theory317-source-adjudication.json',json_data(out));print('PASS source review',len(rows),counts)
if __name__=='__main__':main()
