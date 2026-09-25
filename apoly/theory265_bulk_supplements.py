"""Eighth-frame source-only exception interpretations; no admission authority."""
import argparse
import ast
import gzip
import json
import re
from collections import Counter
import theory265_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory259_bulk_tail import ThirdTail
from theory261_bulk_tail import FifthTail

SCOPES = dict(line.split('|',1) for line in '''
ATLAS:T127:lean:013|Exactly the rational identity (2t)^2-(-t-1)^2=3t^2-2t-1; not an analytic Hessian theorem. No Lean build replay.
CLI-OBSERVERS|Works1669-1673 dependent observer comparison; does not identify arbitrary Coxeter realizations.
CNL-GRADIENT-PROOF-PATH-00010|Chosen C5 gradient path [1,2,4] to [1,4] to [0,1,4] to [0,1], sign+1 and monomial[0,1,0,0,1]; not canonical contraction data.
ECF-AINF|Polygon/relative-fold comparison only through arity three, not all-arity A-infinity coherence.
ECF-STRIP|Exact-graph strip correspondence retains exactness, compactness and analytic source guards; not arbitrary Floer comparison.
P10482|Historical Work8904 receipt signature with git-qualified evidence; retain literal binding and withhold until exact git/local provenance correspondence is adjudicated.
P13731|Two actual Factorization coinputs are required for the finite comparison nerve; output sort is not a supplied generic executor.
P13740|FacetSupport and K7Incidence coinputs define the finite support-Laplacian signature; spectral labels do not reconstruct arbitrary relation geometry.
P13745|TypedComplex and RankAxes remain ordered actual coinputs; rank tracking is not carrier identification or a supplied executor.
P44310|Research recipe for ordinary fibre ideal versus exceptional ideal and nilpotent comparison; named local weighted-blowdown chart only, executor null, no target theorem transport.
P6229|Descent(LocalData,Cocycle) requires pair-overlap and triple-cocycle; a signature/witness string is not a constructed global descent object.
P6236|Materialize(VirtualFamily,DemandRegion) is finite-demand only, not a finite global realization of an infinite virtual family.
P6882|FarguesScholze route has arity4 but three input sorts; preserve malformed nonexecuting archive and native BunG/L-parameter debt, no spectral-action producer.
RPD-HELDOUT-H4-forget-last|Historical frozen native-positive verdict: forgetting is not inversion. No fresh heldout prediction or general inverse supplied.
SEG-METRIC-MOMENT|Works1627-1633 typed metric/moment visibility; not equality of metric and moment receivers.
T166-ALT-003|Integral Young kernel and equal Betti vector remain different addressed carriers; this is an alternative comparison.
T166-ALT-004|Three-cover and equal barbell homology remain different addressed carriers, not equal presentations.
T166-OPEN-010|Factor observer separation does not establish prime distribution; analytic continuation and cancellation remain missing.
T166-OPEN-011|Virtual arithmetic core does not produce polynomial-bit factor recovery; the algorithmic horn remains open.
T166-RESULT-011|Finite two-node variation to rank-two residue packet is guarded comparison; global regulator remains absent.
T239-HALO-02|Historical global-cycle-span obstruction sharpening; an effective codimension-two cycle, proper correspondence or new Hodge-locus mechanism beyond literal planes is still required.
T239-MACRO-01|Bounded successful-client anti-unification stays a proposal without registration; retained instance routes are not a generic cycle constructor.
T244-SUCCESSOR-05|Open request for PGL-sliced covariant third IVHS jet with Gauss-Manin connection; no producer supplied.
ac-h9|Native grove deletion-contraction boundary with one actual edge; closed label remains guarded by grove admissibility.
ecfH14|Ordered edges45..52 publication cell at Work1401; independent-reconstruction label is historical, not a fresh reconstruction of analytic Floer theory.
gpiPH01|One-port to tree-of-groves interpolation on its ordered three-edge boundary; all-ranks refers to native grove receiver.
gpiPH02|Direct/staged boundary-forest endpoint closure retains histories; equal endpoint is not equal factorization history.
kcn-h16|Narrow A2 geometric surgery remains open on its two-edge boundary; no surgery filler.
kcn-h2|Presentation Bianchi comparison is closed-bounded on the named boundary, not arbitrary all-order Kähler coherence.
rjpH01|Marked-grove response theorem in native all-orders grove receiver; not categorical Kähler realization.
sorH06|Finite-cardinality determinant cospan with three ordered edges; coefficient and receiver guards remain.
t140-h-metric-nearby|Metric unipotent separator is a negative result, not a metric-to-nearby-cycle bridge.
t141-h-reflect-03|Four-edge Chow-descent-current frontier-coherence cycle is registered but unfilled; no Chow descent theorem.
t143-h-cycle-T143-RC-1|Composite-branch-polynomial cycle is a residual-labelled open composite, not a factorization theorem.
t155-pairwise-only|Native three-axis hostile: pairwise repair does not supply cube coherence.
t158-h-kahler|Heuristic-only rankless Kähler interaction horn on flat/confinement/response inputs; no filler inferred.
t168-nerve-cube-hodge-f0-0|Exact finite quotient/extension cube face with four ordered arrows; no arbitrary geometric naturality theorem.
t168-nerve-cube-hodge-f1-1|Second exact finite quotient/extension cube face retains its actual ordered arrows and finite receiver.
t168-nerve-cube-search-f0-1|Three deterministic paid observations commute in the finite search receiver; no proof transfer from observation metadata.
t184-cell-15|Historical positive/hostile counterfactual pair7: same ranking, opposite check; not a fresh hostile experiment.
t249-e-bridge-t248-client-relative-t249-client-hodge|Typed inheritance from selected relative Hodge client is not identification; graph, flat-class, rational, branch and native-realization guards remain.
t249-e-bridge-t248-client-semistable-t249-client-boundary|Curve-factor semistability/elliptic limit inheritance is not fourfold exceptional Chow or filtered-period comparison.
'''.strip().splitlines())
RECEIPTS = dict(line.split('|',1) for line in '''
9509|All38 historical Theory165 endpoint cycles rejoined to native evidence; not new endpoint calculations.
9514|Closed/native exact-line classification excludes guarded, frontier or separating edges; orientation line is not canonical generator.
9517|Separator withholding distinguishes incompatibility from semantic relation despite endpoint cancellation.
9524|Repeated Theory141/Theory142 labels keep different carriers addressed.
9532|Transitive augmentation over Fp splits iff p does not divide orbit size; coefficient guard essential.
9543|Historical orbit-difference Betti census over F2,F3,F5,F7 only.
9545|Odd-prime top product-sign persists even when lower extensions do not split.
9547|Multiplicity-two integral order-two extension fails to split in characteristic2; kernel H1 rank1 remains distinct.
9552|Rational Young free integral kernel determines determinant homology; extension classes govern integral splitting.
9553|Named seven-vertex/eight-edge barbell has two cycles and contractible bridge.
9561|Globally oriented cellular boundary restricts to cover intersections with totalization sign.
9563|Finite Cech Betti vector1,2,0 recovers the named barbell, not arbitrary covers.
9564|Each cell's cover simplex supplies augmented Cech exactness under the stated finite cover hypotheses.
9574|Two branch differences are independent degree-zero residue symbols in finite comparison; not a global regulator.
9589|A2 Hecke length-three braid checked in every tested finite building; not an unbounded building proof from a test count.
9600|Binary positive-basis labels avoid the preceding state list; no efficient factor algorithm.
9611|Historical masked two-anchor/three-client V3 receipt, not fresh prediction or independent training examples.
9613|Archived Lean shadow for arithmetic/modular/Cech/cone/projective/KMS scope, not full geometric proof or fresh build.
9615|Historical provenance ledger receipt/commit claim; no full old git-chain replay.
9616|Historical validation synthesis appended by final_ledger; archive receipt is not theorem.
'''.strip().splitlines())
SCOPES.update({'T166-RECEIPT-'+k:v+' Receipt is not theorem; no native experiment replay.' for k,v in RECEIPTS.items()})

class Reader(FifthTail):
    def __init__(self,rows):
        super().__init__(rows);self.third=ThirdTail(rows)

    def bound(self,row):
        rid=row['record_id']
        if rid.startswith(('CNL-GRADIENT-','sorH','kcn-h','ac-h')):
            result=self.third.adjudicate(row);result['retained_claim']['operative_scope']=SCOPES[rid];return result
        if rid.startswith(('t168-nerve-cube-','RPD-HELDOUT-')):
            result=super().adjudicate(row);result['retained_claim']['operative_scope']=SCOPES[rid];return result
        p,occ=self.s.selected_occurrence(row);refs=[occ];operand=None;extra={}
        literals={'CLI-OBSERVERS':'coxeter_lyapunov_incidence_promoted_atlas','ECF-AINF':'exact_cotangent_relation_atlas','ECF-STRIP':'exact_cotangent_relation_atlas','SEG-METRIC-MOMENT':'stratified_extension_promoted_atlas','ecfH14':'exact_cotangent_floer_capstone','gpiPH01':'grove_plucker_information_theorem','gpiPH02':'grove_plucker_information_theorem','rjpH01':'response_jet_forest_feedback','t140-h-metric-nearby':'theory140_integration'}
        if rid in literals:
            path='apoly/'+literals[rid]+'.py';refs.append(self.exact_dict(path,p))
            for w in p.get('works',[]):
                wp=f'work-{w}.md';require(re.search(rf'^#\s*Work\s+{w}\b',self.s.text(wp),re.M),'Work header mismatch');refs.append(self.s.ref(wp))
        elif rid=='ATLAS:T127:lean:013':
            source='evidence/Theory127-formal-hostile-assurance-v1.json';path='apoly/theory127_integration.py';name=self.data(source)['formal_statements'][13]
            require(name=='eml_hessian_determinant','formal slot changed');refs += [self.s.ref(source,json_pointer='/formal_statements/13'),self.exact_dict(path,p,self.env(path,index=13,name=name))]
            lean='env-lean/EnvLean/Theory127Core.lean';statement='theorem eml_hessian_determinant (t : ℚ) :\n    (2*t)*(2*t) - (-t-1)*(-t-1) = 3*t^2 - 2*t - 1 := by ring'
            require(statement in self.s.text(lean),'actual statement differs');refs.append(self.s.ref(lean,line=26,exact_text=statement));operand=statement
        elif rid=='P10482':
            self.s.text('work-8904.md');self.s.text(p['evidence'])
            raise ValueError('Literal evidence is git-qualified while Work8904 links a local path; exact equivalence not established in this bounded role. Do not strip git qualification.')
        elif rid.startswith('P137'):
            path='apoly/theory173_publication.py';fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=='grammar_schema_rows');table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            operand=next(r for r in table if 'T173'+r[0]==p['name']);name,inputs,output,status=operand;guards=literal_assignment(self.tree(path),'guards','grammar_rows')
            env=self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,__receipt_resolver__=lambda w:'evidence/Theory173-combined-integration-synthesis-v1.json' if w==10776 else None)
            refs += [self.exact_dict(path,p,env,omit_id=True),self.s.ref(p['evidence'])]
        elif rid in {'P6229','P6236'}:
            source='theory149-interaction-calculus-panel.json';path='apoly/theory149_atlas.py';native='apoly/typed_interactions.py';operand,ref=self.row_at(source,'rules',lambda r:r['name']==p['title'])
            calls=[n for n in ast.walk(self.tree(native)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='rule' and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==p['title']]
            require(len(calls)==1,'native signature ambiguous');args=[ast.literal_eval(x) for x in calls[0].args];require(list(args[1])==p['input_sorts'] and args[2]==p['output_sort'],'native signature differs')
            refs += [ref,self.s.ref(native,line=calls[0].lineno),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
        elif rid=='P6882':
            source='theory152-interactions-panel.json';path='apoly/theory152_atlas.py';data=self.data(source);operand=next(r for r in data['strict']+data['relaxed'] if 'T152Route'+r['name']==p['name'])
            require(p['arity']==4 and len(p['input_sorts'])==3 and p['semantic_executable'] is False,'arity defect changed');refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)];extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
        elif rid=='P44310':
            source='theory251-techniques-v2.json';path='apoly/theory251_publication.py';operand,ref=self.row_at(source,'contracts',lambda r:r['id']==p['contract_id'])
            expected={'name':'Theory251Technique['+operand['id']+']','id':rid,'contract_id':operand['id'],'family':operand['family'],'capability':operand['capability'],'arity':len(operand['roles']),'input_sorts':['Role['+spec['category']+']' for spec in operand['roles'].values()],'output_sort':'GuardedResearchQuestion','role_bindings':operand['roles'],'relations':operand['relations'],'guards':self.env(path)['GUARDS']+operand['required_guards'],'lane':'theory251-reviewed-technique-contract','status':'post-probe-source-reviewed-proposal-only','semantic_executable':False,'executor':None,'executor_scope':'no target theorem transport; named exact instance is evidence only','move':operand['move'],'preserves':operand['preserves'],'forgets':operand['forgets'],'expansion':operand['expansion'],'source':operand['source'],'evidence':source,'residual':operand['move']['comparison_debt']}
            require(expected==p,'full research-recipe projection differs');refs += [ref,self.s.ref(path,line=98,end_line=114),self.s.ref(operand['source']['path'],anchor=operand['source']['anchor'])]
        elif rid.startswith('T166-'):
            source='theory166-proof-ledger.json';path='apoly/theory166_publication.py';hits=[(i,r) for i,r in enumerate(self.data(source)['routes']) if r['id']==rid]
            if hits: i,operand=hits[0];refs.append(self.s.ref(source,json_pointer=f'/routes/{i}'))
            else:
                require(rid.startswith('T166-RECEIPT-'),'ledger route absent');w=int(rid.rsplit('-',1)[1]);operand={'id':rid,'kind':'receipt','route':[f'Work{w}',p['evidence']],'status':'evidence-backed','authority':'machine receipt','residual':'receipt is not theorem','evidence':p['evidence']};refs.append(self.s.ref(path,line=46,end_line=54))
            refs.append(self.exact_dict(path,p,self.env(path,route=operand)))
            receipt=self.data(p['evidence']);refs.append(self.s.ref(p['evidence']))
            if rid.startswith('T166-RECEIPT-'):
                w=int(rid.rsplit('-',1)[1]);wp=f'work-{w}.md';text=self.s.text(wp);match=re.search(r'\((evidence/[^)]+\.json)\)',text);require(match and match.group(1)==p['evidence'],'receipt Work binding differs');copy=dict(receipt);sha=copy.get('archive_digest');copy['archive_digest']='';require(receipt['work']==w and receipt['failures']==0 and sha==digest(copy),'receipt digest failed');refs += [self.s.ref(wp),self.s.ref('apoly/theory166_validation.py',line=48,end_line=55)]
                if isinstance(receipt.get('document'),str):self.s.text(receipt['document']);refs.append(self.s.ref(receipt['document']))
        elif rid=='T239-HALO-02':
            source='theory239-halo.json';operand=self.data(source)['clients'][0]['obligations'][1];expected={'id':rid,'role':'benchmark-halo','status':operand['conditioned_status'],'evidence':source,'route':[operand['id']],'authority':'manual-advisory','residual':[operand['remaining']]};require(expected==p,'halo source differs');refs += [self.s.ref(source,json_pointer='/clients/0/obligations/1'),self.s.ref('apoly/theory239_publication.py')]
        elif rid=='T239-MACRO-01':
            source='theory239-adjudication.json';decision=self.data(source)['macro_adjudications'][0];operand,ref=self.row_at('theory239-search.json','macro_rule_candidates',lambda r:r['id']==decision['macro_id']);expected={'id':rid,'role':'Hodge-macro-proposal-adjudication','status':decision['manual_decision'],'evidence':source,'route':[decision['macro_id']]+[f"{r['first']}->{r['second']}" for r in operand['instances']],'authority':'proposal','residual':['bounded support only','automatic registration false']};require(expected==p,'macro source differs');refs += [self.s.ref(source,json_pointer='/macro_adjudications/0'),ref,self.s.ref('apoly/theory239_publication.py',line=562)]
        elif rid=='T244-SUCCESSOR-05':
            source='theory244-synthesis.json';path='apoly/theory244_publication.py';operand=self.data(source)['successor_frontier'][4];refs += [self.s.ref(source,json_pointer='/successor_frontier/4'),self.exact_dict(path,p,self.env(path,i=5,text=operand,item=operand,rid=rid))]
        elif rid=='t141-h-reflect-03':
            source='theory141-reflection-panel.json';path='apoly/theory141_integration.py';operand=self.data(source)['cells'][3];native='apoly/theory141_reflection.py';edges=self.env(native)['EDGE_DATA'];pair_to_edge={frozenset((s,t)):f't141-e-rel-{i:02d}' for i,(s,t,_,_) in enumerate(edges)}
            expected={'id':rid,'name':operand['name'],'rank':len(operand['cycle']),'status':operand['status'],'incidence':[pair_to_edge[frozenset((a,b))] for a,b in zip(operand['cycle'],operand['cycle'][1:]+operand['cycle'][:1])]};require(expected==p,'full reflection boundary projection differs');refs += [self.s.ref(source,json_pointer='/cells/3'),self.s.ref(native,anchor='EDGE_DATA'),self.s.ref(path,line=135,end_line=136)]
        elif rid=='t143-h-cycle-T143-RC-1':
            source='theory143-cycle-search-panel.json';path='apoly/theory143_atlas.py';operand,ref=self.row_at(source,'residual_basis',lambda r:r['id']=='T143-RC-1');refs += [ref,self.exact_dict(path,p,self.env(path,row=operand))]
        elif rid=='t155-pairwise-only':refs += [self.exact_dict('apoly/theory155_search.py',{**p,'collection':'nodes'}),self.s.ref('apoly/theory155_atlas.py',line=237)]
        elif rid=='t158-h-kahler':
            source='theory158-reflection-panel.json';operand,ref=self.row_at(source,'base_overlay',lambda r:r['id']==rid);expected={k:v for k,v in operand.items() if k!='collection'};expected.setdefault('evidence','evidence/Theory158-reflection-theorem-v1.json');require(p==expected and p['fiber']['authority']=='heuristic-only','proposal source differs');refs += [ref,self.s.ref('apoly/theory158_atlas.py'),self.s.ref(p['evidence'])]
        elif rid=='t184-cell-15':
            path='apoly/theory184_publication.py';refs.append(self.exact_dict(path,p,self.env(path,index=15,name='counterfactual-7',incidence=['positive-7','hostile-7','same ranking','opposite check'])))
        elif '-e-bridge-' in rid:
            path='apoly/theory249_publication.py';require((p['source'],p['target']) in literal_assignment(self.tree(path),'bridges','atlas_bundle'),'bridge absent');operand,ref=self.s.by_id('atlas-deltas/theory248/atlas/nodes.jsonl','nodes')[p['source']];refs += [ref,self.exact_dict(path,p,self.env(path,source=p['source'],target=p['target'])),self.s.ref(p['evidence'])]
        else:raise ValueError('No complete native declaration binding in this bounded pass.')
        if row['collection']=='grammar':extra['all_uninstantiated_slots']=[{'slot':i,'sort':x} for i,x in enumerate(p['input_sorts'])]
        claim={'native_record':p,'native_operand':operand,'operative_scope':SCOPES[rid],**extra}
        if row['collection']=='higher_cells':claim['actual_boundary_roles']=self.boundary(row,p)
        return self.wrap(row,claim,refs,kernel='Theory265-exact-source-exception-binding')

def exception_review(write=False):
    allocation=json.loads((ROOT/'adjudication/theory265/selection-frame-exceptions-v1.json').read_text());ids={r['record_id'] for r in allocation['nonobserver_exceptions']};require(ids==set(SCOPES),'exception allocation differs: '+str(ids^set(SCOPES)))
    rows=[r for r in selected() if r['record_id'] in ids];reader=Reader(rows);out=[]
    for row in rows:
        rid=row['record_id']
        try:
            r=reader.bound(row);r.pop('review_complete',None);r.update(schema='Theory265ExceptionSourceRoleAdvisory-v1',baseline_commit=BASELINE,selected_payload=row['payload'],advisory_decision='supported-source-role',operative_claim=SCOPES[rid],argument=SCOPES[rid],semantic_review_complete=False,mathematical_claim_verified=False,fresh_mathematical_result=False,executable=False,main_adjudication_status='pending',automatic_promotions=0);r['retained_debt'] += [SCOPES[rid]]
        except (ValueError,KeyError,TypeError,IndexError,StopIteration,FileNotFoundError,AttributeError) as error:
            r={'record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':row['payload'],'advisory_decision':'withheld','reason':str(error),'proposed_scope_not_admitted':SCOPES[rid],'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0}
        out.append(r)
    pins={}
    for s in (reader.s,reader.third.s):require(all(s.verify_unchanged().values()),'source changed');pins.update(s.pins)
    summary={'schema':'Theory265ExceptionSourceRoleAdvisorySummary-v1','allocated':len(rows),'counts':dict(Counter(r['advisory_decision'] for r in out)),'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision']=='withheld'],'source_pins':pins,'baseline_commit':BASELINE,'selection_manifest':MANIFEST,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'code_sha256':file_sha(ROOT/'apoly/theory265_bulk_supplements.py'),'mathematical_claims_verified':0,'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:
        path='adjudication/theory265/exception-role-decisions-v1.jsonl.gz';install(path,gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0));summary.update(records=out,records_path=path,records_sha256=file_sha(ROOT/path));install('theory265-bulk-exception-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k not in {'source_pins','records'}},indent=2));return out,summary

def residual_tail(write=False):
    rows=[r for r in selected() if r['record_id']=='T220-RESIDUAL-BENCHMARK-1'];require(len(rows)==1,'tail allocation changed');reader=FifthTail(rows);row=rows[0];p,occ=reader.s.selected_occurrence(row);source='theory220-benchmarks.json';operand=reader.data(source)['ladders'][0];path='apoly/theory220_publication.py';ref=reader.exact_dict(path,p,reader.env(path,row=operand,i=1));require(p['kernel']==operand['native_missing'],'tail debt differs')
    claim='Finite alternating-pairing receiver has loop/identity trace and finite von Neumann closure only; full Fuss planar action and Bisch-Jones standard-invariant comparison remain missing.'
    record={'schema':'Theory265ResidualTailSourceRoleAdvisory-v1','record_id':row['record_id'],'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':p,'source_ref':occ,'support_sources':[reader.s.ref(source,json_pointer='/ladders/0'),ref],'native_operand':operand,'kernel_id':'individually-reviewed-residual-source-projection','operative_claim':claim,'argument':claim,'advisory_decision':'supported-source-role','retained_debt':['Formal action groupoid algebra and trace closure do not supply the missing full planar action or standard-invariant identification.'],'record_role_verified':True,'source_role_review_complete':True,'individually_manually_reviewed':True,'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0}
    require(all(reader.s.verify_unchanged().values()),'source changed');packet={'schema':'Theory265ResidualTailSourceRoleAdvisoryPacket-v1','records':[record],'source_pins':reader.s.pins,'baseline_commit':BASELINE,'code_sha256':file_sha(ROOT/'apoly/theory265_bulk_supplements.py'),'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:install('adjudication/theory265/residual-tail-v1.json',json_data(packet))
    print({'residual_tail_source_role_checked':1});return packet

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('kind',choices=['exceptions','residual-tail']);parser.add_argument('--write',action='store_true');args=parser.parse_args();{'exceptions':exception_review,'residual-tail':residual_tail}[args.kind](args.write)
