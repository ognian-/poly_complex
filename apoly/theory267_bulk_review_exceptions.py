"""Individually scoped final-frame exceptional declarations; no admission."""
import argparse
import ast
import gzip
import json
import re
from collections import Counter

from theory257_adjudication import ROOT, canonical, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory258_bulk_tail import expression
from theory259_bulk_tail import ThirdTail
from theory261_bulk_tail import FifthTail
import theory267_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST

SCOPES = dict(line.split('|',1) for line in '''
ATLAS:T127:adapter:002|Response path-codiagonal retains its actual occurrence map and exact Q[t] derivative; erasing occurrences does not retain the derivative.
CNL-GRADIENT-PROOF-PATH-00004|Historical signed path [0,4] to [0] has sign -1 and monomial quotient e4; retained proof-choice data, not a canonical contraction or replayed chain proof.
CNL-GRADIENT-PROOF-PATH-00008|Historical ordered four-face gradient path [1,2,4] to [2,3] has sign +1 and quotient e0+e2; minimizing the complex does not identify alternate path witnesses.
P13717|BuildK7FacePoset consumes actual octagon diagonals with orientation and incidence guards; a finite-exact historical flag does not supply the input or a callable executor.
P13735|DescendLodayCoordinate consumes an actual Cambrian fibre; equal quotient endpoints do not establish well-defined descent or a geometric associahedron.
P13737|ProjectLeviResidual requires both complementary polyhedron and JH facet with native source guards; nonexecuting signature retains the Levi residual.
P13739|CompleteQuasiRefinement requires filtration and finite support; nonexecuting source-guarded signature is not arbitrary infinite completion.
P44311|Pointwise-kernel overlap recipe asks for a first k-stable overlap with integral graph-H1 action; finite W(3,3) evidence gives no full-normalizer, ambient or measurable globalization and no executable theorem transport.
P6224|Boundary consumes a supplied oriented cell and returns its signed chain in the declared receiver; orientation is substantive and signature alone supplies no cell.
P6875|RadialFold declares arity4 but three input sorts and semantic_executable=false; retain malformed archival signature and root/level/Haar/q-rho guards, never repair it into execution by fiat.
T113:H12:HORN-HOMONYM|Lexical Horn-eigenvalue versus higher-horn homonym is an explicitly rejected heuristic-only search decoy; candidate-retained is not a positive bridge.
T172-ROUTE-WORK-10619|Reject the selected Work10619 route binding: its referenced comparison-scorecard receipt addresses Work10607/Claim172.159, while Work10619 names typed-comparison-scorecard/Claim172.171. Neither theorem is refuted and the selected payload is not repaired.
T239-HALO-01|Historical Hodge cycle-passage advance is restricted to the split family; arbitrary selected rational Hodge class production and surjectivity remain absent.
T242-SUCCESSOR-04|Rank252 sign-complement decomposition is an open research question, not a discovered algebraic/transcendental split.
T243-SUCCESSOR-04|Higher incidence IVHS jets and the full local Hodge scheme remain an open successor, not supplied by first-order tangent data.
dccH06|Six ordered boundary edges share five axes and a decisive cone mismatch; boundary similarity does not identify cones.
dccH08|Seven-edge historical reflection-to-theory port is reviewed with no direct promotions; not a fresh prediction or new proof.
dccH09|Twelve-edge cross-domain chart preserves receiver/painted-poly/Work2/ETP/fold/factorization guards; grouping does not supply an untyped common receiver.
dccH10|First seven capstone edges retain historical independent reconstruction of the receiver/stability/analytic-secondary/reflection spine; no new reconstruction or analytic horn filler.
kcn-h1|Presentation two-nerve is closed only in the bounded KCN receiver and addressed edges c437..c440; no global categorical Kahler realization.
kcn-h6|Null-curvature fold on c451,c452 is guarded; zero observer curvature does not erase native realization or fold-history constraints.
rjpH04|Historical one-edge search-promotion proof cell preserves Work1227 cleanroom/attack attribution; not a new promotion or proof.
sorH07|Coefficient and trajectory multiway associator keeps distinct coefficient/trajectory receiver data and ordered two-edge boundary.
sorH08|Fixed versus moving information transport keeps its three ordered edges and motion/receiver guards; no identification from observer values.
t112-h-final-closure|Historical Works2797..2798 independent closure grouping; rank5 is an atlas address rank, not a geometric dimension or fresh verification.
t117-h-final-closure|Historical Works3063..3070 independent closure grouping; retains all eight ordered incidence edges, with no proof replay.
t158s-h-grade|Grading-preservation horn is rankless heuristic-only proposal on three named inputs; a candidate filler is not a native filler.
t168-h-interaction-semistable-affine|Semistable-to-affine interaction is a typed proposal; no actual global affine building comparison is supplied.
t168-h-interaction-semistable-arithmetic|Semistable-to-arithmetic interaction is open: monodromy and arithmetic time/KMS receivers still lack a comparison functor.
t168-h-interaction-semistable-search|Semistable-to-search interaction is native evidence-signature scope, not search-to-geometric proof transfer.
t168-h-interaction-semistable-tree|Semistable-to-tree native finite interaction retains its actual receiver; no universal degeneration/building globalization.
t168-nerve-cube-search-f2-1|Three deterministic paid observations commute on one finite cube face with four ordered arrows; metadata commutation is not geometric naturality.
t170-BC-faithfulness-filler|Source-backed BC faithfulness filler has exactly the catalogued arithmetic horn boundary; it does not fill other same-looking boundaries.
t170-boundary-dilation-1|Relative log-Hodge dilation retains the lost anti-diagonal logarithmic direction and Fib(q)=K2 plus K1[-1]; visible quotient is not the ambient object.
t170-boundary-dilation-3|K6 transfer dilation retains fourteen transferred faces and signed Stasheff boundary; un-oriented grouping does not prove cancellation.
t170-factorization-client-square|Factorization-to-automata signature square is metadata-exact with no-proof-transfer authority; evidence signature is not a factorization theorem.
t176-e-concept-K8-incidence|K8 phase-to-incidence concept edge is panel-backed with actual endpoint/certificate guards; no new K8 experiment or callable proof.
t224-e-benchmark-3|Immutable discrete-Lie v2 halo membership retains action, stabilizer and native-globalization debts; reflects is not a hard-gate discharge.
t226-e-benchmark-1|Immutable classical-Hodge v4 halo edge retains cycle-class/global-span/filtered-period debt; no current cycle producer is supplied.
t226-e-benchmark-3|Immutable discrete-Lie v4 halo edge retains its four native action/boundary/building/rigidity obligations.
t228-benchmark-classical-hodge|Immutable classical-Hodge v6 carrier has three nested hard-obligation feature IDs and stable-hard-state-open status; not an inhabited cycle family.
t228-benchmark-condensed-perfectoid|Immutable condensed-perfectoid v6 carrier has four nested hard-obligation feature IDs; no finite-free, solid-base-change, tensor-limit or perfectoid comparison is constructed.
t248-e-bridge-t247-client-regulator-t248-client-semistable|Typed inheritance retains the actual restricted split-octic regulator lineage; a constant-unit regulator has zero collision boundary, and is not a semistable central-support comparison.
'''.strip().splitlines())


class Reader(FifthTail):
    def __init__(self, rows):
        super().__init__(rows)
        self.third = ThirdTail(rows)

    def bound(self, row):
        rid=row['record_id']
        require(rid in SCOPES, 'outside frozen individual allocation')
        if rid.startswith(('CNL-GRADIENT-PROOF-PATH-','kcn-h','sorH')) or rid in {'dccH06','dccH08','dccH09'}:
            out=self.third.adjudicate(row)
            out['retained_claim']['operative_scope']=SCOPES[rid]
            return out
        if rid.startswith(('t168-h-interaction-','t168-nerve-cube-')):
            out=super().adjudicate(row)
            out['retained_claim']['operative_scope']=SCOPES[rid]
            return out
        p,occ=self.s.selected_occurrence(row)
        refs=[occ]; operand=None; extra={}
        literals={'rjpH04':'response_jet_forest_feedback',
                  't112-h-final-closure':'theory112_capstone',
                  't117-h-final-closure':'theory117_capstone'}
        if rid in literals:
            refs.append(self.exact_dict('apoly/'+literals[rid]+'.py',p))
        elif rid=='ATLAS:T127:adapter:002':
            source='theory127-joint-comparison-panel.json'; operand=self.data(source)['promoted_adapters'][2]
            require(operand=={'guard':'occurrence map retained','name':'response.path-codiagonal','proof':'exact Q[t] derivative'},'adapter operand differs')
            require(p=={'id':rid,'payload':operand,'authority':'native','role':'guarded adapter','status':'native-promoted-scoped'},'adapter wrapper differs')
            refs += [self.s.ref(source,json_pointer='/promoted_adapters/2'),self.s.ref('apoly/theory127_integration.py'),self.s.ref('apoly/theory127_joint_comparison.py')]
        elif rid.startswith('P137'):
            path='apoly/theory173_publication.py'
            fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=='grammar_schema_rows')
            table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            operand=next(r for r in table if 'T173'+r[0]==p['name'])
            name,inputs,output,status=operand
            guards=literal_assignment(self.tree(path),'guards','grammar_rows')
            refs += [self.exact_dict(path,p,self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,__receipt_resolver__=lambda w:'evidence/Theory173-combined-integration-synthesis-v1.json' if w==10776 else None),omit_id=True),self.s.ref(p['evidence'])]
        elif rid=='P6224':
            source='theory149-interaction-calculus-panel.json';path='apoly/theory149_atlas.py';native='apoly/typed_interactions.py'
            operand,ref=self.row_at(source,'rules',lambda r:r['name']==p['title'])
            calls=[n for n in ast.walk(self.tree(native)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='rule' and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==p['title']]
            require(len(calls)==1,'native signature ambiguous')
            args=[ast.literal_eval(x) for x in calls[0].args]
            require(list(args[1])==p['input_sorts'] and args[2]==p['output_sort'],'signature differs')
            refs += [ref,self.s.ref(native,line=calls[0].lineno),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
        elif rid=='P6875':
            source='theory152-interactions-panel.json';path='apoly/theory152_atlas.py';data=self.data(source)
            operand=next(r for r in data['strict']+data['relaxed'] if 'T152Route'+r['name']==p['name'])
            require(p['arity']==4 and len(p['input_sorts'])==3 and p['semantic_executable'] is False,'arity defect changed')
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)]
            extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
        elif rid=='P44311':
            source='theory251-techniques-v2.json';path='apoly/theory251_publication.py'
            operand,ref=self.row_at(source,'contracts',lambda r:r['id']==p['contract_id'])
            expected={'name':'Theory251Technique['+operand['id']+']','id':rid,'contract_id':operand['id'],'family':operand['family'],'capability':operand['capability'],'arity':len(operand['roles']),'input_sorts':['Role['+spec['category']+']' for spec in operand['roles'].values()],'output_sort':'GuardedResearchQuestion','role_bindings':operand['roles'],'relations':operand['relations'],'guards':self.env(path)['GUARDS']+operand['required_guards'],'lane':'theory251-reviewed-technique-contract','status':'post-probe-source-reviewed-proposal-only','semantic_executable':False,'executor':None,'executor_scope':'no target theorem transport; named exact instance is evidence only','move':operand['move'],'preserves':operand['preserves'],'forgets':operand['forgets'],'expansion':operand['expansion'],'source':operand['source'],'evidence':source,'residual':operand['move']['comparison_debt']}
            require(p==expected,'full recipe projection differs')
            refs += [ref,self.s.ref(path,line=98,end_line=114),self.s.ref(operand['source']['path'],anchor=operand['source']['anchor'])]
        elif rid=='T113:H12:HORN-HOMONYM':
            source='theory113-search-routes.jsonl'
            hits=[(i,r) for i,r in enumerate(self.data(source)) if r['id']==rid]
            require(len(hits)==1,'homonym source absent'); i,operand=hits[0]
            require(p=={**operand,'role':'Theory113 reflective '+operand['query'],'guards':operand['guards']+['search metadata non-proof']},'homonym projection differs')
            refs += [self.s.ref(source,line=i+1),self.s.ref('apoly/theory113_unification_search.py',line=292),self.s.ref('apoly/theory113_closure.py',line=102)]
        elif rid=='T172-ROUTE-WORK-10619':
            path='apoly/theory172_publication.py';work=10619
            refs.append(self.exact_dict(path,p,self.env(path,work=work,__receipt_resolver__=lambda w:p['evidence'] if w==work else None)))
            wp='work-10619.md'; text=self.s.text(wp)
            operand=self.data(p['evidence'])
            linked=re.findall(r'\((evidence/[^)]+\.json)\)',text)
            require(linked==['evidence/Theory172-typed-comparison-scorecard-v1.json'],'current Work links changed')
            correct=self.data(linked[0])
            require((operand.get('work'),operand.get('claim'))==(10607,'172.159'),'selected wrong receipt changed')
            require((correct.get('work'),correct.get('claim'))==(10619,'172.171'),'current Work receipt changed')
            refs += [self.s.ref(wp),self.s.ref(p['evidence']),self.s.ref(linked[0]),self.s.ref(path,line=74,end_line=80)]
            extra.update(source_binding_rejected=True,addressed_work=work,current_work_evidence=linked[0],referenced_receipt_work=operand['work'],referenced_receipt_claim=operand['claim'],current_work_claim=correct['claim'],reopening='Append a corrected exact Work/evidence/document binding without rewriting the selected historical payload.')
        elif rid=='T239-HALO-01':
            source='theory239-halo.json';operand=self.data(source)['clients'][0]['obligations'][0]
            expected={'id':rid,'role':'benchmark-halo','status':operand['conditioned_status'],'evidence':source,'route':[operand['id']],'authority':'manual-advisory','residual':[operand['remaining']]}
            require(p==expected,'halo projection differs')
            refs += [self.s.ref(source,json_pointer='/clients/0/obligations/0'),self.s.ref('apoly/theory239_publication.py')]
        elif '-SUCCESSOR-' in rid:
            n=int(rid[1:4]);i=int(rid.rsplit('-',1)[1]);source=f'theory{n}-synthesis.json';path=f'apoly/theory{n}_publication.py'
            operand=self.data(source)['successor_frontier'][i-1]
            refs += [self.s.ref(source,json_pointer=f'/successor_frontier/{i-1}'),self.exact_dict(path,p,self.env(path,i=i,text=operand,item=operand,rid=rid))]
        elif rid=='dccH10':
            path='apoly/defect_correspondence_capstone.py'
            fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=='atlas_payload')
            calls=next(n.value for n in fn.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='new_edges' for t in n.targets))
            require(all(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='edge' for n in calls.elts),'edge factory differs')
            operand=[ast.literal_eval(n.args[0]) for n in calls.elts]
            require(operand==list(range(1,13)),'edge order differs')
            refs.append(self.exact_dict(path,p,self.env(path,new_edges=[{'id':f'dccP{i:02d}'} for i in operand])))
        elif rid=='t158s-h-grade':
            source='theory158-supplement-reflection-panel.json'
            operand,ref=self.row_at(source,'overlay',lambda r:r['id']==rid)
            expected={k:v for k,v in operand.items() if k!='collection'}
            expected.setdefault('evidence','evidence/Theory158-supplement-reflection-v1.json')
            require(p==expected and p['fiber']['authority']=='heuristic-only','proposal differs')
            refs += [ref,self.s.ref('apoly/theory158_supplement_atlas.py'),self.s.ref(p['evidence'])]
        elif rid.startswith('t170-'):
            source='theory170-boundary-dilation-comparison-object.json';path='apoly/theory170_publication.py';data=self.data(source)
            if rid=='t170-BC-faithfulness-filler':
                operand=data['enriched_catalogue']['new_cell']
                refs += [self.s.ref(source,json_pointer='/enriched_catalogue/new_cell'),self.exact_dict(path,p,self.env(path,comparison=data))]
            elif rid.startswith('t170-boundary-dilation-'):
                i=int(rid.rsplit('-',1)[1]);operand=data['dilations'][i-1]
                refs += [self.s.ref(source,json_pointer=f'/dilations/{i-1}'),self.exact_dict(path,p,self.env(path,i=i,dilation=operand))]
            else:
                hits=[(i,r) for i,r in enumerate(data['three_automata']['observer_squares']) if 't170-'+r['id']==rid]
                require(len(hits)==1,'square ambiguous');i,operand=hits[0]
                refs += [self.s.ref(source,json_pointer=f'/three_automata/observer_squares/{i}'),self.exact_dict(path,p,self.env(path,square=operand))]
        elif rid=='t176-e-concept-K8-incidence':
            path='apoly/theory176_publication.py'
            operand=next(x for x in literal_assignment(self.tree(path),'concepts','atlas_additions') if x[0]=='K8-incidence')
            ident,name,rank,phase=operand
            refs += [self.exact_dict(path,p,self.env(path,ident=ident,name=name,rank=rank,phase=phase,__receipt_resolver__=lambda w:'evidence/Theory176-campaign-publication-synthesis-v1.json' if w==11464 else None)),self.s.ref(p['evidence'])]
        elif rid.startswith(('t224-e-benchmark-','t226-e-benchmark-','t228-benchmark-')):
            n=int(rid[1:4]);version=n-222;source=f'benchmark-clients/manifest-v{version}.json';path=f'apoly/theory{n}_publication.py'
            index=(1 if rid.endswith('classical-hodge') else 4) if n==228 else int(rid.rsplit('-',1)[1])
            entry=self.data(source)['clients'][index-1];operand=self.data(entry['path'])
            slug=entry['client_id'];node=f't{n}-benchmark-{slug}'
            require(entry['digest']==operand['digest'],'client digest differs')
            refs += [self.s.ref(source,json_pointer=f'/clients/{index-1}'),self.s.ref(entry['path'])]
            if n==228:
                require(p['features']==[[r['id'] for r in operand['hard_obligations']]],'nested hard IDs differ')
                base={k:v for k,v in p.items() if k!='features'}
                refs += [self.exact_dict(path,base,self.env(path,slug='benchmark-'+slug,name=slug,status='stable-hard-state-open',carrier=entry['path'],rank=5,lineage='theory228-benchmark')),self.s.ref(path,line=349,end_line=353)]
            else:
                refs.append(self.exact_dict(path,p,self.env(path,index=index,entry=entry,spec=operand,slug=slug,node=node,nid=node)))
        elif '-e-bridge-' in rid:
            path='apoly/theory248_publication.py'
            require((p['source'],p['target']) in literal_assignment(self.tree(path),'bridges','atlas_bundle'),'bridge tuple absent')
            operand,ref=self.s.by_id('atlas-deltas/theory247/atlas/nodes.jsonl','nodes')[p['source']]
            refs += [ref,self.exact_dict(path,p,self.env(path,source=p['source'],target=p['target'])),self.s.ref(p['evidence'])]
        else:
            raise ValueError('No inspected full declaration binding for this ID.')
        if row['collection']=='grammar':
            extra['all_uninstantiated_slots']=[{'slot':i,'sort':x} for i,x in enumerate(p['input_sorts'])]
        claim={'native_record':p,'native_operand':operand,'operative_scope':SCOPES[rid],**extra}
        if row['collection']=='higher_cells':claim['actual_boundary_roles']=self.boundary(row,p)
        return self.wrap(row,claim,refs,kernel='Theory267-exact-source-exception-binding')


def run(write=False):
    allocation=json.loads((ROOT/'adjudication/theory267/selection-frame-exceptions-v1.json').read_text())
    ids={r['record_id'] for r in allocation['nonobserver_exceptions']}
    require(ids==set(SCOPES),'exact allocation differs '+str(ids^set(SCOPES)))
    rows=[r for r in selected() if r['record_id'] in ids]
    reader=Reader(rows);out=[]
    for row in rows:
        rid=row['record_id']
        try:
            r=reader.bound(row);r.pop('review_complete',None)
            r.update(schema='Theory267ExceptionSourceRoleAdvisory-v1',baseline_commit=BASELINE,selected_payload=row['payload'],advisory_decision='supported-source-role',operative_claim=SCOPES[rid],argument=SCOPES[rid],semantic_review_complete=False,mathematical_claim_verified=False,fresh_mathematical_result=False,executable=False,main_adjudication_status='pending',automatic_promotions=0)
            r['retained_debt'] += [SCOPES[rid]]
            if r.get('retained_claim',{}).get('source_binding_rejected'):
                r.update(advisory_decision='withheld-source-binding',reason=SCOPES[rid])
        except (ValueError,KeyError,TypeError,IndexError,StopIteration,FileNotFoundError,AttributeError) as error:
            r={'record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':row['payload'],'advisory_decision':'withheld','reason':str(error),'proposed_scope_not_admitted':SCOPES[rid],'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0}
        out.append(r)
    pins={}
    for s in (reader.s,reader.third.s):
        require(all(s.verify_unchanged().values()),'source changed')
        pins.update(s.pins)
    summary={'schema':'Theory267ExceptionSourceRoleAdvisorySummary-v1','allocated':len(rows),'counts':dict(Counter(r['advisory_decision'] for r in out)),'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision'].startswith('withheld')],'source_pins':pins,'baseline_commit':BASELINE,'selection_manifest':MANIFEST,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'code_sha256':file_sha(ROOT/'apoly/theory267_bulk_review_exceptions.py'),'mathematical_claims_verified':0,'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:
        path='adjudication/theory267/exception-role-decisions-v2.jsonl.gz'
        install(path,gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0))
        summary.update(records=out,records_path=path,records_sha256=file_sha(ROOT/path))
        summary['supersedes_advisory_packet']='theory267-bulk-exception-review.json'
        summary['revision_reason']='Resolve the initially withheld T172 route as an exact completed source-binding rejection; no selected payload mutation.'
        install('theory267-bulk-exception-review-v2.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k not in {'source_pins','records'}},indent=2))
    return out,summary


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true')
    run(p.parse_args().write)
