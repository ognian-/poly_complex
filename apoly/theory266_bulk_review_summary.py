"""Freeze calibration identity/scope cards and advisory source-review synthesis."""
import argparse
from collections import Counter
import gzip
import json
import re
import theory266_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST, RECORDS, CHECKS, PROBE
from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require

def read(path):
    return json.loads((ROOT/path).read_text())

def lines(path):
    return [json.loads(x) for x in gzip.decompress((ROOT/path).read_bytes()).decode().splitlines()]

SPECIAL = {
 'P2378':'Historical RequestHigherNormalFunction has a CompactGlobalHigherChowClass input hole, indecomposable output request and no filler; its historical decomposable/nontriviality residual is not revised by a later campaign.',
 'P44179':'DemandCleanLimit requires both the singular rank49 normal function and actual CleanLimitCondition. The declared executor/search signature cannot make its nonzero boundary vanish.',
 'T235-HALO-12':'Historical universal-Kpi port explicitly has hard_discharge=false: instantiate its finite-free comparison in the selected condensed analytic-ring receiver.',
 't159-h-work2':'The incidence groups a noncanonical chain map, degree5 vanishing obstruction, integral Z/5 residual and sharp-open fifth-jet threshold; a finite-exact cell label does not erase those distinctions.',
 't246-theory':'Mixed scoped-proof/conditional campaign carrier; fixed-Fermat dual-join closure does not imply arbitrary-octic cycle realization.',
 't124-h-bridge-factorization-marked-microlocal':'Historical factorization/marked-microlocal grouping keeps a monodromy-commuting idempotent hypothesis; not an unconditional splitting on a new receiver.',
 'T217-SEARCH-03':'Open request to extend the frozen TL7 4-cycle/three-cube theorem; the historical route supplies no out-of-frame producer.',
 'T223-SUCCESSOR-03':'Open request for multiplicity outside type A and positivity/Coxeter comparison; the source scope cannot be broadened from names.',
 'T227-SCHEMA-GUARDSYMMETRYBYCOMMONKERNEL':'Bounded meta construction schema, with manual theorem promotion required and actual common-kernel inputs still due.',
}

def run(write=False):
    m,p=read(MANIFEST),read(PROBE);ids=m['calibration_ids'];require(len(ids)==len(set(ids))==208,'calibration allocation differs')
    rows={r['record_id']:r for r in selected()};checks={r['record_id']:r for r in lines(CHECKS)}
    ex=read('theory266-bulk-exception-review.json');co=read('theory266-bulk-coordinate-review.json');residual=read('theory266-bulk-residual-review.json');tail=read('adjudication/theory266/residual-tail-v1.json')
    advisories={r['record_id']:r for r in ex['records']+co['records']+lines('adjudication/theory266/residual-rule-checks-v1.jsonl.gz')+tail['records']}
    s=SnapshotSources();out=[]
    for rid in ids:
        row=rows[rid];payload,occ=s.selected_occurrence(row);role=advisories.get(rid,checks.get(rid));require(role is not None,'calibration row not interpreted')
        require(role['payload_sha256']==row['payload_sha256'] and role.get('selected_payload',payload)==payload,'calibration payload differs')
        label=payload.get('name',payload.get('title',payload.get('role',payload.get('carrier',rid))))
        if rid in advisories:
            claim=role.get('operative_claim',role.get('retained_claim'));kind='explicit-advisory' if rid in {x['record_id'] for x in ex['records']+co['records']+tail['records']} else 'inherited-residual-predicate'
        else:
            claim=role.get('retained_claim',{});kind='inherited-source-family-predicate'
        scope=SPECIAL.get(rid,role.get('operative_claim'))
        if scope is None:
            if row['collection']=='residual_signatures':scope='Exact residual declaration and historical polarity: kernel need not be linear; zero_means is not a proved iff, and no missing receiver or producer is supplied.'
            elif row['collection']=='grammar':scope='Exact named signature or receipt declaration; all coinputs remain uninstantiated and no executor is authorized by this reading.'
            elif row['collection']=='higher_cells':scope='Exact boundary/incidence or native indexed witness declaration; grouping/rank does not provide a differential, map, commutation or filler.'
            elif row['collection']=='nodes':scope='Exact carrier or receipt address; registered object name and rank are not an inhabited native datum or geometric dimension.'
            elif row['collection']=='edges':scope='Exact addressed relation/dependency/registration; endpoints and reflects flags do not supply maps, inverse identities or omitted coinputs.'
            else:scope='Exact historical route/query/receipt/native-operand role; sequence, classifier outcome and source status supply no new mathematical entailment.'
        out.append({'record_id':rid,'selected_record':row,'source_ref':occ,'strict_source_predicate':checks.get(rid),'advisory_role':role if rid in advisories else None,'identity':{'label':label,'collection':row['collection'],'status_declared':payload.get('status',payload.get('strength')),'payload_sha256':row['payload_sha256']},'scope_interpretation':scope,'exact_inherited_claim':claim,'retained_debt':role.get('retained_debt',[]),'interpretation_kind':kind,'identity_scope_read':True,'individual_mathematical_review':False,'main_review_status':'pending main independent read/adjudication','automatic_promotions':0})
    require(all(s.verify_unchanged().values()),'calibration source changed')
    input_paths=[MANIFEST,RECORDS,CHECKS,PROBE,'theory266-bulk-exception-review.json','theory266-bulk-coordinate-review.json','theory266-bulk-residual-review.json','adjudication/theory266/residual-rule-checks-v1.jsonl.gz','adjudication/theory266/residual-tail-v1.json']
    calibration={'schema':'Theory266CalibrationIdentityScopeAdvisory-v1','baseline_commit':BASELINE,'allocated':208,'calibration_ids':ids,'records':out,'scope':'Independent read of frozen identity and bounded role, not independent proof checking or main admission. Exact inherited arguments remain visible.','by_interpretation_kind':dict(Counter(r['interpretation_kind'] for r in out)),'source_pins':s.pins,'input_pins':{x:file_sha(ROOT/x) for x in input_paths},'code_sha256':file_sha(ROOT/'apoly/theory266_bulk_review_summary.py'),'main_adjudication_status':'pending','automatic_promotions':0,'mathematical_claims_verified':0}
    rejected=[]
    for r in checks.values():
        if r['disposition']!='reviewed-role-rejection':continue
        rid=r['record_id'];work=int(re.search(r'(?:WORK-|work-)(\d+)',rid)[1]);wp=f'work-{work}.md';text=s.text(wp);receipt=s.data(r['selected_payload'].get('evidence',r['selected_payload'].get('carrier')));require(receipt['work']!=work,'rejection no longer holds')
        claim=re.search(r'Claim\s+([\d.]+)',text)[1].rstrip('.');support=[s.ref(wp),s.ref(r['selected_payload'].get('evidence',r['selected_payload'].get('carrier')))]
        rejected.append({'record_id':rid,'advisory_decision':'withheld-source-binding','argument':f'Addressed Work{work}/Claim{claim} differs from referenced Work{receipt["work"]}/Claim{receipt["claim"]}. Reject this address interpretation only; neither theorem is disproved.','source_refs':support,'inherited_check':r,'reopening':'Append a corrected exact Work/evidence/document binding; do not rewrite the selected payload.','mathematical_claim_verified':False,'automatic_promotions':0})
    require(len(rejected)==5,'rejection allocation differs');require(all(s.verify_unchanged().values()),'source changed')
    contracts={**p['argument_pins'],**residual['source_contract_pins']}
    for path,sha in contracts.items():require(file_sha(ROOT/path)==sha,'contract pin changed '+path)
    audit_sources={}
    for packet in [ex,co,residual,tail,calibration]:
        for path,sha in packet.get('source_pins',{}).items():
            require(path not in audit_sources or audit_sources[path]==sha,'source packet disagreement');audit_sources[path]=sha
    audit_sources.update(s.pins)
    # Read-only byte audit of current paths and exact Git-qualified historical blobs.
    verifier=SnapshotSources()
    for path,sha in audit_sources.items():verifier.raw(path);require(verifier.pins[path]==sha,'source pin drift '+path)
    require(all(verifier.verify_unchanged().values()),'source changed during final audit')
    table=lambda pairs:'\n'.join('| `'+rid+'` | '+claim.replace('|','\\|')+' |' for rid,claim in pairs)
    ex_table=table((r['record_id'],r.get('argument',r.get('reason',''))) for r in ex['records'])
    co_table=table((r['record_id'],r['operative_claim']+' '+ ' '.join(r['retained_debt'])) for r in co['records'])
    exception_md='# Theory266 ninth-frame exception source review\n\nAdvisory only: all51 exact source roles are interpreted; zero fresh mathematical proofs, executors, or automatic promotions. Full native operands, ordered boundaries, selected payloads and source pins are in `theory266-bulk-exception-review.json`. Main adjudication remains pending.\n\n| Exact ID | Operative argument and debt |\n|---|---|\n'+ex_table+'\n'
    source_md='''# Theory266 ninth disjoint source-role review

Advisory only. Baseline `7f8af1f48d5d5d54c1e6497b3935e9834229eb29`;
selection `adjudication/theory266/selection-frame-v1.json`, SHA256
`bd75d05ffb4705e376953a6cf0e3083c415492eb98ae76a40da3c777c0379f41`.
All selected payloads remain unchanged. No historical mathematical proof,
Lean build or native experiment was replayed. No sibling source was written.
`automatic_promotions=0`; main integration alone determines admission.

## Coverage and authority

The27987 new records exclude223920 previously reviewed historical occurrences.
The root-owned probe checked27389 nonobserver source-role predicates, including
five address rejections. The51 nonobserver exceptions now have exact individual
source interpretations. Of500 residuals,498 retain inherited declaration
predicates and two have new native-tail bindings. All47 coordinates have
individually read meanings:46 source-supported, one withheld mismatch. The208
prospectively frozen calibration identities/scopes have been read and exposed
with their complete inherited claims, payloads, debt and provenance; this is
not208 independent theorem checks, main decisions or new training examples.

The source-role implication requires a new exact occurrence, the actual pinned
factory/operand and its complete reviewed predicate. Names and proximity do not
meet those premises. Whole-dictionary emitters and narrower native indexed
boundary interpretations retain their different strengths. Unknown sources,
unsupported controls and missing bindings fail closed. Literal native/proved/
semantic-executable flags remain historical attribution, not executors.

## Material findings and falsifiers

- `coord-t235-transient-cycle` is withheld. Publisher
  `apoly/theory235_publication.py:179` labels `[869,11,79]` as modulus/tail/cycle
  of base powers modulo869. Native `theory235-base-cycle.json` at
  `/TransientCyclicTheorem/exhaustive_clients` instead supplies census869;
  `apoly/theory235_base_cycle.py:312` checks `len(exhaustive)==11*79`.
  The selected provenance and literal are real, but the advertised tail11/cycle79
  meanings are not established by that source. Preserve the withholding;
  main may adjudicate the contradiction separately, never silently repair it.
- P6881/P6883 both declare arity3 and two input sorts, explicitly nonexecuting.
  Their source-role interpretation does not admit either spectral-action or
  automorphic-trace execution. Missing geometric/global comparison inputs remain.
- The actual T127 formal statement is rational two-torsion vanishing, not
  integral2-primary or geometric vanishing. Rankless heuristic octahedral cells
  remain rankless and unfilled; four primary painted-prism residuals remain.
- `coord-small-diagonal-c2-fixed` uses simultaneous inversion with parity
  `(-1)^(p+q)`, not an S3 transposition. The cyclic-C16 numerical coordinate is a
  floating diagnostic, not an exact real or uniform analytic error bound.
  Gram exponents147/833 are base8 exponents, not determinant values;
  rational Hodge175 differs from complex H22 dimension231.
- Five inherited strict results are rejected address bindings, not accepted
  receipts: T187-ROUTE-WORK-14106 and t187-work-14106 point to Work14134/Claim187.70
  despite Work14106/Claim187.42; T196-ROUTE-WORK-16773 and t196-e-work-16773 point
  to Work16794/Claim196.26 despite Work16773/Claim196.5; T196-ROUTE-WORK-16774
  points to Work16793/Claim196.25 despite Work16774/Claim196.6. The exact new
  advisory rejection readings and Work/source pins are in the JSON summary.
- Source-pin drift, wrong occurrence or boundary order, changed coefficient,
  broadened finite quantifier, erased coinput, incompatible receiver, repaired
  arity by fiat or reversed residual polarity falsifies the role application.
  Hash equality alone is never a proof of the underlying mathematics.

## Residual tails and contracts

`T157-SCOPE-05` is exactly the fifth `/scope_stops` entry of
`theory157-interactions-panel.json`, projected by `apoly/theory157_atlas.py`:
finite Hodge packages do not construct classic-Hodge cycles. This is a scoped
nonpromotion boundary, not a universal impossibility theorem.
`T168-OPEN-SEMISTABLE-ARITHMETIC` is the source semistable/target arithmetic row
of `theory168-interaction-matrix.json`, projected by
`apoly/theory168_publication.py`: monodromy and KMS/time data remain without a
comparison functor. Neither tail discharges a benchmark. The other498 source
predicates do not interpret `kernel` as necessarily linear or `zero_means` as
an independently proved iff.

The JSON summary pins all inherited role contracts used by the root probe,
plus `theory258-observer-review.md`, `theory259-bulk-residuals.md`,
`theory260-bulk-residuals.md`, `theory261-bulk-residuals.md`. Source-role reuse
does not replay the finite residual-minimality or F5-orbit proof entry points.
Source contracts remain the review unit; generated companion rows are not
independent mathematical experiments. Main must read/adjudicate these arguments,
all51 exception interpretations, all47 coordinate meanings and208 calibration
cards before any operational admission.

## All51 exceptional arguments

| Exact ID | Operative argument and debt |
|---|---|
'''+ex_table+'\n\n## All47 coordinate meanings\n\n| Exact ID | Meaning and retained guard |\n|---|---|\n'+co_table+'\n'
    summary={'schema':'Theory266SourceRoleReviewSynthesis-v1','baseline_commit':BASELINE,'allocation':27987,'strict_nonobserver':27389,'strict_address_rejections':rejected,'individual_exceptions':51,'coordinates':co['counts'],'residual_inherited_predicates':498,'residual_tail':2,'calibration_identity_scope_rows':208,'calibration_interpretation_counts':calibration['by_interpretation_kind'],'source_contract_pins':contracts,'advisory_source_pin_count':len(audit_sources),'advisory_source_pin_map_digest':digest(audit_sources),'advisory_source_pins_validated':True,'additional_source_pins':s.pins,'mathematical_claims_verified':0,'historical_proof_replays':0,'generic_executable_bindings':0,'automatic_promotions':0,'main_adjudication_status':'pending','code_pins':{x:file_sha(ROOT/x) for x in ['apoly/theory266_bulk_review_summary.py','apoly/theory266_bulk_review_exceptions.py','apoly/theory266_bulk_review_coordinates.py','apoly/theory266_bulk_review_residuals.py']}}
    if write:
        install('theory266-bulk-calibration-inputs.json',json_data(calibration));install('theory266-bulk-exception-review.md',exception_md.encode());install('theory266-bulk-source-review.md',source_md.encode())
        summary['input_pins']={x:file_sha(ROOT/x) for x in input_paths+['theory266-bulk-calibration-inputs.json','theory266-bulk-exception-review.md','theory266-bulk-source-review.md']};install('theory266-bulk-source-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if not k.endswith('pins') and k!='strict_address_rejections'},indent=2))
    return calibration,summary

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');run(p.parse_args().write)
