"""Fresh changed-library current carrier/admission/recipe review.

The earlier receipts remain exact pre-qualification observations. This runs
cheap written retrieval only; Source data and native mathematics are not replayed.
"""
import argparse, importlib.util, json, os, re, shlex, subprocess
from collections import Counter
from hashlib import sha256
from math import comb, gcd
from check_search_v1 import ROOT, OUT, canonical, pin, load, check, visit, freeze, ranked, CHECKS, ERRORS, PINS

TARGET='t370-CM15-primitive-integral-rational-exceptional-Hodge-target'

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--successor');args=parser.parse_args()
    cfg=load('search-current.json');cfgpath=cfg['immutable_configuration'];manualpath=cfg['immutable_manual']
    check(cfgpath=='theory370-search-current-v2.json','actual maintained current370 v2 config installed')
    check((ROOT/'search-current.json').read_bytes()==(ROOT/cfgpath).read_bytes()
          and (ROOT/'search-manual.md').read_bytes()==(ROOT/manualpath).read_bytes(),
          'maintained v2 config and manual equal frozen bytes')
    visit(cfg)
    oldcfg=load('theory370-search-current-v1.json')
    check(cfg['backend']==oldcfg['backend'] and cfg['data']==oldcfg['data'] and cfg['runtime_revision']==oldcfg['runtime_revision']
          and cfg['reviewed_frontier']['operator_dependencies']==oldcfg['reviewed_frontier']['operator_dependencies'],
          'carrier qualification leaves Source/native/backend/operator dependencies unchanged')
    oldsearch=load('campaign-code/theory370/review/publication/search-integration-receipt-v2.json')
    oldphysical=load('campaign-code/theory370/review/publication/physical-publication-integrity-v1.json')
    oldfinal=load('campaign-code/theory370/review/publication/final-continuity-integrity-v2.json')
    visit(oldsearch);visit(oldphysical['evidence']);visit(oldfinal['previous_failed_receipt'])
    visit(oldfinal['current_successor']);visit(oldfinal['official_observations'])
    check(oldsearch['status']==oldphysical['status']==oldfinal['status']=='BOUNDED-PASS',
          'all frozen pre-qualification observations preserved as historical')
    manifest=load(cfg['reviewed_frontier']['manifest']['path']);visit(manifest)
    oldmanifest=load(oldcfg['reviewed_frontier']['manifest']['path'])
    check(manifest['libraries'][:-1]==oldmanifest['libraries'][:-1], 'exact inherited369 62record library pin prefix preserved')
    records=[]
    for library in manifest['libraries']:
        rows=load(library['records']['path'])['records'];admission=load(library['admission']['path'])
        visit(rows);visit(admission);decisions={r['id']:r for r in admission['decisions']}
        check(set(decisions)=={r['id'] for r in rows} and len(decisions)==len(rows)==len(admission['decisions'])
              and all(sha256(canonical(r)).hexdigest()==decisions[r['id']]['record_sha256'] for r in rows),
              'current v2 exact root admission canonical hashes '+library['records']['path'])
        check(admission['adjudicated_by']=='root' and admission['automatic_promotions']==0
              and admission['status']=='ADMITTED-SCOPED-WITH-GUARDS','sole root scoped admission '+library['records']['path'])
        records+=rows
    byid={r['id']:r for r in records};oldrows=load(oldmanifest['libraries'][-1]['records']['path'])['records']
    newrows=load(manifest['libraries'][-1]['records']['path'])['records']
    changed=[r['id'] for r in oldrows if byid[r['id']]!=r]
    added=set(byid)-{r['id'] for r in records[:62]+oldrows}
    check(len(records)==len(byid),'all current addresses distinct')
    check(changed==[TARGET] and len(added)==1,'only actual CM15 carrier row revised plus one explicit qualification record', changed=changed,added=sorted(added))
    check(all(r['semantic_executable'] is False and r['native_ports']==0 and r['native_input_inferred'] is False
              and r['full_parent_closed'] is False and r['original_completion_tests_pending'] is True
              and r['automatic_promotions']==0 and r['guards'] and r['remaining_operand'] for r in records),
          'all current written records retain native and original completion boundaries')
    corrected=byid[TARGET];normalized=re.sub(r'\s+','',corrected['statement']).casefold()
    check('actualprimitivecm15factor' not in normalized and 'full' in normalized and 'jac(c15)' in normalized
          and ('genus7' in normalized or 'genus-seven' in normalized or 'genus-seven' in corrected['statement'].casefold()),
          'strong direct current statement full genus7 Jac(C15) carrier and no wrong primitive-factor phrase',
          actual_statement=corrected['statement'])
    check('1001' in corrected['statement'] and '396' in corrected['statement'] and '15' in corrected['statement'],
          'corrected full carrier retains actual1001 coordinates396supportgcd15 arithmetic')
    carrier_path='campaign-code/theory370/root/CM15-carrier-exact-receipt-v1.json'
    carrier=load(carrier_path);factors=carrier['rational_factor_labels']
    partition={name:set(labels) for name,labels in factors.items()}
    check(partition==dict(X15={a for a in range(1,15) if gcd(a,15)==1},
                         J3={5,10},J5={3,6,9,12})
          and set().union(*partition.values())==set(range(1,15))
          and sum(map(len,partition.values()))==14,
          'independent rational cyclotomic factor label partition ranks8plus2plus4')
    actual=[]
    for unit in [a for a in range(1,15) if gcd(a,15)==1]:
        support=sorted({unit*a%15 for a in (1,7,10,12)})
        degree=[len(set(support)&partition[key]) for key in ('X15','J3','J5')]
        actual.append(dict(u=unit,support=support,factor_multidegree=degree))
    check(actual==carrier['trace_support_multidegrees'] and all(r['factor_multidegree']==[2,1,1] for r in actual),
          'independent8conjugate support reconstruction and mixed multidegree2,1,1')
    check([len({1,6,11,12}&partition[key]) for key in ('X15','J3','J5')]==carrier['other_orbit_multidegree']==[2,0,2],
          'independent other exceptional support multidegree2,0,2')
    check(comb(14,4)==carrier['full_H4_coordinates']==1001 and comb(8,4)==carrier['primitive_H4_coordinates']==70
          and carrier['projection_to_primitive_fourth_wedge']=='zero'
          and carrier['integral_product_decomposition_claimed'] is False and carrier['cycle_claimed'] is False,
          'full1001versusprimitive70 marking and rational projection zero with no integral product or cycle claim')
    check(pin(carrier['primary_proof']['path'])['sha256']==carrier['primary_proof']['sha256'],
          'exact primary full-Jacobian proof bytes unchanged')
    spec=importlib.util.spec_from_file_location('qualified370_reviewed',ROOT/'apoly/reviewed_frontier_search.py')
    service=importlib.util.module_from_spec(spec);spec.loader.exec_module(service);owner=service.ReviewedFrontier(cfg)
    exact=[];parents=[];parentids=[q['commitment_id'] for q in load('campaign-code/theory370/execution-scope-v1.json')['questions']]
    try:
        for row in newrows:
            query=owner.query(row['id'],16);expected=ranked(records,row['id'])
            check(query['matches']==expected[:16] and query['full_eligible_order']==[r['id'] for r in expected]
                  and query['matches'][0]['record']==row and query['matches'][0]['exact_address'],
                  'actual latest exact admitted record full guards authority ranking '+row['id'])
            check(query['Source_instances']==query['native_checker_calls']==query['automatic_promotions']==query['atlas_mutations']==0,
                  'actual latest reviewed address zero Source native promotion '+row['id'])
            if row['id']==TARGET:
                check(query['matches'][0]['record']['statement']==corrected['statement']
                      and 'actualprimitivecm15factor' not in re.sub(r'\s+','',query['matches'][0]['record']['statement']).casefold(),
                      'actual returned current CM15 statement wrong carrier absent')
            exact.append(query)
        for parent in parentids:
            query=owner.query(parent,16);expected=ranked(records,parent)
            check(query['matches']==expected[:16] and query['full_eligible_order']==[r['id'] for r in expected]
                  and query['Source_instances']==query['native_checker_calls']==query['automatic_promotions']==0,
                  'actual latest parent full eligible order authority '+parent)
            parents.append(query)
    finally:owner.close()
    qpin=freeze('qualified-current-exact-addresses-v1.json.gz',exact,True)
    ppin=freeze('qualified-current-all63-parent-addresses-v1.json.gz',parents,True)
    commands=[shlex.split(line) for line in (ROOT/manualpath).read_text().splitlines() if line.startswith('./')]
    recipes=[]
    for i,command in enumerate(commands):
        check(command[0]=='./campaign-code/theory361/run-python.sh' and command[1]=='apoly/current_atlas_search.py'
              and (command[2]=='info' or '--reviewed-only' in command), 'literal v2 cheap recipe scope '+str(i))
        run=subprocess.run(command,cwd=ROOT,capture_output=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),timeout=60)
        paths=[]
        for suffix,raw in [('stdout.json',run.stdout),('stderr.txt',run.stderr)]:
            path=OUT/f'qualified-literal-recipe-{i}.{suffix}'
            if path.exists():assert path.read_bytes()==raw
            else:path.write_bytes(raw)
            paths.append(pin(path.relative_to(ROOT)))
        output=json.loads(run.stdout) if run.returncode==0 else {};arm=output.get('result',{}).get('reviewed_frontier',{})
        okay=run.returncode==0 and output.get('automatic_promotions')==0 and output.get('atlas_mutated') is False
        okay=okay and arm.get('records',arm.get('library_records'))==len(records)
        if command[2]=='query':
            expected=ranked(records,command[3]);cap=int(command[command.index('--limit')+1])
            okay=okay and arm['matches']==expected[:cap] and arm['full_eligible_order']==[r['id'] for r in expected]
            okay=okay and arm['Source_instances']==arm['native_checker_calls']==arm['automatic_promotions']==0
        check(okay,'actual literal v2 recipe '+str(i),args=command,returncode=run.returncode)
        recipes.append(dict(args=command,returncode=run.returncode,stdout=paths[0],stderr=paths[1],status='PASS' if okay else 'FAIL'))
    check(len(commands)==7,'all7 current v2 literal recipes executed')
    successor_ref=None
    if args.successor:
        successor=load(args.successor);successor_ref=pin(args.successor)
        visit(successor.get('current_manual'));visit(successor.get('current_search_configuration'))
        check(successor['current_manual']==pin(manualpath) and successor['current_search_configuration']==pin(cfgpath),
              'qualified complete successor exact currentv2 manual config pins')
        oldscope=load(oldfinal['current_successor']['path']);oldparents={q['commitment_id']:q for q in oldscope['questions']}
        currentparents={q['commitment_id']:q for q in successor['questions']}
        check(len(currentparents)==63 and set(currentparents)==set(oldparents),'qualified successor all63parents unchanged')
        for parent,before in oldparents.items():
            after=currentparents[parent]
            check(after['current_facet_receiver_interpretations'][:len(before['current_facet_receiver_interpretations'])]
                  ==before['current_facet_receiver_interpretations'],'all prior successor interpretation contexts literal prefix '+parent)
            check(after['question']==before['question'] and after['completion_test']==before['completion_test']
                  and after['accepted_pending_source_actions_from_theory368']==before['accepted_pending_source_actions_from_theory368'],
                  'qualified successor original question test actions unchanged '+parent)
        check(sum(len(q['accepted_pending_source_actions_from_theory368']) for q in successor['questions'])==46,
              'all46 source actions remain literal carried')
    report=dict(schema='Theory370IndependentCM15CarrierQualification-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(cumulative_records=len(records),new_library_records=len(newrows),changed_records=len(changed),
                    added_qualification_records=len(added),latest_exact_queries=len(exact),latest_parent_queries=len(parents),
                    actual_literal_recipes=len(recipes),checks=len(CHECKS),pins=len(PINS)),checks=CHECKS,errors=ERRORS,
        configuration=pin(cfgpath),manual=pin(manualpath),manifest=cfg['reviewed_frontier']['manifest'],
        current_exact_address_observations=qpin,current_parent_observations=ppin,literal_recipe_observations=recipes,
        changed_record_ids=changed,qualification_record_ids=sorted(added),qualified_successor=successor_ref,
        current_CM15_statement=corrected['statement'],wrong_primitive_carrier_absent_from_current_returned_statement=True,
        independent_carrier_receipt=pin(carrier_path),independent_reconstructed_supports=actual,
        prior_receipts_retained=True,old_Source_or_native_mathematics_replayed=False,Source_instances=0,
        native_checker_calls=0,automatic_promotions=0,atlas_mutations=0,
        authority='Receiver-carrier serialization correction and exact changed-library integration; prior arithmetic stays scoped to full A15=Jac(C15).')
    ref=freeze('carrier-qualification-integrity-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':main()
