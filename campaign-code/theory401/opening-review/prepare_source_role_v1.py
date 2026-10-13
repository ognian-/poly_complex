"""Advisory-only translation of the reviewed source-role adapter to Theory401."""
from pathlib import Path
from hashlib import sha256
import ast, copy, io, json, re, tokenize

R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
INPUTS={}
def need(ok,why):
    if not ok: raise ValueError(why)
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def source(p):
    INPUTS[p]=pin(p);return (R/p).read_text()
def save(name,value):
    b=value.encode() if isinstance(value,str) else (json.dumps(value,indent=2,sort_keys=True)+'\n').encode()
    p=D/name;need(not p.exists(),'Existing output: '+name);p.write_bytes(b);return pin(str(p.relative_to(R)))
def translate(s):
    mapping={399:400,400:401,401:402};tokens=[]
    for t in tokenize.generate_tokens(io.StringIO(s).readline):
        x=t.string
        if t.type==tokenize.NUMBER and x in map(str,mapping):x=str(mapping[int(x)])
        elif t.type in (tokenize.STRING,tokenize.COMMENT,tokenize.NAME):
            x=re.sub(r'(?i)(theory)(399|400|401)(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),x)
        tokens.append(t._replace(string=x))
    result=tokenize.untokenize(tokens);ast.parse(result);return result

old_base='campaign-code/theory400/publication-prep/'
stage='campaign-code/theory399-402/engineering/staging-v3/theory401/campaign-code/theory401/publication-prep/'
old_final=source(old_base+'finalize_continuity_v8.py')
old_runner=source(old_base+'run_publication_v16.py')
need(translate(old_final)==source(stage+'finalize_continuity_v8.py'),'Current staged v8 differs beyond campaign tokens')
need(translate(old_runner)==source(stage+'run_publication_v16.py'),'Current staged v16 differs beyond campaign tokens')
new_final=translate(source(old_base+'finalize_continuity_v9.py'))
new_runner=translate(source(old_base+'run_publication_v17.py'))
final_ref=save('finalize_continuity_v9.py',new_final)
runner_ref=save('run_publication_v17.py',new_runner)
need(new_runner==translate(old_runner).replace("'finalize_continuity_v8.py'","'finalize_continuity_v9.py'"),'Runner has undeclared edits')
tree=ast.parse(new_final)
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='validate_source_review_role')
namespace={'Path':Path,'re':re}
exec(compile(ast.Module(body=[fn],type_ignores=[]),'<translated-role-fixture>','exec'),namespace)
check=namespace['validate_source_review_role']
def fakepin(path):return dict(path=path,bytes=len(path),sha256=sha256(path.encode()).hexdigest())
selected=fakepin('campaign-code/theory401/root/selected-records-input-v2.json')
decision_ref=fakepin('campaign-code/theory401/root/publication-decisions-v2.json')
math=fakepin('campaign-code/theory401/root/mathematical-adjudication-v2.md')
packets=[fakepin('campaign-code/theory401/'+lane+'/source-actions-v1.json') for lane in ['analytic','geometry','integral-history','root']]
decision=dict(schema='Theory401PublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,source_context=dict(source_packets=packets,literal_source_actions=46))
contract=dict(root_adjudicated=True,automatic_promotions=0,root_publication_decisions=decision_ref,mathematical_adjudication=math)
coverage=dict(root_adjudicated=True,automatic_promotions=0,adjudicated_by='root',current_selected=selected,source_actions=46,root_adoption_required=True)
manifest=dict(schema='Theory401SourceContext-v1',automatic_promotions=0,mathematical_adjudication=math,source_packets=packets,literal_source_actions=46)
def mockread(path):need(path==decision_ref['path'],'Unknown fixture read');return decision
good=check(contract,coverage,selected,manifest,mockread,fakepin)
need(good['coverage_advisory_flag_preserved'] is True and good['coverage_bytes_rewritten'] is False,'Qualification lost provenance')
coverage_false=dict(coverage,root_adoption_required=False)
need(check(contract,coverage_false,selected,manifest,mockread,fakepin)['coverage_advisory_flag_preserved'] is False,'Already-adopted input flag changed')
controls=[]
for name in ['missing-packets','stale-source-pin','decision-mismatch','stale-decision-pin','wrong-current-selected','unadmitted-coverage','duplicate-packet','stale-campaign-role','boolean-promotion','missing-adoption-flag','wrong-source-count']:
    c,v,m=copy.deepcopy(contract),copy.deepcopy(coverage),copy.deepcopy(manifest)
    lookup=fakepin
    if name=='missing-packets':m.pop('source_packets')
    elif name=='stale-source-pin':lookup=lambda p:dict(fakepin(p),sha256='0'*64) if p==packets[0]['path'] else fakepin(p)
    elif name=='decision-mismatch':m['source_packets'].reverse()
    elif name=='stale-decision-pin':c['root_publication_decisions']['sha256']='0'*64
    elif name=='wrong-current-selected':v['current_selected']=dict(selected,sha256='0'*64)
    elif name=='unadmitted-coverage':v['root_adjudicated']=False
    elif name=='duplicate-packet':m['source_packets'][1]=m['source_packets'][0]
    elif name=='stale-campaign-role':c['root_publication_decisions']=fakepin('campaign-code/theory400/root/publication-decisions-v2.json')
    elif name=='boolean-promotion':c['automatic_promotions']=False
    elif name=='missing-adoption-flag':v.pop('root_adoption_required')
    elif name=='wrong-source-count':v['source_actions']=45
    try:check(c,v,selected,m,mockread,lookup)
    except ValueError as e:controls.append(dict(name=name,status='REJECTED',reason=str(e)))
    else:raise AssertionError('Hostile admitted: '+name)
for p,ref in INPUTS.items():need(pin(p)==ref,'Input changed during review')
report=dict(schema='Theory401SourceRoleAdapterTranslationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,inputs=list(INPUTS.values()),proposed_finalizer=final_ref,proposed_runner=runner_ref,exact_campaign_token_translation=True,staged_v8_and_v16_reconstructed_exactly=True,positive_fixtures=2,hostile_controls=controls,fixture_authority='Synthetic in-memory role/schema fixtures only; no actual Theory401 publication inputs exist yet.',coverage_bytes_not_rewritten=True,question_and_ledger_construction_unchanged_beyond_campaign_tokens=True,installation_destinations=['campaign-code/theory401/publication-prep/finalize_continuity_v9.py','campaign-code/theory401/publication-prep/run_publication_v17.py'],remaining=['Root reviews and installs additive versions','Actual current source-role input validation after research','Full publication dry run before mutation'],authority_writes_performed=False)
ref=save('source-role-adapter-review-v1.json',report)
print(json.dumps(ref));print('PASS 2 positive synthetic fixtures and 11 hostile controls; no root installation')
