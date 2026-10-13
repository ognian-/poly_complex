"""Serialize root-chosen mathematical families, work groups and admission decisions."""
from pathlib import Path
from hashlib import sha256
import json,argparse
R=Path(__file__).resolve().parents[3];D='campaign-code/theory397/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,z):
 b=(json.dumps(z,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b,p
 else:q.write_bytes(b)
GROUPS=[
('Work2 next phase wall, actual weighted periods and central separator',[1,54,55,61]),
('Original signed power maps and integral higher relation actions',[2,3,5,16,46]),
('Arithmetic Lie cup image, connected nonabelian correspondence and valued lattices',[4,25,37,38,39,58,73]),
('Growing native selectors, faithful histories and actual itinerary bar maps',[6,40,44,53,63]),
('Marked geometric metrics,175-class retract and conditional projection obstructions',[7,36,52,56,60,72]),
('Certified Gamma mixtures, damping guards and changed observer optima',[8,13,14,30,41,49,65]),
('Infinite PF geometry, full seam domains and quantum entropy variations',[9,10,11,12,28,34,35,45,59,62]),
('Two certified AF zeta producers, log-periodic heat and faithful tail action',[64,67,70,71,74]),
('Kernel-retaining Ainf insertion and complete necessary Witt relations',[26,27,48]),
('Finite-field Chow inverse, corrected torsion detectors and marked prime changes',[15,31,42,43,47,50,51,57,66,68,69]),
('Original H1 donor obstruction and explicit geometric compiler producers',[17,18,19,29]),
('Literal K3 algebraic directions, full fixed-donor obstruction and Atiyah deformation',[23,24,32,33]),
('Local node attachments, conductor signs and Hamiltonian source guards',[20,21,22])]
# Same mathematical producer/companion rows are one family. Distinct experiments
# within a work are not merged merely because the narrative title is shared.
FAMILIES=[[1,55],[2,3,16,46],[4,73],[5],[6,8,40,65],[7,39,52],[9],[10,34,62],[11],[12,59],[13],[14,49],[15,17,43,51],[18],[19],[20],[21],[22,60],[23,29],[24,32],[25],[26],[27,48],[28,58],[30],[31],[33],[35],[36],[37,38],[41],[42],[44],[45],[47,69],[50,57,66],[53],[54],[56],[61],[63],[64,71],[67],[68],[70],[72],[74]]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');ap.add_argument('--selection',required=True);ap.add_argument('--continuity',required=True);ap.add_argument('--admission-review',required=True);a=ap.parse_args();assert a.root_adjudicated
 sel=read(a.selection);by={r['ordinal']:r for r in sel['records']};cont=read(a.continuity);assert cont['root_selected']==pin(a.selection)
 assert sorted(n for _,ns in GROUPS for n in ns)==list(range(1,75))
 assert sorted(n for ns in FAMILIES for n in ns)==list(range(1,75))
 m=read('campaign-code/theory395-398/engineering/captures-v1/theory397/capture-manifest-v1.json');capref=m['outputs'][D+'prep/predecessor-capture-v1.json']['preview'];cap=read(capref['path'])
 src=read(cont['source_followups']['path']);supp=src['additional_source_followups'];assert len(supp)==25
 reviews=[D+p for p in ['review-analytic/advisory-packet-v1.json','review-geometry/advisory-packet-v1.json','review-integral-root/advisory-packet-v1.json','review-runtime/review-v1.json']]+[a.admission_review]
 lanes=[D+p for p in ['analytic/advisory-packet-v1.json','geometry/advisory-packet-v1.json','integral-history/sealed-advisory-packet-v1.json','root/advisory-packet-v1.json']]
 services=read(D+'review-runtime/proposed-service-registry-v1.json')['services'];oldcount=cap['previous_checked_service_count'];assert oldcount==195 and len(services)==198
 eff=[]
 for label,total,protected,path,reason in [
 ('analytic',51,32,'analytic/effort-v1.json','Changed source implementations and distinct receiver proofs, with all corrected evidence; reading and co-consumption excluded.'),
 ('geometry',51,26,'geometry/effort-ledger-v1.json','Ten actual mathematical families, source hypotheses and changed computations; reviewer repairs not counted twice.'),
 ('integral-history',66,24,'integral-history/effort-accounting-v1.json','Actual original receivers, full attaching words and changed native inputs; old degree7 replay earns no new credit.'),
 ('root mathematics',72,36,'root/effort-accounting-v1.json','Nine root tests, exact source adapters and two new zeta algorithms; the finite-field review proof is not duplicate execution credit.'),
 ('analytic independent review',18,0,'review-analytic/advisory-packet-v1.json','Conservative root estimate including2400-cell independent reconstruction and interval repairs.'),
 ('geometry independent review',14,0,'review-geometry/advisory-packet-v1.json','Independent divisor, lattice, point-order and Chow receiver reconstruction.'),
 ('integral/root independent review',22,0,'review-integral-root/advisory-packet-v1.json','Root conservative review estimate covering exact arithmetic, metric, native and variance checks; no second source credit.'),
 ('runtime and trajectory',20,0,'review-runtime/review-v1.json','Current checker/control executions and actual equal-budget policy comparison; source math not counted twice.'),
 ('root mathematical integration',30,0,'root/mathematical-adjudication-v1.md','Conservative substantive review estimate, excluding serialization and administrative work.')]:
  eff.append(dict(lane=label,total=total,protected=protected,evidence=pin(D+path),estimate=reason))
 eff.append(dict(lane='independent admission review',total=12,protected=0,evidence=pin(a.admission_review),estimate='Current receiver qualifications,159 pins,370 pointers and independent marked modular reconstruction.'))
 eff.append(dict(lane='continuity and new modular quotient',total=28,protected=0,evidence=pin(a.continuity),estimate='24 continuity/current-receiver comparison units and4 new exact modular quotient units; no duplicate source credit.'))
 eff.append(dict(lane='marked modular comparison review',total=2,protected=0,evidence=pin(D+'review-integral-root/review-addendum-v2.json'),estimate='Independent exact trace-pairing and kernel Jordan comparison.'))
 halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,blind_before_literature=True,deep_attacks_triggered_by_typed_inputs=True,unaffected_clients=[],authority='Fresh blind sentinels and conditioned receiver-local reviews ran for all four standing clients; none supplies an original full hard-gate producer.',conditioned=[pin(p)for p in reviews[:3]],client_receipts={
 'classical-hodge':'Literal K3 symmetry supplies twelve rational algebraic directions, an explicit degree-two quotient and Euler period integrals; the fixed non-CM donor is excluded for every homogeneous cap-trace. Original Gaussian H1 maps vanish, while a changed J5 donor supplies only the lower5 factor. Finite-field CH0 supplies actual Chow inverses and corrected2/53torsion, without characteristic-zero CM15 or marked KS transfer.',
 'categorical-kahler':'Both local nearby-node stars now have integral attaching maps and sheet homotopy. Actual bridge plumbing retains conductor sign and Poincare terms; compact J5 translation fails Hamiltonian hypotheses. Global branch gluing, three normal lifts and original Floer/energy/category transport remain.',
 'discrete-lie':'Literal22/31 arithmetic Fox complex, mod5 Lie cup/Bockstein image and quotient equivariance are supplied, together with connected graded nonabelian correspondence, exact valued indices and full declared seam checks. Full cellular quotient action, noncyclic two-primary source, original building and physical attachment maps remain.',
 'condensed-perfectoid':'Actual common-denominator insertion retains ker delta; moving the weight retains all E. All90 necessary Witt projection pairs and zero derived e-Frobenius are checked while negative cotangent cohomology persists. Full cokernel/derived/solid and F/V/restriction initiality remain.'})
 source_context=dict(literal_source_actions=46,inherited_supplemental_prefix=23,additional_source_followups=25,new_supplemental_sources=[x['id']for x in supp[23:]],source_association_not_execution=True,source_packets=[pin(D+p)for p in ['analytic/source-action-results-v1.json','geometry/source-actions-v1.json','integral-history/literal-source-coverage-v1.json','root/source-actions-v1.json']],phase_evidence=[pin(H+'blind-adjudication-v1.json')],orthogonal_surprise='Actual literal K3 periods open a branch-sensitive Gamma/Fox-H comparison; independently, the literal arithmetic SL2(F5) adjoint quotient can now be compared with the actual prime5 regular-permutation PF action block. The K3 period question receives no current execution credit. The SL2/PF bridge now has an explicit marked quotient and nonsplitting proof, consuming actual receivers without duplicate paper credit. Completed source executions include the finite-field Chow inverse, actual adapted-noise subspace and faithful-action amenability obstruction.',protected_source_effort='118 changed paper-execution units counted once; reading, administration, old replay and independent review do not earn protected credit.')
 dec=dict(schema='Theory397PublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,predecessor_capture=capref,record_count=74,new_checked_services=3,successor_test_count=len(read(cont['successor_test_portfolio']['path'])['tests']),first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,new_exact_local_discharges=0,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),work_groups=[dict(number=cap['first_work_number']+i,title=t,record_ids=[by[n]['id']for n in ns])for i,(t,ns)in enumerate(GROUPS)],families={by[n]['id']:by[ns[0]]['id']for ns in FAMILIES for n in ns},coordinates=[['test'+str(n)+'-'+r['id'],r['id'],dict(current_scoped_statement=r['statement'],actual_receiver=r['actual_receiver'],guards=r['guards'],remaining_operand=r['remaining_operand'])]for n,r in sorted(by.items())],reviews=[pin(p)for p in reviews]+[pin(D+'review-integral-root/review-addendum-v2.json')],lane_advisories=[pin(p)for p in lanes],effort_rows=eff,source_context=source_context,halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v3.json'),checked_service_publication_metadata=dict(inherited_services=195,new_services=3,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),checked_service_authorities={r['id']:'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'for r in services[195:]},local_binding_completion_reason='Each original literal predicate is retained alongside an actual changed receiver investigation. Completed local producers shrink named residuals, but none supplies every original whole-binding clause. The13 old policy predicates receive an explicit current schema/budget mismatch probe; nearby zeta policy success does not close original M7/Work2 profiling.',source_growth_records={'kerz-saito-1304.4400v4':50,'gardella-tracial-amenability-2024':74},source_growth_reason='Actual finite-field CH0/Albanese execution supplies original torsion orders and a Chow-level inverse; the faithful state-preserving PF tail action meets the invariant-trace obstruction from the new source. Preserve all46 literal actions and the exact23 inherited supplemental prefix, with two new source-specific successor obligations.')
 freeze(H+'publication-decisions-v1.json',dec)
 print('Explicit root decisions:74records,13works,47families,3checkedservices,2newsourceobligations.')
if __name__=='__main__':main()
