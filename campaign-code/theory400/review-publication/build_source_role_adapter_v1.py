"""Prepare a minimal versioned publication-source wiring repair; no root writes."""
from pathlib import Path
import ast,copy,hashlib,json,re
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;P='campaign-code/theory400/publication-prep/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def save(n,b):
 p=D/n;b=b.encode()if isinstance(b,str)else b;assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
FUNCTION='''def validate_source_review_role(contract, coverage, selected_ref, source_manifest, read_input, pin_input):
    """Exact explicit source role; no fallback to advisory field presence."""
    def need(ok, why):
        if not ok: raise ValueError(why)
    for value, label in ((contract, 'contract'), (coverage, 'coverage')):
        need(value.get('root_adjudicated') is True and type(value.get('automatic_promotions')) is int and value['automatic_promotions'] == 0, 'Unadmitted ' + label)
    decision_ref = contract.get('root_publication_decisions')
    need(type(decision_ref) is dict and set(decision_ref) == {'path','bytes','sha256'}, 'Explicit root decision pin required')
    need(type(decision_ref['path']) is str and re.fullmatch(r'campaign-code/theory400/root/publication-decisions-v[1-9][0-9]*\\.json', decision_ref['path']), 'Versioned current root decision role required')
    need(pin_input(decision_ref['path']) == decision_ref, 'Changed root decision pin')
    decisions = read_input(decision_ref['path'])
    need(decisions.get('schema') == 'Theory400PublicationDecisions-v1' and decisions.get('root_adjudicated') is True and type(decisions.get('automatic_promotions')) is int and decisions['automatic_promotions'] == 0, 'Unadmitted source decisions')
    need(coverage.get('current_selected') == selected_ref, 'Coverage selected role differs')
    need(coverage.get('adjudicated_by') == 'root' and source_manifest.get('automatic_promotions') == 0, 'Current source/coverage authority differs')
    need(source_manifest.get('schema') == 'Theory400SourceContext-v1' and source_manifest.get('mathematical_adjudication') == contract.get('mathematical_adjudication'), 'Published source mathematical role differs')
    context = decisions.get('source_context')
    need(type(context) is dict, 'Explicit root source context required')
    reviews = context.get('source_packets')
    need(type(reviews) is list and len(reviews) == 4 and all(type(ref) is dict and set(ref) == {'path','bytes','sha256'} for ref in reviews), 'Four exact root source packet pins required')
    need(len({ref['path'] for ref in reviews}) == 4, 'Duplicate source packet role')
    need(source_manifest.get('source_packets') == reviews, 'Published source packets differ from exact root decision')
    need(source_manifest.get('literal_source_actions') == context.get('literal_source_actions') == coverage.get('source_actions') == 46, 'Literal source action count differs')
    for ref in reviews:
        need(type(ref['path']) is str and ref['path'].startswith('campaign-code/theory400/') and '..' not in Path(ref['path']).parts and type(ref['bytes']) is int and ref['bytes'] >= 0, 'Invalid source packet path or length')
        need(pin_input(ref['path']) == ref, 'Changed root source packet pin: ' + ref['path'])
    inherited = coverage.get('root_adoption_required')
    need(type(inherited) is bool, 'Explicit inherited advisory adoption field required')
    return dict(schema='Theory400ContinuitySourceRoleQualification-v1', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0, root_publication_decisions=decision_ref, source_packets=reviews, selected=selected_ref, coverage_advisory_flag_preserved=inherited, current_root_adjudication_verified=True, qualification='The inherited root_adoption_required field records the advisory-stage request and is preserved verbatim. Current coverage root_adjudicated/adjudicated_by, exact selected role and the contract-pinned root decision supply the present authority. Source review pins come from its explicit source_context.source_packets role; no absent duplicated coverage array is inferred.', mathematical_authority_expansion=False, coverage_bytes_rewritten=False)
'''
def main():
 old=(R/(P+'finalize_continuity_v8.py')).read_text()
 obsolete="assert cv['source_action_reviews'],'Root source-action reviews must be pinned'\nfor ref in cv['source_action_reviews']:\n    assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref\n"
 assert old.count(obsolete)==1
 replacement=FUNCTION+"source_role_qualification=validate_source_review_role(read('campaign-code/theory400/root/publication-contract-v1.json'),cv,pin(input_path('selected_records')),read('theory400-source-context-manifest-v1.json'),read,pin)\nsource_role_qualification['coverage']=cp\nsource_role_qualification_ref=freeze('campaign-code/theory400/root/continuity-source-role-qualification-v1.json',source_role_qualification)\n"
 new=old.replace('import json\n','import json,re\n',1).replace(obsolete,replacement)
 anchor="draft['theory400_precise_existing_binding_residual_handoff']=pin(residual_decisions_path)"
 assert new.count(anchor)==1
 new=new.replace(anchor,"draft['complete_current_inputs']['source_role_qualification']=source_role_qualification_ref\n"+anchor)
 save('finalize_continuity_v9.py',new)
 runner=(R/(P+'run_publication_v16.py')).read_text();assert runner.count("'finalize_continuity_v8.py'")==1
 save('run_publication_v17.py',runner.replace("'finalize_continuity_v8.py'","'finalize_continuity_v9.py'"))
 ns={'Path':Path,'re':re};exec(compile(ast.parse(FUNCTION),'<source-role-fixture>','exec'),ns);fn=ns['validate_source_review_role']
 contract=read('campaign-code/theory400/root/publication-contract-v1.json');decisions=read(contract['root_publication_decisions']['path']);selected=pin('campaign-code/theory400/root/selected-records-input-v2.json')
 coverage=dict(root_adjudicated=True,automatic_promotions=0,adjudicated_by='root',current_selected=selected,source_actions=46,root_adoption_required=True)
 manifest=dict(decisions['source_context'],schema='Theory400SourceContext-v1',automatic_promotions=0,mathematical_adjudication=contract['mathematical_adjudication'])
 good=fn(contract,coverage,selected,manifest,read,pin);assert good['coverage_advisory_flag_preserved']is True
 cases=[]
 for name in ['missing-packets','stale-source-pin','decision-mismatch','stale-decision-pin','wrong-current-selected','unadmitted-coverage','duplicate-packet']:
  c=copy.deepcopy(contract);v=copy.deepcopy(coverage);m=copy.deepcopy(manifest)
  if name=='missing-packets':m.pop('source_packets')
  elif name=='stale-source-pin':
   def badpin(p):return dict(pin(p),sha256='0'*64)if p==manifest['source_packets'][0]['path']else pin(p)
  elif name=='decision-mismatch':m['source_packets']=list(reversed(m['source_packets']))
  elif name=='stale-decision-pin':c['root_publication_decisions']['sha256']='0'*64
  elif name=='wrong-current-selected':v['current_selected']=dict(selected,sha256='0'*64)
  elif name=='unadmitted-coverage':v['root_adjudicated']=False
  elif name=='duplicate-packet':m['source_packets'][1]=m['source_packets'][0]
  try:fn(c,v,selected,m,read,badpin if name=='stale-source-pin'else pin)
  except ValueError as e:cases.append(dict(name=name,status='REJECTED',reason=str(e)))
  else:raise AssertionError('Failed hostile '+name)
 # The only old-body differences outside the inserted role block are the
 # re import and the additional provenance pin in complete_current_inputs.
 undone=new.replace('import json,re\n','import json\n',1).replace(replacement,obsolete).replace("draft['complete_current_inputs']['source_role_qualification']=source_role_qualification_ref\n",'')
 assert undone==old
 for source in [new,runner]:ast.parse(source)
 report=dict(schema='Theory400SourceRoleAdapterReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,old_finalizer=pin(P+'finalize_continuity_v8.py'),old_runner=pin(P+'run_publication_v16.py'),proposed_finalizer=pin(str((D/'finalize_continuity_v9.py').relative_to(R))),proposed_runner=pin(str((D/'run_publication_v17.py').relative_to(R))),current_contract=pin('campaign-code/theory400/root/publication-contract-v1.json'),current_root_decisions=contract['root_publication_decisions'],valid_exact_current_source_role=good,hostile_controls=cases,old_body_reconstructs_exactly_after_removing_declared_edits=True,question_and_ledger_construction_code_unchanged=True,coverage_bytes_not_rewritten=True,installation_destinations=[P+'finalize_continuity_v9.py',P+'run_publication_v17.py'],remaining_validation='Root installs the two reviewed versions and reruns full in-memory all-stage plan. No successful full publication run is claimed by these focused fixtures.')
 save('source-role-adapter-review-v1.json',json.dumps(report,sort_keys=True,indent=2)+'\n')
 print('PASS exact current four-packet role +',len(cases),'hostile controls; source-only v9/v17 proposals ready')
if __name__=='__main__':main()
