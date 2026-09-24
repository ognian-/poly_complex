"""Canonical route attestations: formal type, proof memory and realization debt.

The scope of this reader is the source's advertised mathematical obligation and
its exact binding. Historical theorem/review labels are never proof authority.
"""
import ast,json,re
from collections import Counter
from theory257_adjudication import selected,install,json_data,digest
from theory257_role_kernels import require,literal_assignment
from theory257_canonical_declarations import CanonicalDeclarations,ATLAS
from theory257_wave_three_tail import declaration

GENERATORS={
'Astra-generative-correspondence-relation-atlas':'astra_generative_correspondence_relation_atlas',
'nonconjugate-multiplihedron-relation-atlas':'nonconjugate_multiplihedron_relation_atlas',
'canonical-comparison-promoted-atlas':'canonical_comparison_capstone',
'equivariant-painted-prism-relation-atlas':'equivariant_painted_prism_relation_atlas',
'equivariant-painted-prism-promoted-atlas':'equivariant_painted_prism_capstone',
'defect-correspondence-relation-atlas':'defect_correspondence_relation_atlas',
'reflected-matrix-tropical-promoted-atlas':'reflected_matrix_tropical_promoted_atlas',
'controlled-decomposition-promoted-atlas':'controlled_decomposition_promoted_atlas',
'Krasner-residual-promoted-atlas':'krasner_residual_promoted_atlas',
'cyclotomic-transfer-promoted-atlas':'cyclotomic_transfer_promoted_atlas',
'multilevel-Mackey-promoted-atlas':'multilevel_mackey_promoted_atlas',
'Natural-correspondence-promoted-atlas':'natural_correspondence_promoted_atlas',
'Toric-observer-Kan-promoted-atlas':'toric_observer_kan_promoted_atlas',
'Coefficiented-native-lift-promoted-atlas':'coefficiented_native_lift_promoted_atlas',
'Nonlinear-coefficiented-descent-promoted-atlas':'nonlinear_coefficiented_descent_promoted_atlas',
'Valuation-coset-promoted-atlas':'valuation_coset_promoted_global_relation',
'Valued-apartment-promoted-atlas':'valued_apartment_global_relation_ingestion',
'Witt-Cech-promoted-atlas':'witt_cech_global_relation_ingestion',
'Relative-strategy-promoted-atlas':'relative_strategy_global_ingestion',
'Relative-handle-promoted-atlas':'relative_handle_campaign_close',
'Relative-presentation-descent-promoted-atlas':'relative_presentation_descent_close'}
REVIEW_GENS={'NC':'natural_correspondence_independent_reconstruction','TOK':'toric_observer_kan_independent_reconstruction','CNL':'coefficiented_native_lift_independent_reconstruction','NCD':'nonlinear_coefficiented_descent_independent_reconstruction','VC':'valuation_coset_independent_reconstruction','VA':'valued_apartment_independent_reconstruction','WCS':'witt_cech_receivers_reflection'}

def public_claim(data):
    names=('authority','theorem','rank_theorem','boundary','scope','interpretation','non_claims','nonclaims','guard','guards','excluded_scope','input_policy','review_policy','reopening_condition','obstruction','claim','conclusion')
    return {k:data[k] for k in names if k in data}

def exact_declaration(s,path,name):
    data=s.data(path);src=data.get('Lean_source',data.get('module'));require(isinstance(src,str) and src.endswith('.lean'),'no native Lean module');text=s.text(src);m=re.search(r'^(?:theorem|lemma)\s+'+re.escape(name)+r'\b.*?(?=\n(?:theorem|lemma|def|inductive|structure|end)\b|\Z)',text,re.M|re.S);require(m is not None,'formal declaration absent');return m.group(),s.ref(src,line=text[:m.start()].count('\n')+1)

class CanonicalRouteScopes:
    def __init__(self):self.c=CanonicalDeclarations();self.s=self.c.s;self.source_grammar={}
    def matches(self,row):return row['stratum']=='canonical-base' and row['collection']=='proof_routes' and not row['record_id'].startswith(('RWO-','RWT-','RW3-','SBG-','EAG-'))
    def named_grammar(self,origin,p,name):
        data=self.s.data(origin);path=data.get('grammar')
        if path is None:
            candidates=[origin.replace('atlas','grammar')]
            path=next((x for x in candidates if self.s.path(x).is_file()),None)
        if path is None:return [],[]
        rules=self.s.data(path)['productions'];found=[r for r in rules if r.get('name')==name or r.get('output_sort')==name]
        return found,[self.s.ref(path)]
    def work_titles(self,works):
        out=[];refs=[]
        for w in works:
            path=f'work-{w}.md';txt=self.s.text(path);m=re.search(r'^#\s+Work\s+'+str(w)+r'\b[^\n]*',txt,re.M);require(m is not None,'work title identity differs');out.append({'work':w,'title':m.group()});refs.append(self.s.ref(path,line=txt[:m.start()].count('\n')+1))
        return out,refs
    def adjudicate(self,row):
        out={'record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'record_role_verified':False,'mathematical_claim_verified':False,'automatic_promotions':0}
        try:
            require(self.matches(row),'outside canonical scope');p,ref=self.s.selected_occurrence(row);refs=self.c.ancestry(ATLAS,'proof_routes',p);origin=refs[-1]['path'];key=origin.removeprefix('evidence/').removesuffix('-v1.json');require(key in GENERATORS,'unreviewed native factory');src='apoly/'+GENERATORS[key]+'.py';self.s.raw(src);refs.append(self.s.ref(src));prefix=p['id'].split('-')[0];role=p['role'];path=p.get('evidence');data=self.s.data(path) if path else {};claim={'source_route_role':role};debt=['Historical authority is attributed, not independently established by this route review.','A named theorem or successful review is not an instantiated constructor; all actual coinputs, coefficient/domain, branch, variance and native-realization guards remain necessary.'];math=False
            if path:refs.append(self.s.ref(path));claim['source_scope']=public_claim(data)
            if '-LEAN-' in p['id'] or role=='formal-theorem':
                name=p.get('theorem',p.get('witness'));require(name in data['theorem_names'],'formal theorem not in native list');stmt,lr=exact_declaration(self.s,path,name);refs.append(lr);claim.update(declaration=stmt,operative_scope='address of exactly this Lean statement; no interpretation of its name as geometry');kind='canonical-exact-formal-statement-address'
            elif role=='receipt':
                gp=self.s.data(origin)['grammar'];rules=[r for r in self.s.data(gp)['productions'] if r['id']==p['witness']];require(len(rules)==1,'ambiguous receipt production');r=rules[0];require(r['evidence']==path and r['work'] in p['works'],'receipt evidence/work mismatch');claim.update(production=r,operative_scope='archived production and its ordered guard obligations, not an executable proof');refs.append(self.s.ref(gp));kind='canonical-production-receipt'
            elif p['id'].startswith('RPD-SEARCH-'):
                from relative_composition_grammar import INITIAL,apply,state_dict
                i=int(p['id'].rsplit('-',1)[1]);r=data['attempts'][i];require(p['route']==r['route'] and p['endpoint_or_failure']==r.get('endpoint',r.get('first_failure')),'composition projection differs');state=INITIAL;failure=None
                for j,op in enumerate(r['route']):
                    target=apply(op,state)
                    if target is None:failure={'index':j,'operation':op,'source_state':state_dict(state)};break
                    state=target
                expected={'endpoint':state_dict(state)} if failure is None else {'first_failure':failure};require(all(digest(r[k])==digest(v) for k,v in expected.items()),'actual typed execution differs');claim.update(native_attempt=r,operative_scope='exact finite execution of five symbolic state transitions; sidecar forgetting moves data to a residual ledger and does not recover absolute topology or occurrence addresses');refs.extend(self.s.ref('apoly/'+x+'.py') for x in ('relative_composition_grammar','relative_higher_composition_search'));kind='canonical-five-state-typed-search-history'
            elif prefix in ('RH','RPD') and (' evidence path' in role or role=='reusable typed operation'):
                titles,more=self.work_titles(p['works']);refs+=more;claim['work_addresses']=titles
                if role=='reusable typed operation':
                    name=p['id'].split('-OP-',1)[1];rules,rr=self.named_grammar(origin,p,name);require(bool(rules),'operation signature absent');require(any(r['evidence']==path for r in rules),'operation evidence differs');claim['requested_operations']=rules;refs+=rr;scope='guarded operation signature whose actual map and coinput witnesses must be supplied'
                else:
                    require(len(p['works'])==1 and p['id']==prefix+'-W'+str(p['works'][0]),'work-route identity');w=p['works'][0];require(str(w) in data.get('identifier',''),'work/evidence identifier mismatch');scope='single-work evidence address carrying the displayed native claim and boundary; publication status does not certify its theorem'
                claim['operative_scope']=scope;kind='canonical-work-or-operation-registration'
            elif role in ('independent-review','nonpromotion','score-free-adjudication','boundary') and prefix in REVIEW_GENS:
                if prefix in ('NC','TOK'):
                    r=p['witness'];require(r in data['adjudications'] and r['disposition']==p['status'],'adjudication row mismatch')
                else:
                    q=p.get('query') or (p['witness']['query']['id'] if isinstance(p.get('witness'),dict) else p['witness']);require(data['query_dispositions'][q]==p['status'],'query disposition differs');r={'query':q,'disposition':p['status']}
                    if prefix=='CNL' and isinstance(p.get('witness'),dict):r=p['witness'];qp='evidence/Coefficiented-native-lift-prospective-queries-v1.json';require(r['query'] in self.s.data(qp)['queries'],'query input contract differs');refs.append(self.s.ref(qp))
                claim.update(native_review=r,operative_scope='source review of the named query/receiver, retaining scope stops and negative results; native mathematical result is attributed, not replayed');kind='canonical-query-review-history';refs.append(self.s.ref('apoly/'+REVIEW_GENS[prefix]+'.py'))
            elif ('PROMOTION-' in p['id'] or role=='new-theorem'):
                name=p.get('theorem',p.get('witness'));rules,rr=self.named_grammar(origin,p,name);require(bool(rules),'named source theorem has no declared operation');refs+=rr;claim.update(named_theorem=name,declared_operations=rules,operative_scope='registration of a named source theorem as a guarded interface, not proof that a receiver satisfies its premises');kind='canonical-named-theorem-obligation'
                if prefix in REVIEW_GENS:
                    rp='evidence/'+{'CNL':'Coefficiented-native-lift','NCD':'Nonlinear-coefficiented-descent','VC':'Valuation-coset','VA':'Valued-apartment','WCS':'Witt-Cech'}[prefix]+'-independent-reconstruction-v1.json';rev=self.s.data(rp);matches=[r for r in rev['promotions'] if r==name or isinstance(r,dict) and r.get('name')==name];require(len(matches)==1,'promotion binding differs');claim['native_promotion']=matches[0];refs.extend([self.s.ref(rp),self.s.ref('apoly/'+REVIEW_GENS[prefix]+'.py')])
            elif role in ('explicit-false-upgrade','false-upgrade'):
                field='rejections' if prefix=='VC' else 'rejected_upgrades';require(p['claim'] in data[field],'negative claim not in source');kind='canonical-explicit-cast-rejection';claim.update(rejected_cast=p['claim'],operative_scope='named forbidden inference: a weaker observer or coefficient/branch restriction cannot establish the advertised stronger claim');debt+=['This retains the exact source rejection, not an estimated error rate or a proof of every nearby negative statement.'];refs.append(self.s.ref('apoly/'+REVIEW_GENS[prefix]+'.py'))
            elif prefix=='NCD':
                rp='evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json';rev=self.s.data(rp);refs.extend([self.s.ref(rp),self.s.ref('apoly/nonlinear_coefficiented_descent_independent_reconstruction.py')]);i=int(p['id'].rsplit('-',1)[1])
                if role=='native-gauge-orbit':
                    r=rev['R1_MC_gauge'];require(p['cells']==r['orbits'][i-1],'MC orbit address differs');x,y=p['cells'][0];orb=sorted({((u*x)%5,(pow(u,-1,5)*y)%5) for u in (1,2,3,4)});require(orb==list(map(tuple,p['cells'])) and all(a*b%5==0 for a,b in orb),'finite gauge action differs');math=True;claim.update(finite_orbit=p['cells'],operative_scope='the displayed F5 unit orbit on xy=0, not a general Maurer–Cartan moduli equivalence');kind='canonical-finite-gauge-orbit'
                elif role=='quadratic-resolution-level':
                    require(rev['R2_Work2_filtration']['sizes'][i]==p['coordinate_count'],'resolution level index differs');claim.update(filtration=rev['R2_Work2_filtration'],operative_scope='possible quadratic coordinate envelope from grouping fourteen formal UX generators; no native Work2 bracket is supplied');kind='canonical-possible-envelope-memory'
                else:
                    require(role=='homotopy-difference-entry' and 1<=i<=rev['R5_proof_cocycle']['nonzero_entries'],'proof-memory index differs');claim.update(native_cocycle_summary=rev['R5_proof_cocycle'],operative_scope='ordinal memory of a nonzero entry in a difference of two selected contraction homotopies; endpoint agreement does not erase this proof fibre');kind='canonical-homotopy-difference-memory'
            elif prefix=='TOK' and role=='taylor-proof-cell':
                mask=p['witness']['generator_subset_mask'];r=data['cleanroom_witnesses']['Taylor'];require(1<=mask<2**len(r['nonedges']) and int(p['id'].rsplit('-',1)[1])==mask,'Taylor subset address differs');claim.update(generator_nonfaces=r['nonedges'],chosen_generator_slots=[i for i in range(len(r['nonedges'])) if mask>>i&1],operative_scope='basis-cell address of the unreduced five-generator Taylor resolution; nonminimal cells are retained, not asserted absent after cancellation');kind='canonical-taylor-basis-address';refs.append(self.s.ref('apoly/toric_observer_kan_independent_reconstruction.py'))
            elif prefix=='CNL':
                w=p['witness']
                if role=='unit-cancellation':
                    require(w in data['cancellation_trace'] and w['pivot'] in (-1,1) and set(w['low'])<set(w['high']) and len(w['high'])==len(w['low'])+1,'unit face cancellation differs');scope='registered invertible incidence pivot in the chosen contraction history; requires the recorded ordered complex and matching, not arbitrary deletion';r=w
                elif role=='alternate-matching':require(w in data['Morse_comparison']['second_matching'],'alternate matching binding');scope='alternate matched face pair retained as proof-choice data; matching choice is not canonical';r=w
                elif role=='work2-obstruction':require(w['basis'] in data['basis'],'Work2 basis absent');scope='named generator of the native obstruction complex; a basis coordinate is not a filler';r=w
                elif role=='work2-repair-profile':require(w in data['partial_repair_profile'],'repair profile absent');scope='dimension/count profile of partial linear repairs, not construction of missing geometric Work2 cells';r=w
                else:raise ValueError('unreviewed CNL proof memory')
                claim.update(native_witness=r,operative_scope=scope);kind='canonical-addressed-proof-memory'
            elif prefix=='RS' and role=='native-disposition':
                hits=[r for r in data['routes'] if p['id']=='RS-REVEAL-'+r['id']];require(len(hits)==1,'reveal ID differs');r=hits[0];require(p['question']==r['question'] and p['witness']==r['witness'] and p['status']==r['verdict'],'reveal projection differs');claim.update(native_reveal=r,operative_scope='specific revealed witness or counterexample for this frozen question; not a global completeness result');kind='canonical-native-reveal-history'
            else:
                # The older factories explicitly catalogue whole named work blocks.
                # A checked title is an archival address, never the work's proof.
                require(bool(p.get('works')),'unreviewed route without source works');titles,more=self.work_titles(p['works']);refs+=more;claim.update(work_addresses=titles,operative_scope='native factory registration of a named multi-work derivation/review block; advertised theorem strength remains source attribution');kind='canonical-addressed-derivation-block'
                if 'HELDOUT' in p['id'] or 'ATTACK' in p['id'] or 'BRIDGE' in p['id'] or p['id'].startswith(('RMT-SEARCH-','CDR-SECOND-')):
                    # Read the actual source input declarations, not filename-derived authority.
                    tree=ast.parse(self.s.text(src));inputs=[]
                    for node in ast.walk(tree):
                        if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value.startswith('evidence/') and node.value.endswith('.json') and self.s.path(node.value).is_file():inputs.append(node.value)
                    matches=[]
                    needles=[str(p.get(k,'')) for k in ('role','prediction','reason','scope') if p.get(k)]
                    for ip in sorted(set(inputs)):
                        if ip==origin or ip.endswith('atlas-v1.json') or ip.endswith('grammar-v1.json'):continue
                        d=self.s.data(ip)
                        def walk(v,loc=''):
                            if isinstance(v,dict):
                                if p['role'] in (v.get('id'),v.get('query'),v.get('claim'),v.get('case'),v.get('attack'),v.get('request')):matches.append({'source':ip,'pointer':loc,'row':v})
                                for k,w in v.items():walk(w,loc+'/'+str(k))
                            elif isinstance(v,list):
                                for j,w in enumerate(v):walk(w,loc+'/'+str(j))
                        walk(d)
                    require(bool(matches),'native control/review row not located');require(any(all(k not in p or r['row'].get(k)==p[k] for k in ('prediction','reason','scope')) for r in matches),'control/review projection differs');claim['native_contexts']=matches
                    refs.extend(self.s.ref(m['source'],json_pointer=m['pointer']) for m in matches)
            out.update(source_ref=ref,support_sources=refs,record_role_verified=True,review_complete=True,mathematical_claim_verified=math,kernel_id=kind,retained_claim=claim,retained_debt=debt,disposition='reviewed-finite-orbit' if math else 'reviewed-native-role-and-operative-obligation')
        except (ValueError,KeyError,IndexError,TypeError,FileNotFoundError) as e:out['unsupported_reason']=str(e)
        return out

def main():
    k=CanonicalRouteScopes();k.s.raw('apoly/theory257_canonical_route_scopes.py');ids=set(k.s.data('adjudication/theory257/incidence-tail-allocation-v1.json')['record_ids']);rows=[r for r in selected() if r['record_id'] in ids and k.matches(r)];out=[k.adjudicate(r) for r in rows];require(all(k.s.verify_unchanged().values()),'source changed');packet={'schema':'Theory257CanonicalRouteScopes-v2','records':out,'source_pins':k.s.pins,'automatic_promotions':0};install('adjudication/theory257/canonical-route-scopes-v2.json',json_data(packet));print(json.dumps({'records':len(out),'supported':sum(x['record_role_verified'] for x in out),'counts':dict(Counter(x.get('kernel_id','unsupported') for x in out)),'unsupported':[(x['record_id'],x.get('unsupported_reason')) for x in out if not x['record_role_verified']]}))

if __name__=='__main__':main()
