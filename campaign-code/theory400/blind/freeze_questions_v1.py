from pathlib import Path
import hashlib,json,subprocess,datetime
root=Path(__file__).resolve().parents[3]
out=Path(__file__).resolve().parent

def pin(p):
 b=(root/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
clients={
'classical-hodge':{
'question':'Does the current atlas expose a coefficient-correct cycle-class passage on the named complex projective receiver, and if so does its cycle family span the entire requested rational Hodge space and commute with filtered comparison?',
'proposal':'Retrieve cycle-class, rational algebraic-cycle family and filtered-period records; test candidate receiver, coefficients, family quantifier and variance against the three original discharge statements.',
'query':'rational cycle class Chow filtered period algebraic cycle family',
'hostile_trigger':'Reject passage from a finite-field or numerical cycle witness to a characteristic-zero Chow class without a named comparison; reject C-linear spanning substituted for Q-cycle production.'},
'categorical-kahler':{
'question':'Can a response construction supply off-diagonal components, a geometric arrow and a nonlinear moment correspondence naturally on one fixed categorical carrier?',
'proposal':'Retrieve off-diagonal response, geometric morphism, same-object comparison and nonlinear moment results; require an actual common carrier and full naturality data before any execution trigger.',
'query':'off diagonal response geometric morphism same object nonlinear moment',
'hostile_trigger':'Compare typed carrier, response order and arrow variance; reject an auxiliary carrier or finite jet promoted to a nonlinear natural identity.'},
'discrete-lie':{
'question':'Do available action-compatible comparisons produce a measurable boundary or global building morphism with the original incidence, action and rigidity hypotheses?',
'proposal':'Retrieve equivariant chain, boundary, apartment and rigidity records; trace literal source action and overlap obligations before considering a deeper probe.',
'query':'equivariant chain measurable boundary apartment globalization rigidity',
'hostile_trigger':'Reject a finite or changed action receiver as a global building map; check stabilizers, all registered actions and measurable descent remain explicit.'},
'condensed-perfectoid':{
'question':'Can finite-free comparison be transported through the named solid coefficients and completed tensor/limit exchange to an effective section on the specified perfectoid tower?',
'proposal':'Retrieve finite-free, solid base-change, tensor-limit and perfectoid descent records; require actual topological completeness and uniform tower data.',
'query':'finite free comparison solid base change tensor limit perfectoid descent',
'hostile_trigger':'Reject finite-stage or ordinary tensor identities substituted for completed exchange; require uniformity and effective gluing on the original site.'}}
config=json.loads((root/'search-current.json').read_text())
inputs=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','benchmark-clients/manifest-v31.json']
for name,row in clients.items():
 p=f'benchmark-clients/{name}-v31.json';s=json.loads((root/p).read_text());inputs.append(p)
 row.update(client_id=name,specification=pin(p),original_hard_obligations=s['hard_obligations'],guards=s['type_guards'],initial_interfaces=s['initial_interfaces'],normalized_residuals=s['normalized_residuals'])
for key in ['current_written_atlas','current_written_grammar']:
 inputs.append(config[key]['path'])
inputs += [config['data']['atlas'],config['data']['grammar'],config['reviewed_frontier']['manifest']['path'],config['entrypoint']]
freeze={'schema':'Theory400BlindQuestionFreeze-v1','campaign':400,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'repository_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),'authority':'fresh blind sentinel advisory; no theorem promotion','automatic_promotions':0,'blind_boundary':{'read_before_freeze':['AGENTS.md','benchmark-halo-protocol.md','maintained search-current.json','maintained search-manual.md','benchmark-client v31 specifications; structural file name discovery only'],'not_read':['Theory399 synthesis','planning/after-theory399 scope','prior blind outcomes','literature or source mirror'],'qualification':'Allowed maintained operational manual contains current result summaries; questions are constructed from stable client discharge statements, with no successor frontier document opened.'},'bounds':{'reviewed_queries_per_client':1,'reviewed_limit':4,'per_query_wall_seconds':40,'native_route_info_seconds':40,'native_interface_validation_seconds':40,'deep_execution':'only if a literal typed producer and original receiver can be identified; no automatic deep attacks'},'baseline_pins':[pin(p) for p in dict.fromkeys(inputs)],'clients':list(clients.values()),'nonclaims':['No search result, timeout or absence of a returned candidate establishes mathematical absence.','Native composition, separately callable checkers and scoped written results stay distinct.','All fifteen original gates require named discharge certificates and root adjudication.']}
p=out/'question-freeze-v1.json';assert not p.exists();p.write_text(json.dumps(freeze,indent=2)+'\n');print(json.dumps(pin(str(p.relative_to(root))),indent=2))
