"""Ninth-frame source-role review; no proof replay or admission authority."""
import argparse
import ast
import gzip
import json
import re
from collections import Counter
import theory266_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, canonical, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory258_bulk_tail import expression
from theory259_bulk_tail import ThirdTail
from theory261_bulk_tail import FifthTail

SCOPES = dict(line.split('|',1) for line in '''
ATLAS:T127:adapter:000|Operad root-components recovery requires free ordered syntax; bounded census is not an inverse for general quotient syntax.
ATLAS:T127:adapter:001|Typed DAG diagonal requires equal guarded fold keys including value/domain/branch/jet; endpoint equality alone is insufficient.
ATLAS:T127:lean:023|Rational x+x=0 implies x=0; not integral2-primary vanishing or a geometric theorem. No Lean replay.
CCP-REFLECT|Works1453-1454 historical reflection/native review has zero promotions; no fresh prediction or theorem.
CLI-REFLECTION|Historical24 reflection paths at Work1674 have zero review authority, not24 proofs or a new test.
DFF-PUB|Theory77 publication Works1317..1348 is a historical cleanroom-proved address, not a new theorem reconstruction.
P13718|OrientCellularBoundary requires the actual K7 face poset with retained orientation; finite-exact signature is not a generic callable constructor.
P13719|Integral Smith packet requires an actual oriented finite chain complex; ranks alone do not supply torsion or boundary maps.
P13725|ChangeContraction needs both a CDGA and actual chain conjugation; equal homology does not specify a transfer presentation.
P13736|Jordan-Holder facet test requires actual complementary polyhedron and root facet with source guards; semantic_executable is false.
P13743|Effectivity ladder compares supplied boundary observer and receiver registry; it does not upgrade weak access to native construction.
P13748|Same-boundary discipline requires candidate filler and addressed horn plus external proof; signature does not fill the horn.
P6223|Totalize requires anticommuting-sign bicomplex and retained grading; the nonexecuting schema does not totalize an arbitrary array.
P6231|BoundaryRelift needs relative chain and actual typed-support boundary witness; creates-boundary-residual is retained.
P6237|Fold needs finite complex and actual equivalence with multiplicity or transfer; equal endpoints do not retain lost history automatically.
P6881|SolidHecke arity3 has two input sorts: preserve malformed nonexecuting archive, completed-coefficient/v-sheaf/six-functor debt.
P6883|DiscreteLieTrace arity3 has two input sorts: preserve malformed nonexecuting archive, lattice/adelic and trace-formula debt.
RH-HELDOUT-H06|Historical negative reveal at divisor a=b has stabilizer Ga; generic orbit assertions do not extend across it.
RH-HELDOUT-H09|Historical negative fixture has14 closed boundaries and0 native three-fillers; boundary closure is not a filler.
RRSJ-HELDOUT-RH1-occurrence-jet-decomposition|Frozen occurrence-jet question and search-visible archive outcome only; no new native relift theorem.
T242-SUCCESSOR-02|Open same-family rational filtered Gauss-Manin transport from local Mellin periods to relative Chow Casimir; sign and2-primary debt remain.
T243-SUCCESSOR-01|Open explicit algebraic/Borel-Moore Thom-Sebastiani map and labelled semistable P49 comparison; cohomological map is not that producer.
T244-SUCCESSOR-01|Open normalization of cone correspondence against canonical Thom-Sebastiani, Borel-Moore cycles and real-ray periods.
T244-SUCCESSOR-02|Open global-octic Hodge persistence and cycle construction/obstruction through semistable/prelog comparison; local data are insufficient.
T244-SUCCESSOR-03|Open integral nearby/global saturation of componentwise index2^90 Chow overlattice; rational span does not fix integral saturation.
TOK-NEW-THEOREM-00002|Historical ExceptionalSubdivisionCommaOrbit theorem address with toric receiver/source hypotheses; no new arbitrary categorical Kan theorem.
ac-h3|Curved-whiskering-square keeps actual c419 boundary and closed-defect status; curvature defect is not erased.
ac-h5|Receiver-section Bianchi keeps c422 and native receiver; no arbitrary geometric Bianchi coherence supplied.
ccpH19|Historical ordered six-edge reconstruction of prism secondary/J3 spine; no fresh reconstruction or analytic horn filling.
dccH02|Marked-grove stability boundary complete only in the frozen corpus; not universal completeness.
eppH18|Painted-prism synthesis keeps edges96..103 and four primary residuals; analytic horn not filled by proved-with-residuals label.
kcn-h10|Area-completeness is closed-split on c458,c459; not unrestricted categorical Kahler realization.
rjpH03|Zero-grove stratification is a guard-boundary cell on two edges; no positive-stratum extension across zero supplied.
t110-h-final-closure|Historical independent closure Works2667..2670; no new independent theorem check.
t118-h-final-closure|Historical independent closure Works3133..3134; declared rank5 is not a fresh geometric dimension.
t141-h-reflect-01|Root-axis-energy exact-coherence on three named edges retains receivers and ordered boundary.
t141-h-reflect-02|Schottky-axis-map exact-coherence on three named edges is not arbitrary apartment/global rigidity.
t141-h-reflect-04|Mass-two-ended frontier-coherence is an addressed unfilled comparison; no global two-ended theorem.
t141-h-reflect-05|Loop-unfold-refold guarded-coherence retains four edges and history/fold guards.
t143-h-cycle-T143-RC-2|Root-nearby is a residual-labelled open comparison, not a constructed nearby-cycle/root functor.
t158s-h-octa|Rankless heuristic octahedral-completion on Koszul/torsion inputs; no native octahedral filler.
t166-h-interaction-01|Orientation/integral-line grouping of result slots1,3,6 retains sign-torsor/integral coefficient distinctions.
t166-h-interaction-02|Nearby/Gersten grouping of result slots8..11 is guarded finite comparison; global regulator/native geometry separately required.
t168-h-interaction-hodge-arithmetic|Open Hodge/arithmetic interaction lacks comparison functor; flow and time evolution are not identified.
t168-h-interaction-hodge-search|Native Hodge/search interaction is evidence-signature observer scope; search observation cannot promote Hodge construction.
t168-h-interaction-tree-affine|Tree/affine adapter-exact interaction retains actual finite receiver and functoriality guards; not global building rigidity.
t170-boundary-dilation-2|Compression phi(A)=J*AJ retains QH and defect E(A,B)=J*AQBJ; not an algebra homomorphism.
t176-e-concept-K8-certificate|Panel-backed K8 phase-to-concept edge retains addressed certificates; no K8 experiment or theorem replayed.
t184-cell-14|Historical pair6 has same ranking and opposite check; no fresh hostile prediction or training example.
t224-e-benchmark-1|Historical immutable classical-Hodge v2 link retains open hard-state/native realization debt; not current discharge.
t225-benchmark-discrete-lie|Historical immutable discrete-Lie v3 with four open obligations; finite clients do not supply equivariant/global/arithmetic producers.
'''.strip().splitlines())

class Reader(FifthTail):
    def __init__(self,rows):
        super().__init__(rows); self.third=ThirdTail(rows)

    def bound(self,row):
        rid=row['record_id']
        if rid.startswith(('ac-h','kcn-h','RH-HELDOUT-','RRSJ-HELDOUT-','t224-e-benchmark-')):
            r=self.third.adjudicate(row);r['retained_claim']['operative_scope']=SCOPES[rid];return r
        if rid.startswith('t168-h-interaction-'):
            r=super().adjudicate(row);r['retained_claim']['operative_scope']=SCOPES[rid];return r
        p,occ=self.s.selected_occurrence(row);refs=[occ];operand=None;extra={}
        literals={'CCP-REFLECT':'canonical_comparison_relation_atlas','CLI-REFLECTION':'coxeter_lyapunov_incidence_promoted_atlas','DFF-PUB':'derived_formal_fold_capstone','rjpH03':'response_jet_forest_feedback','t110-h-final-closure':'theory110_capstone','t118-h-final-closure':'theory118_capstone'}
        if rid in literals:
            refs.append(self.exact_dict('apoly/'+literals[rid]+'.py',p))
            for w in p.get('works',[]):
                wp=f'work-{w}.md';require(re.search(rf'^#\s*Work\s+{w}\b',self.s.text(wp),re.M),'Work header differs');refs.append(self.s.ref(wp))
        elif rid.startswith('ATLAS:T127:adapter:'):
            source='theory127-joint-comparison-panel.json';index=int(rid.rsplit(':',1)[1]);operand=self.data(source)['promoted_adapters'][index]
            require(p=={'id':rid,'payload':operand,'authority':'native','role':'guarded adapter','status':'native-promoted-scoped'},'adapter projection differs')
            refs += [self.s.ref(source,json_pointer=f'/promoted_adapters/{index}'),self.s.ref('apoly/theory127_integration.py'),self.s.ref('apoly/theory127_joint_comparison.py')]
        elif rid=='ATLAS:T127:lean:023':
            source='evidence/Theory127-formal-hostile-assurance-v1.json';path='apoly/theory127_integration.py';name=self.data(source)['formal_statements'][23];require(name=='rational_two_torsion_vanishes','formal slot differs')
            refs += [self.s.ref(source,json_pointer='/formal_statements/23'),self.exact_dict(path,p,self.env(path,index=23,name=name))]
            lean='env-lean/EnvLean/Theory127Core.lean';operand='theorem rational_two_torsion_vanishes (x : ℚ) (h : x + x = 0) : x = 0 := by\n  linarith';require(operand in self.s.text(lean),'formal statement differs');refs.append(self.s.ref(lean,line=62,exact_text=operand))
        elif rid.startswith('P137'):
            path='apoly/theory173_publication.py';fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=='grammar_schema_rows');table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            operand=next(r for r in table if 'T173'+r[0]==p['name']);name,inputs,output,status=operand;guards=literal_assignment(self.tree(path),'guards','grammar_rows')
            refs += [self.exact_dict(path,p,self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,__receipt_resolver__=lambda w:'evidence/Theory173-combined-integration-synthesis-v1.json' if w==10776 else None),omit_id=True),self.s.ref(p['evidence'])]
        elif rid in {'P6223','P6231','P6237'}:
            source='theory149-interaction-calculus-panel.json';path='apoly/theory149_atlas.py';native='apoly/typed_interactions.py';operand,ref=self.row_at(source,'rules',lambda r:r['name']==p['title'])
            calls=[n for n in ast.walk(self.tree(native)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='rule' and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==p['title']];require(len(calls)==1,'signature ambiguous');args=[ast.literal_eval(x) for x in calls[0].args];require(list(args[1])==p['input_sorts'] and args[2]==p['output_sort'],'signature differs')
            refs += [ref,self.s.ref(native,line=calls[0].lineno),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
        elif rid in {'P6881','P6883'}:
            source='theory152-interactions-panel.json';path='apoly/theory152_atlas.py';d=self.data(source);operand=next(r for r in d['strict']+d['relaxed'] if 'T152Route'+r['name']==p['name']);require(p['arity']==3 and len(p['input_sorts'])==2 and p['semantic_executable'] is False,'arity defect changed')
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)];extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
        elif '-SUCCESSOR-' in rid:
            n=int(rid[1:4]);i=int(rid.rsplit('-',1)[1]);source=f'theory{n}-synthesis.json';path=f'apoly/theory{n}_publication.py';operand=self.data(source)['successor_frontier'][i-1];refs += [self.s.ref(source,json_pointer=f'/successor_frontier/{i-1}'),self.exact_dict(path,p,self.env(path,i=i,text=operand,item=operand,rid=rid))]
        elif rid=='TOK-NEW-THEOREM-00002':
            path='apoly/toric_observer_kan_promoted_atlas.py';loops=[n for n in ast.walk(self.tree(path)) if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=='name' and isinstance(n.iter,ast.Tuple) and any(isinstance(e,ast.Constant) and e.value=='ToricMorphismLiftPolyhedron' for e in n.iter.elts)];require(len(loops)==1,'theorem loop ambiguous');names=ast.literal_eval(loops[0].iter);name=names[1]
            require(name==p['witness']==self.c.nodes[p['nodes'][0]]['carrier'] and p['nodes'][1]=='tok-P1025','theorem carrier differs');require(p=={'id':rid,'role':'new-theorem','status':'score-free-independently-promoted','works':[2145,2146],'evidence':'evidence/Toric-observer-Kan-independent-reconstruction-v1.json','witness':name,'nodes':p['nodes']},'theorem address differs')
            operand={'native_loop_names':names,'index_one_based':2,'carrier':self.c.nodes[p['nodes'][0]]};refs += [self.s.ref(path,line=loops[0].lineno),self.s.ref(p['evidence'])]
        elif rid=='ccpH19':
            path='apoly/canonical_comparison_capstone.py';refs.append(self.exact_dict(path,p,self.env(path,new_edges=[{'id':f'ccpP{i:02d}'} for i in range(1,9)])))
        elif rid in {'dccH02','eppH18'}:
            path='apoly/'+('defect_correspondence_relation_atlas' if rid=='dccH02' else 'equivariant_painted_prism_relation_atlas')+'.py';assignment=next(n for n in self.tree(path).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='NEW_HIGHER' for t in n.targets));table=expression(assignment.value,self.env(path));operand=next(x for x in table if x[0]==rid);identifier,name,incidence,status=operand
            refs.append(self.exact_dict(path,p,self.env(path,identifier=identifier,name=name,incidence=incidence,status=status)))
        elif rid.startswith('t141-h-reflect-'):
            source='theory141-reflection-panel.json';path='apoly/theory141_integration.py';i=int(rid.rsplit('-',1)[1]);operand=self.data(source)['cells'][i];native='apoly/theory141_reflection.py';edges=self.env(native)['EDGE_DATA'];pairs={frozenset((s,t)):f't141-e-rel-{j:02d}' for j,(s,t,_,_) in enumerate(edges)}
            expected={'id':rid,'name':operand['name'],'rank':len(operand['cycle']),'status':operand['status'],'incidence':[pairs[frozenset((a,b))] for a,b in zip(operand['cycle'],operand['cycle'][1:]+operand['cycle'][:1])]};require(expected==p,'reflection projection differs');refs += [self.s.ref(source,json_pointer=f'/cells/{i}'),self.s.ref(native,anchor='EDGE_DATA'),self.s.ref(path,line=135,end_line=136)]
        elif rid=='t143-h-cycle-T143-RC-2':
            source='theory143-cycle-search-panel.json';path='apoly/theory143_atlas.py';operand,ref=self.row_at(source,'residual_basis',lambda r:r['id']=='T143-RC-2');refs += [ref,self.exact_dict(path,p,self.env(path,row=operand))]
        elif rid=='t158s-h-octa':
            source='theory158-supplement-reflection-panel.json';operand,ref=self.row_at(source,'overlay',lambda r:r['id']==rid);expected={k:v for k,v in operand.items() if k!='collection'};expected.setdefault('evidence','evidence/Theory158-supplement-reflection-v1.json');require(p==expected and p['fiber']['authority']=='heuristic-only','overlay differs');refs += [ref,self.s.ref('apoly/theory158_supplement_atlas.py'),self.s.ref(p['evidence'])]
        elif rid.startswith('t166-h-interaction-'):
            path='apoly/theory166_publication.py';catalog='apoly/theory166_catalog.py';results=self.env(catalog)['RESULTS'];i=int(rid.rsplit('-',1)[1]);name,indices=literal_assignment(self.tree(path),'interactions','additions')[i-1];operand=[results[j] for j in indices];refs += [self.s.ref(catalog,anchor='RESULTS'),self.exact_dict(path,p,self.env(path,i=i,name=name,indices=indices,result_edges=[f't166-e-result-{j:02d}' for j in range(1,len(results)+1)]))]
        elif rid=='t170-boundary-dilation-2':
            source='theory170-boundary-dilation-comparison-object.json';path='apoly/theory170_publication.py';operand=self.data(source)['dilations'][1];refs += [self.s.ref(source,json_pointer='/dilations/1'),self.exact_dict(path,p,self.env(path,i=2,dilation=operand))]
        elif rid=='t176-e-concept-K8-certificate':
            path='apoly/theory176_publication.py';operand=next(x for x in literal_assignment(self.tree(path),'concepts','atlas_additions') if x[0]=='K8-certificate');ident,name,rank,phase=operand;refs += [self.exact_dict(path,p,self.env(path,ident=ident,name=name,rank=rank,phase=phase,__receipt_resolver__=lambda w:'evidence/Theory176-campaign-publication-synthesis-v1.json' if w==11464 else None)),self.s.ref(p['evidence'])]
        elif rid=='t184-cell-14':
            path='apoly/theory184_publication.py';refs.append(self.exact_dict(path,p,self.env(path,index=14,name='counterfactual-6',incidence=['positive-6','hostile-6','same ranking','opposite check'])))
        elif rid=='t225-benchmark-discrete-lie':
            source='benchmark-clients/manifest-v3.json';path='apoly/theory225_publication.py';entry=self.data(source)['clients'][2];operand=self.data(entry['path']);require(entry['client_id']=='discrete-lie' and entry['digest']==operand['digest'],'client differs');refs += [self.s.ref(source,json_pointer='/clients/2'),self.s.ref(entry['path']),self.exact_dict(path,p,self.env(path,index=3,entry=entry,spec=operand,slug='discrete-lie',node=rid,nid=rid))]
        else:raise ValueError('No complete native declaration binding in bounded pass.')
        if row['collection']=='grammar':extra['all_uninstantiated_slots']=[{'slot':i,'sort':x} for i,x in enumerate(p['input_sorts'])]
        claim={'native_record':p,'native_operand':operand,'operative_scope':SCOPES[rid],**extra}
        if row['collection']=='higher_cells':claim['actual_boundary_roles']=self.boundary(row,p)
        return self.wrap(row,claim,refs,kernel='Theory266-exact-source-exception-binding')

def exception_review(write=False):
    allocation=json.loads((ROOT/'adjudication/theory266/selection-frame-exceptions-v1.json').read_text());ids={r['record_id'] for r in allocation['nonobserver_exceptions']};require(ids==set(SCOPES),'allocation differs '+str(ids^set(SCOPES)))
    rows=[r for r in selected() if r['record_id'] in ids];reader=Reader(rows);out=[]
    for row in rows:
        rid=row['record_id']
        try:
            r=reader.bound(row);r.pop('review_complete',None);r.update(schema='Theory266ExceptionSourceRoleAdvisory-v1',baseline_commit=BASELINE,selected_payload=row['payload'],advisory_decision='supported-source-role',operative_claim=SCOPES[rid],argument=SCOPES[rid],semantic_review_complete=False,mathematical_claim_verified=False,fresh_mathematical_result=False,executable=False,main_adjudication_status='pending',automatic_promotions=0);r['retained_debt'] += [SCOPES[rid]]
        except (ValueError,KeyError,TypeError,IndexError,StopIteration,FileNotFoundError,AttributeError) as error:
            r={'record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':row['payload'],'advisory_decision':'withheld','reason':str(error),'proposed_scope_not_admitted':SCOPES[rid],'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0}
        out.append(r)
    pins={}
    for s in (reader.s,reader.third.s):require(all(s.verify_unchanged().values()),'source changed');pins.update(s.pins)
    summary={'schema':'Theory266ExceptionSourceRoleAdvisorySummary-v1','allocated':len(rows),'counts':dict(Counter(r['advisory_decision'] for r in out)),'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision']=='withheld'],'source_pins':pins,'baseline_commit':BASELINE,'selection_manifest':MANIFEST,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'code_sha256':file_sha(ROOT/'apoly/theory266_bulk_review_exceptions.py'),'mathematical_claims_verified':0,'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:
        path='adjudication/theory266/exception-role-decisions-v1.jsonl.gz';install(path,gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0));summary.update(records=out,records_path=path,records_sha256=file_sha(ROOT/path));install('theory266-bulk-exception-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k not in {'source_pins','records'}},indent=2));return out,summary

def residual_tail(write=False):
    scopes={'T157-SCOPE-05':'Finite Hodge packages do not construct classic-Hodge cycles; explicit scope stop is not a new universal impossibility theorem.','T168-OPEN-SEMISTABLE-ARITHMETIC':'Monodromy and KMS/time data remain without a comparison functor; no identification or external proof supplied.'}
    rows=[r for r in selected() if r['record_id'] in scopes];require(len(rows)==2,'tail allocation differs');reader=FifthTail(rows);records=[]
    for row in rows:
        p,occ=reader.s.selected_occurrence(row);rid=row['record_id']
        if rid=='T157-SCOPE-05':
            source='theory157-interactions-panel.json';path='apoly/theory157_atlas.py';operand=reader.data(source)['scope_stops'][4];refs=[reader.s.ref(source,json_pointer='/scope_stops/4'),reader.exact_dict(path,p,reader.env(path,i=4,stop=operand))]
        else:
            source='theory168-interaction-matrix.json';path='apoly/theory168_publication.py';hits=[(i,r) for i,r in enumerate(reader.data(source)['rows']) if (r['source'],r['target'])==('semistable','arithmetic')];require(len(hits)==1,'interaction ambiguous');i,operand=hits[0];require(operand['status']=='open','interaction changed');refs=[reader.s.ref(source,json_pointer=f'/rows/{i}'),reader.exact_dict(path,p,reader.env(path,row=operand,nid='t168-interaction-semistable-arithmetic'))]
        records.append({'schema':'Theory266ResidualTailSourceRoleAdvisory-v1','record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':p,'source_ref':occ,'support_sources':refs,'native_operand':operand,'kernel_id':'individually-reviewed-residual-source-projection','operative_claim':scopes[rid],'argument':scopes[rid],'advisory_decision':'supported-source-role','retained_debt':[scopes[rid]],'record_role_verified':True,'source_role_review_complete':True,'individually_manually_reviewed':True,'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0})
    require(all(reader.s.verify_unchanged().values()),'source changed');packet={'schema':'Theory266ResidualTailSourceRoleAdvisoryPacket-v1','records':records,'source_pins':reader.s.pins,'baseline_commit':BASELINE,'code_sha256':file_sha(ROOT/'apoly/theory266_bulk_review_exceptions.py'),'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:install('adjudication/theory266/residual-tail-v1.json',json_data(packet))
    print({'residual_tail_source_role_checked':len(records)});return packet

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['exceptions','residual-tail']);p.add_argument('--write',action='store_true');a=p.parse_args();{'exceptions':exception_review,'residual-tail':residual_tail}[a.kind](a.write)
