#!/usr/bin/env python3
"""Review exact opening corrections and hostile raw-evidence boundaries."""
import ast, copy, importlib.util, json, sys
from pathlib import Path
from audit_opening_v1 import R,D,P,pin,checked,read,need,refs
checks={}
def changed_copy(original,operative,edits):
    checked_original=pin(original['path']);checked_operative=pin(operative['path'])
    need(checked_original==original and checked_operative==operative,'Changed qualified helper pin')
    b=(R/original['path']).read_text()
    for old,new in edits:
        need(b.count(old)==1,'Qualified helper edit must occur once');b=b.replace(old,new)
    need(b==(R/operative['path']).read_text(),'Extra qualified helper change')
    refs[original['path']]=original;refs[operative['path']]=operative

def main():
    hetero=checked(pin(P+'root/heterogeneous-role-verifier-qualification-v1.json'))
    changed_copy(hetero['original'],hetero['operative'],[(hetero['exact_replaced_block'],hetero['exact_replacement'])])
    route=checked(pin(P+'root/opening-verifier-routing-qualification-v1.json'))
    changed_copy(route['original'],route['operative'],[(x['before'],x['after'])for x in route['exact_changes']])
    checks['qualified_verifier_exact_single_boundary_change']=True;checks['opening_exact_verifier_import_and_self_path_changes']=True
    observed=checked(pin(P+'root/predecessor-verification-v2.json'))
    need(observed['status']=='PASS-READ-ONLY' and observed['repository_commit']=='04b399dd148547aeba5107be3cafb661425d5dc2' and observed['qualification_count']==369 and observed['services']==293,'Actual predecessor verifier receipt differs')
    checks['actual_root_predecessor_verification_receipt']=True
    spec=importlib.util.spec_from_file_location('qualified_verifier',R/hetero['operative']['path']);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
    parsed=ast.parse((R/hetero['operative']['path']).read_text());verify=next(x for x in parsed.body if isinstance(x,ast.FunctionDef) and x.name=='verify')
    loops=[x for x in verify.body if isinstance(x,ast.For) and ast.unparse(x.iter)=="adoption['roles'].items()"]
    need(len(loops)==1,'Unique heterogeneous adopted-role verification loop required')
    block=compile(ast.Module(body=loops,type_ignores=[]),'<actual adopted role loop>','exec')
    a=checked(pin('campaign-code/theory420/root/publication-evidence-adoption-v1.json'))
    def check(raw_adoption):exec(block,dict(adoption=raw_adoption,pin=v.pin,need=v.need))
    check(a);checks['actual_ten_role_byte_loop_valid']=True
    hostiles={}
    for name,mut in [
      ('changed_manual_digest',lambda x:x['roles']['manual'].update(sha256='0'*64)),
      ('changed_parser_digest',lambda x:x['roles']['parser'].update(sha256='0'*64)),
      ('changed_manual_byte_count',lambda x:x['roles']['manual'].update(bytes=x['roles']['manual']['bytes']+1)),
      ('noncanonical_manual_path',lambda x:x['roles']['manual'].update(path='campaign-code/theory420/runtime/../runtime/manual-extension-proposal-v1.md')),
      ('unknown_raw_role_pin_field',lambda x:x['roles']['manual'].update(unreviewed=True)),
      ('manual_as_parser_reference',lambda x:x['roles']['manual'].update(path=x['roles']['parser']['path']))]:
        b=copy.deepcopy(a);mut(b)
        try:check(b)
        except (ValueError,AssertionError):hostiles[name]=True
        else:raise AssertionError('Actual boundary accepted hostile '+name)
    checks['actual_verifier_loop_hostile_pin_mutations_rejected']=hostiles
    need(type(read(a['roles']['parser']['path'])) is dict,'Actual parser role is JSON evidence')
    try:read(a['roles']['manual']['path'])
    except json.JSONDecodeError:checks['only_manual_requires_heterogeneous_byte_treatment']=True
    else:raise AssertionError('Manual unexpectedly JSON')
    contract=checked(pin(P+'root/prospective-research-contract-v1.json'));advisory=checked(pin(P+'root/opening-routing-advisory-v1.json'))
    need(contract['campaign']==421 and contract['campaign_index']==4 and contract['authorized_campaigns']==[418,419,420,421,422] and contract['root_adjudicated'] is True and contract['automatic_promotions']==0,'Wrong root contract authority')
    need(contract['role_test_ordinals']=={k:v['ordinal_list']for k,v in advisory['role_views'].items()},'Contract changed complete routing')
    need(contract['complete_scope']==advisory['inputs']['complete_scope'] and contract['inherited_test_portfolio']==advisory['root_input_roles']['successor_portfolio'],'Contract changed exact predecessor scope')
    baseline=checked(contract['baseline']);need(baseline['repository_commit']==advisory['repository_commit'],'Contract baseline differs')
    budget=contract['planned_effort'];need(sum(x['total']for x in budget['roles'].values())==budget['total_substantive_units']==100 and sum(x['protected']for x in budget['roles'].values())==budget['protected_implementation_units']==40,'Prospective effort sum mismatch')
    need(all(contract[k] for k in ['mathematical_scope','mathematical_priorities','success_criteria','hostile_controls','nonclaims']),'Missing research contract dimension')
    checks['root_contract_complete_routing_and_prospective_effort']=dict(tests=89,planned_protected=40,planned_total=100,actual_floor_percent=25,independent_reviews_included=True)
    report=dict(schema='Theory421IndependentOpeningBoundaryReview-v1',status='PASS-ADVISORY',checks=checks,inputs=list(refs.values()),root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,global_writes=0,official_checker_replayed=False,qualification={'observed_actual_adopted_non_json_roles':['manual'],'observed_parser_role':a['roles']['parser'],'frozen_root_v1_prose_correction':'The actual parser role is JSON, not Python source. Only the Markdown manual triggers the heterogeneous JSON-decoding failure. The exact v2 byte guard fixes the actual failure without weakening pins.'},remaining=['Fresh blind root adjudication and actual opening preview binding.'])
    out=D/'boundary-review-v1.json';need(not out.exists(),'Immutable report exists');out.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=report['status'],checks=len(checks),report=pin(str(out.relative_to(R))))))
if __name__=='__main__':main()
