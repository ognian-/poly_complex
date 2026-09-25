"""Final-frame calibration identities and source-role synthesis; no admission."""
import argparse
from collections import Counter
import gzip
import json
import re

from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require
import theory267_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST, RECORDS, CHECKS, PROBE

EXCEPTION = 'theory267-bulk-exception-review-v2.json'
COORDINATE = 'theory267-bulk-coordinate-review.json'
RESIDUAL = 'theory267-bulk-residual-review.json'
RESIDUAL_ROWS = 'adjudication/theory267/residual-rule-checks-v1.jsonl.gz'
TAIL = 'adjudication/theory267/residual-tail-v1.json'
CALIBRATION = 'theory267-bulk-calibration-inputs.json'

SPECIAL = {
 't123-h-bridge-derived-upper-cyclic': 'The historical three-edge grouping says the finite genuine upper residual has room for, but does not construct, the forced Tate operator. Its proved-or-source-bounded label does not fill that missing operator.',
 't126-h-bridge-Kuranishi-domain': 'The five-edge Kuranishi grouping retains the L588 direct-sum lift locus and the exact24-dimensional mismatch. Its rank4 is an address rank and proved-or-partial status is not a proof that the mismatch vanishes.',
 't252-cell-filtered-history': 'The mixed-exact-open cell joins effective filtration and proof-history interfaces. It preserves receiver, coefficient, occurrence, observer and residual fields; incidence does not identify filtration with history forgetting.',
 'T154-INDEPENDENT-118': 'The stored read-free projector_plus_idempotent check passed in the named finite reconstruction panel. This reading is not a second independent run or a universal idempotence theorem.',
 'T229-SCHEMA-LIFTUNBOUNDEDSOLIDCOMPARISON': 'The source expressly labels LiftUnboundedSolidComparison conditional-hole. The unbounded solid comparison remains an unsupplied native input, not obtained from the recipe name or bounded/perfect cases.',
 'P1010': 'The toric star-subdivision signature retains its native finite hypotheses. The coarse fold loses exceptional divisor and discrepancy data; a declared realization operation cannot invert that forgetting without those inputs.',
 'P12193': 'The route names Work9505 receipt inside publication Work9616. These are different declared roles, not automatically a bad address: the complete native declaration is retained and receipt-is-not-theorem remains explicit.',
 'P18064': 'T188TransportBoundaryH4 declares semantic_executable=true for a TypedPacket schema, but no executable binding is admitted by source reading. Class/representative, finite-presented/arbitrary and strict-pro/solid guards remain substantive.',
 'P37035': 'Ordered-root-cover construction requires an actual squarefree binary octic and retained root order/normalization. The named executor and historical bounded-exact flag do not instantiate that input or supply a geometric theorem here.',
}


def read(path):
    return json.loads((ROOT/path).read_text())


def lines(path):
    return [json.loads(x) for x in gzip.decompress((ROOT/path).read_bytes()).decode().splitlines()]


def scope(row, role):
    rid, collection = row['record_id'], row['collection']
    if rid in SPECIAL:
        return SPECIAL[rid]
    if role.get('operative_claim'):
        return role['operative_claim']
    return {
        'residual_signatures': 'Exact residual declaration with historical polarity; kernel need not be linear, zero_means is not a freshly proved iff, and no missing native receiver or producer is supplied.',
        'grammar': 'Exact named signature or receipt declaration; distinct coinputs remain uninstantiated and this reading authorizes no executor.',
        'higher_cells': 'Exact native boundary/incidence or indexed witness declaration; grouping and address rank do not supply a chain differential, map, commutation or filler.',
        'nodes': 'Exact carrier or receipt address; registering an object name and rank supplies neither an inhabited native datum nor a geometric dimension.',
        'edges': 'Exact addressed relation, dependency or registration; endpoints and reflects flags do not supply maps, inverse identities or omitted coinputs.',
        'proof_routes': 'Exact historical route, query, receipt or native-operand role; source status, sequence and classifier verdict provide no new mathematical entailment.',
    }[collection]


def run(write=False):
    m, probe = read(MANIFEST), read(PROBE)
    ids = m['calibration_ids']
    require(len(ids)==len(set(ids))==208, 'calibration allocation differs')
    rows = {r['record_id']:r for r in selected()}
    checks = {r['record_id']:r for r in lines(CHECKS)}
    ex, co, residual = read(EXCEPTION), read(COORDINATE), read(RESIDUAL)
    rr = lines(RESIDUAL_ROWS)
    require(len(rows)==27938 and len(checks)==27361, 'final frame changed')
    require(ex['allocated']==43 and ex['counts']=={'supported-source-role':42,'withheld-source-binding':1}, 'exception dispositions changed')
    require(co['allocated']==44 and co['counts']=={'supported-source-role':44}, 'coordinate dispositions changed')
    require(residual['allocated']==len(rr)==490 and not residual['exceptions'], 'residual allocation changed')
    advisories = {r['record_id']:r for r in ex['records']+co['records']+rr}
    require(len(advisories)==577 and set(advisories).isdisjoint(checks), 'source-role partition overlaps')
    require(set(rows)==set(advisories)|set(checks), 'source-role partition incomplete')
    individual = {r['record_id'] for r in ex['records']+co['records']}
    s, cards = SnapshotSources(), []
    for rid in ids:
        row = rows[rid]
        payload, occurrence = s.selected_occurrence(row)
        role = advisories.get(rid, checks.get(rid))
        require(role is not None and role['payload_sha256']==row['payload_sha256'], 'calibration role absent or changed')
        require(role.get('selected_payload',payload)==payload, 'calibration payload changed')
        kind = ('explicit-advisory' if rid in individual else 'inherited-residual-predicate') if rid in advisories else 'inherited-source-family-predicate'
        cards.append({'record_id':rid,'selected_record':row,'source_ref':occurrence,
            'strict_source_predicate':checks.get(rid),'advisory_role':role if rid in advisories else None,
            'identity':{'label':payload.get('name',payload.get('title',payload.get('role',payload.get('carrier',rid)))),
                'collection':row['collection'],'status_declared':payload.get('status',payload.get('strength')),
                'payload_sha256':row['payload_sha256']},
            'scope_interpretation':scope(row,role),'exact_inherited_claim':role.get('operative_claim',role.get('retained_claim',{})),
            'retained_debt':role.get('retained_debt',[]),'interpretation_kind':kind,
            'identity_scope_read':True,'individual_mathematical_review':False,
            'reading_scope':'Compact identity, declared role and retained scope read; complete inherited payload/argument exposed, not every proof or source body independently re-read.',
            'main_review_status':'pending main independent read/adjudication','automatic_promotions':0})
    require(all(s.verify_unchanged().values()), 'calibration occurrence changed')
    input_paths=[MANIFEST,RECORDS,CHECKS,PROBE,EXCEPTION,COORDINATE,RESIDUAL,RESIDUAL_ROWS,
        ex['records_path'],co['records_path']]
    calibration={'schema':'Theory267CalibrationIdentityScopeAdvisory-v1','baseline_commit':BASELINE,
        'allocated':208,'calibration_ids':ids,'records':cards,
        'scope':'All208 compact identities, declared roles and bounded scopes read; not208 independent theorem checks, source-body reproofs or main admissions.',
        'by_interpretation_kind':dict(Counter(r['interpretation_kind'] for r in cards)),
        'by_collection':dict(Counter(r['identity']['collection'] for r in cards)),
        'source_pins':dict(s.pins),'input_pins':{p:file_sha(ROOT/p) for p in input_paths},
        'code_sha256':file_sha(ROOT/'apoly/theory267_bulk_review_summary.py'),
        'main_adjudication_status':'pending','automatic_promotions':0,'mathematical_claims_verified':0}
    rejected=[]
    for row in checks.values():
        if row['disposition']!='reviewed-role-rejection':
            continue
        rid=row['record_id']; addressed=int(re.search(r'work-(\d+)',rid,re.I)[1])
        wp=f'work-{addressed}.md'; wt=s.text(wp)
        rp=row['selected_payload'].get('evidence',row['selected_payload'].get('carrier'))
        receipt=s.data(rp); claim=re.search(r'Claim\s+([\d.]+)',wt)[1].rstrip('.')
        require(receipt['work']!=addressed, 'source-binding rejection changed')
        rejected.append({'record_id':rid,'advisory_decision':'withheld-source-binding',
            'argument':f'Addressed Work{addressed}/Claim{claim} differs from referenced Work{receipt["work"]}/Claim{receipt["claim"]}. Reject this address interpretation only; neither theorem is disproved.',
            'addressed_work':addressed,'addressed_claim':claim,'referenced_work':receipt['work'],'referenced_claim':receipt['claim'],
            'actual_work_evidence_links':re.findall(r'\((evidence/[^)]+\.json)\)',wt),
            'source_refs':[s.ref(wp),s.ref(rp)],'inherited_check':row,
            'reopening':'Append a corrected exact Work/evidence/document binding without rewriting the selected payload.',
            'mathematical_claim_verified':False,'automatic_promotions':0})
    require(len(rejected)==5, 'strict rejection count changed')
    additional=[r for r in ex['records'] if r['advisory_decision']=='withheld-source-binding']
    contracts={**probe['argument_pins'],**residual['source_contract_pins']}
    for p,sha in contracts.items():
        require(file_sha(ROOT/p)==sha, 'contract pin drift '+p)
    audit_sources={}
    for packet in [ex,co,residual,calibration]:
        for p,sha in packet.get('source_pins',{}).items():
            require(p not in audit_sources or audit_sources[p]==sha, 'source packet pin disagreement')
            audit_sources[p]=sha
    audit_sources.update(s.pins)
    verifier=SnapshotSources()
    for p,sha in audit_sources.items():
        verifier.raw(p)
        require(verifier.pins[p]==sha, 'source pin drift '+p)
    require(all(verifier.verify_unchanged().values()), 'source drift during final audit')
    previous=read('adjudication/theory266/selection-frame-probe-v1.json')
    kernel_delta={k:{'previous_count':previous['by_kernel'].get(k,0),'current_count':probe['by_kernel'].get(k,0)}
        for k in sorted(set(previous['by_kernel'])|set(probe['by_kernel']))
        if previous['by_kernel'].get(k,0)!=probe['by_kernel'].get(k,0)}
    tail={'schema':'Theory267ResidualTailSourceRoleAdvisory-v1','baseline_commit':BASELINE,
        'allocated':0,'records':[],'source_pins':{},'reason':'All490 residual source declarations satisfy inherited predicates; no new tail was allocated.',
        'records_sha256':digest([]),'source_contract_pins':residual['source_contract_pins'],
        'mathematical_claims_verified':0,'automatic_promotions':0,'main_adjudication_status':'pending'}
    table=lambda pairs:'\n'.join('| `'+rid+'` | '+str(arg).replace('|','\\|')+' |' for rid,arg in pairs)
    ex_table=table((r['record_id'],r['argument']) for r in ex['records'])
    rejection_table=table((r['record_id'],r['argument']) for r in rejected+additional)
    residual_table='\n'.join('| '+k+' | '+str(v)+' |' for k,v in sorted(residual['by_kernel'].items()))
    exception_md='# Theory267 final-frame exceptional source roles\n\nAdvisory only: all43 individually addressed,42 supported source roles and one completed source-binding rejection. Zero fresh mathematical proofs or executable bindings. Final v2 packet preserves the initial withheld v1 packet and adds the exact rejection proof; no selected payload was changed. Main adjudication remains pending.\n\n| Exact ID | Operative argument and retained debt |\n|---|---|\n'+ex_table+'\n'
    residual_md='# Theory267 final-frame residual review\n\nAll490 residual records receive exact inherited source-declaration predicates. No new tail, no historical proof replay and no fresh mathematical verification. Kernel is not presumed linear; zero_means is not promoted to a proved iff. Full selected payloads and retained claims are in the compressed ledger.\n\n| Inherited predicate | Records |\n|---|---:|\n'+residual_table+'\n\nThe empty residual-tail-v1 receipt records zero allocation, not additional evidence. Four inherited contract files are pinned in the JSON review. Main admission and all benchmark discharges remain separate.\n'
    calibration_md='# Theory267 calibration identity/scope review\n\nAll208 prospectively frozen compact identities, declared roles and bounded scopes were read. Complete selected payloads and exact inherited arguments remain exposed in theory267-bulk-calibration-inputs.json. This is not208 independent proofs, complete source-body rereads, main decisions or training families. Nine focused interpretation clamps address actual final-frame records, including the unbounded-solid conditional hole, lost toric exceptional support and two historical executable flags that do not authorize execution here.\n\nInterpretations: '+canonical(calibration['by_interpretation_kind'])+'.\n\nMain independent read/adjudication remains pending; automatic_promotions=0.\n'
    source_md=f'''# Theory267 final historical-frame source review

Advisory only. Baseline `{BASELINE}`; selection `{MANIFEST}`
SHA256 `{file_sha(ROOT/MANIFEST)}`. All selected payloads remain unchanged.
No old mathematical proof, Lean build or native experiment was replayed.
`automatic_promotions=0`; main integration alone determines admission.

## Coverage and authority

This is the complete27938-record remaining frame, excluding251907 previously
reviewed occurrences from279845 historical records. The root-owned probe checked
27361 nonobserver source-role predicates, including five rejected address bindings.
All43 exceptions have individual source-role arguments:42 support their bounded
historical interpretation, while one has a completed rejected-binding argument.
All44 coordinates have separately read meanings and source bindings. All490
residuals satisfy inherited declaration predicates; the native-tail allocation is
zero. All208 frozen calibration identities and scopes were read in compact form,
with complete payloads, inherited claims and debt exposed. They are not208
independent mathematical checks, source-body reproofs or main admissions.

Exact source-role reuse requires the selected occurrence, actual pinned factory
and operand, and complete predicate guards. Hash equality, names, rank, reflects,
native/proved flags and proximity are insufficient for mathematical entailment.
The source argument distinction between whole-dictionary projection, indexed
boundary meaning and native-witness address is retained. Missing receivers and
uninstantiated coinputs remain holes; no generic executable binding is admitted.

## Material findings

- Six row-level address interpretations are rejected, spanning four addressed
  Works. Two rows address Work10619 but reference Work10607; two address Work12797
  but reference Work12959; Work14110 references Work14274; Work16773 references
  Work16794. These are source-binding defects, not theorem refutations. The new
  exceptional T172 route rejection extends the five root-probe rejections.
- The final exception packet is append-only v2. Its predecessor recorded an
  unresolved withholding; v2 pins the selected wrong receipt, actual Work link,
  correct linked receipt and native resolver. Neither the selected record nor
  earlier report was silently repaired.
- P6875 has declared arity4 but only three input sorts and is explicitly
  nonexecuting. The signature defect remains visible. P44311 is a guarded
  pointwise-kernel-overlap research recipe, not an executable normalizer theorem.
- The coordinate reader retained two missing-axis metadata defects in
  coord-rdic-forman-d2 and coord-t199-rdic-curvature-d2 while spelling out the
  actual curvature/multiplicity pairs. Four floating diagnostics remain
  numerical, not exact real or uniform analytic certificates. The separate
  coordinate report preserves all44 operative meanings and guards.
- The calibration's unbounded-solid comparison is explicitly a conditional
  hole. P18064 and P37035 retain historical executable flags without this review
  admitting runtime bindings. P1010 retains lost exceptional support/discrepancy.
  These actual identities differ from previous-frame calibration cards.
- Wrong source occurrence, changed ordered boundary, broadened finite domain,
  erased coefficient/receiver/coinput, repaired arity, or reversed residual
  polarity falsifies a source-role application. Drift checks do not prove the
  underlying geometry or analysis.

## Exact rejected address readings

| Record | Argument |
|---|---|
{rejection_table}

## Residual declarations and changes

| Inherited predicate | Records |
|---|---:|
{residual_table}

There is no new residual predicate or residual-tail proof in this frame. The
root's strict family kernels are reused; their changed census, including any
absent kinds, is retained as current-versus-Theory266 counts in the JSON summary.
These frequencies are not independent mathematical experiments. The exception
reader adds actual final-frame source projections and six-binding rejection
integration, not wholesale prior-ID substitution. All inherited argument and
residual contracts, concrete source pins, readers and selection inputs are pinned.
The parent has sole responsibility for reading/adjudicating source families,
43 exceptions,44 coordinate meanings and208 calibration cards before admission.

## All43 exceptional interpretations

| Exact ID | Operative argument and retained debt |
|---|---|
{ex_table}
'''
    code_paths=['apoly/theory267_bulk_review_summary.py','apoly/theory267_bulk_review_exceptions.py',
        'apoly/theory267_bulk_review_coordinates.py','apoly/theory267_bulk_review_residuals.py']
    summary={'schema':'Theory267SourceRoleReviewSynthesis-v1','baseline_commit':BASELINE,
        'allocation':27938,'strict_nonobserver':27361,'strict_address_rejections':rejected,
        'additional_exception_address_rejections':additional,'source_binding_rejection_count':6,
        'individual_exceptions':43,'exception_counts':ex['counts'],'exception_packet':EXCEPTION,
        'coordinates':co['counts'],'coordinate_role_counts':co['role_counts'],
        'residual_inherited_predicates':490,'residual_tail':0,'calibration_identity_scope_rows':208,
        'calibration_interpretation_counts':calibration['by_interpretation_kind'],
        'source_contract_pins':contracts,'advisory_source_pin_count':len(audit_sources),
        'advisory_source_pin_map_digest':digest(audit_sources),'advisory_source_pins_validated':True,
        'additional_source_pins':s.pins,'strict_kernel_census_delta':kernel_delta,
        'strict_new_kernel_ids':sorted(set(probe['by_kernel'])-set(previous['by_kernel'])),
        'strict_absent_previous_kernel_ids':sorted(set(previous['by_kernel'])-set(probe['by_kernel'])),
        'mathematical_claims_verified':0,'historical_proof_replays':0,'generic_executable_bindings':0,
        'automatic_promotions':0,'main_adjudication_status':'pending',
        'code_pins':{p:file_sha(ROOT/p) for p in code_paths}}
    if write:
        install(TAIL,json_data(tail));install(CALIBRATION,json_data(calibration))
        documents={'theory267-bulk-exception-review.md':exception_md,'theory267-bulk-residual-review.md':residual_md,
            'theory267-bulk-calibration-review.md':calibration_md,'theory267-bulk-source-review.md':source_md}
        for path,value in documents.items(): install(path,value.encode())
        summary['input_pins']={p:file_sha(ROOT/p) for p in input_paths+[TAIL,CALIBRATION]+list(documents)}
        install('theory267-bulk-source-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if not k.endswith('pins') and k not in {'strict_address_rejections','additional_exception_address_rejections','strict_kernel_census_delta'}},indent=2))
    return calibration,summary


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true')
    run(p.parse_args().write)
