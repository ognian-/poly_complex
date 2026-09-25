"""Fresh T264 exact-source exceptions and two residual-tail declarations.

Nothing here authorizes mathematical or executable promotion. Unbound cases
are preserved explicitly as withheld, not accepted by a generic template.
"""
import argparse
import ast
import gzip
import json
import re
from collections import Counter
import theory264_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, canonical, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory259_bulk_tail import ThirdTail
from theory261_bulk_tail import FifthTail

SCOPES = {
'ASC-CAMPAIGN':'Historical Works1521-1550 admissibility/curvature campaign attribution with live frontiers; no claim that every Bianchi, Beck-Chevalley, Fano, or painted residual is solved.',
'ATLAS:T127:lean:024':'Exactly the integer polynomial identity 245x^12-490x^6z^6+245z^12=245(x^6-z^6)^2. This is not a geometric discriminant theorem; no Lean build replay.',
'CNL-GRADIENT-PROOF-PATH-00003':'Chosen C5 contraction gradient path [0,4] -> [4], positive sign and first-variable monomial quotient retained; not a canonical contraction.',
'CNL-GRADIENT-PROOF-PATH-00015':'Chosen C5 contraction gradient path [3,4] -> [3], negative sign and third-variable monomial quotient retained; not a canonical contraction.',
'P13722':'BuildWordSupportAtlas is a typed finite-boundary schema; requires actual facet composites and retains carrier/domain/orientation/source/history. No generic executable atlas constructor supplied.',
'P13726':'DifferentialFamily-to-TransferWallPacket stratification is a finite-sampled native signature, not an all-parameter classification or executable constructor from an unspecified differential family.',
'P13734':'Weyl-chamber/BST-insertion to Cambrian-fibre finite signature; same output sort does not supply the chamber/insertion comparison on arbitrary objects.',
'P13741':'Heuristic proof-forest ranking from support-spectral metadata; ordering has no proof authority.',
'P13747':'A named native-checker gate still requires actual receiver-local checking; its ProvedRelationOrResidual output label does not make promotion automatic.',
'P6235':'Rational-to-integral Saturate signature requires Smith data and retains finite-index residual; it does not produce saturation from a rational span alone.',
'P6239':'BaseChange/Receiver commutation is conditioned on the actual projection-formula square; storing its witness string is not constructing the square.',
'P6241':'Saturate/Receiver relation requires integral pairing data, not merely a rational rank or Gram label.',
'P6880':'FoldedEMLDAG has recorded arity3 but only two declared inputs; preserve the malformed nonexecuting archival signature and analytic-to-categorical adapter debt.',
'SEG-A2-DEFORMATION':'Historical Works1616-1620 A2 equivariant deformation bridge attribution; no arbitrary singular-family transport or new proof.',
'SEG-NODAL-BRANCHING':'Historical Works1621-1626 nodal branching/torsorial atlas attribution; branch and torsor data are not erased by the summary status.',
'T111:Q5:T110-OPEN-WORK2:T110-OPEN-N14CHOICE':'Heuristic Q5 route joining Work2 obstruction and N14 choice; equal rank is not carrier identity and no cyclic action/native receiver is inferred.',
'T229-HALO-LITERATURE-CHALLENGE':'Historical source-conditioned challenge packet, with four proposed attacks and explicit parity/inertia/exceptional/completed-limit guards; all standing obligations remain open.',
'T239-MACRO-02':'Bounded blowup-comparison-chain anti-unification on the named Tate client remains proposal-only; no general blowup theorem or automatic grammar registration.',
'T240-HALO-03':'Historical same-collision LMHS advance with algebraic specialization, filtered regulator residue and same-receiver Chow/nearby square still unproved.',
'T243-SUCCESSOR-03':'Historical request for explicit nonline divisors at 48 remaining Fermat-surface character addresses and their native global lift; request is not a producer.',
'TOK-NEW-THEOREM-00003':'Historical attribution to the finite Stanley-Reisner Taylor ETP construction; Taylor carrier is generally nonminimal and no new reconstruction is claimed.',
'dffH01':'Euler boundary/flag square with its actual ordered three-edge boundary; determinant/Euler observer data are not arbitrary native equivalences.',
'dffH03':'Derived-composition filtration boundary; cohomological/filtration hypotheses persist and boundary registration is not a general filler.',
'dffH08':'Ramified completed pro-square with actual four-edge boundary; completion/ramification and inverse-limit comparison guards persist.',
'dffH11':'Relative Morse composition boundary with two named arrows; no unguarded global Morse transport.',
'kcn-h7':'Nonlinear-presentation seam retains its open-two-routes status; a common rank4 boundary is not a shared-coupling nonlinear response filler.',
'sorH05':'Transverse/excess exterior-fold fork retains separate transversality and excess branches; same endpoint labels do not identify branch hypotheses.',
'sorH12':'Guarded Fisher-to-Kahler port retains coefficient, metric, native realization and off-diagonal response debt; Fisher data alone are insufficient.',
't140-h-root-period':'Root-factorization and second-jet-adapter edges06/08 at their native declared authority; this ordered cell is not arbitrary filtered period comparison.',
't155-winding':'Integer winding/affine-weight local three-point search overlay with braid exponent, affine translation and kernel/orientation residuals; not a global categorical lift.',
't158s-h-ineq':'Rankless heuristic inequality-contradiction horn on minimum-curve and categorical-gap operands; no dimension, contradiction theorem, or filler inferred.',
't168-h-interaction-affine-search':'Native finite affine/search interaction row with both lane incidences; no universal functor or geometric naturality supplied.',
't168-h-interaction-tree-arithmetic':'Typed-proposal tree/arithmetic interaction row; status remains proposal, not an arithmetic realization of tree transfer.',
't168-nerve-cube-hodge-f0-1':'Actual finite Hodge cube face with four ordered quotient/extension arrows; not an arbitrary derived or geometric naturality theorem.',
't168-nerve-cube-search-f1-0':'Actual finite paid-observation cube face; metadata commutation has no geometric proof-transfer authority.',
't170-boundary-dilation-4':'Bost-Connes ambient crossed-product/full-corner boundary declaration with corner complement or escaping cutoff states retained; finite isometry defect is not erased.',
't170-tree-client-square':'Native-K6 to stored-search-signature observer square has explicit no-proof-transfer authority; matching signature is not transfer of an A-infinity proof.',
't184-cell-11':'Positive/hostile counterfactual pair3 has same ranking and opposite checker outcome; descriptor is not a fresh hostile experiment.',
't184-cell-12':'Positive/hostile counterfactual pair4 has same ranking and opposite checker outcome; descriptor is not a fresh hostile experiment.',
't224-e-benchmark-4':'Historical v2 condensed-perfectoid halo membership retains four hard obligations; reflects=true is not theorem reflection or discharge.',
't225-e-benchmark-1':'Historical v3 classical-Hodge halo membership retains three hard obligations; no cycle-class/global-span/filtered-period construction follows.',
't228-benchmark-discrete-lie':'Historical v6 discrete-Lie client carrier declares chain, measurable-boundary, apartment and covolume/arithmeticity debt; registration is not a realization.',
't248-e-bridge-t247-client-explicit-t248-client-relative':'Guarded inheritance from fixed explicit to selected relative Hodge client, explicitly not identification; ordered split pencil, Q coefficients, constant-unit zero-boundary and graph/blowup guards retained.',
}


class Reader(FifthTail):
    def __init__(self,rows):
        super().__init__(rows); self.third=ThirdTail(rows)

    def bound(self,row):
        rid=row['record_id']
        if rid.startswith(('CNL-GRADIENT-','sorH','dffH','kcn-h')):
            result=self.third.adjudicate(row)
            result['retained_claim']['operative_scope']=SCOPES[rid]
            return result
        if rid.startswith(('t168-h-interaction-','t168-nerve-cube-')):
            result=super().adjudicate(row)
            result['retained_claim']['operative_scope']=SCOPES[rid]
            return result
        p,occ=self.s.selected_occurrence(row); refs=[occ]; operand=None;extra={}
        literals={'ASC-CAMPAIGN':'admissibility_curvature_promoted_atlas',
            'SEG-A2-DEFORMATION':'stratified_extension_promoted_atlas',
            'SEG-NODAL-BRANCHING':'stratified_extension_promoted_atlas',
            't140-h-root-period':'theory140_integration'}
        if rid in literals:
            path='apoly/'+literals[rid]+'.py';refs.append(self.exact_dict(path,p))
            for w in p.get('works',[]):
                wp=f'work-{w}.md'; require(re.search(rf'^#\s*Work\s+{w}\b',self.s.text(wp),re.M),'Work header changed');refs.append(self.s.ref(wp))
        elif rid=='ATLAS:T127:lean:024':
            path='apoly/theory127_integration.py';source='evidence/Theory127-formal-hostile-assurance-v1.json'
            name=self.data(source)['formal_statements'][24];require(name=='discriminant_factorization','formal slot changed')
            refs += [self.s.ref(source,json_pointer='/formal_statements/24'),self.exact_dict(path,p,self.env(path,index=24,name=name))]
            lean='env-lean/EnvLean/Theory127Core.lean'
            statement='theorem discriminant_factorization (x z : ℤ) :\n    245*x^12 - 490*x^6*z^6 + 245*z^12 = 245*(x^6-z^6)^2 := by ring'
            require(statement in self.s.text(lean),'actual theorem differs');refs.append(self.s.ref(lean,line=65,exact_text=statement));operand=statement
        elif rid.startswith('P137'):
            path='apoly/theory173_publication.py';fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=='grammar_schema_rows')
            table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            operand=next(r for r in table if 'T173'+r[0]==p['name']);name,inputs,output,status=operand
            guards=literal_assignment(self.tree(path),'guards','grammar_rows')
            env=self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,
                __receipt_resolver__=lambda w:'evidence/Theory173-combined-integration-synthesis-v1.json' if w==10776 else None)
            refs += [self.exact_dict(path,p,env,omit_id=True),self.s.ref(p['evidence'])]
        elif rid=='P6235':
            source='theory149-interaction-calculus-panel.json';path='apoly/theory149_atlas.py';native='apoly/typed_interactions.py'
            operand,ref=self.row_at(source,'rules',lambda r:r['name']=='Saturate')
            require('rule("Saturate", ("RationalLattice",), "IntegralLattice", ("Smith-data",), "creates-index-residual")' in self.s.text(native),'Saturate signature changed')
            refs += [ref,self.s.ref(native,line=146),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
        elif rid in {'P6239','P6241'}:
            source='theory149-interaction-calculus-panel.json';path='apoly/theory149_atlas.py';native='apoly/typed_interactions.py'
            rel,left,witness=('commutes-with','BaseChange','projection-formula square') if rid=='P6239' else ('requires','Saturate','integral pairing data')
            operand,ref=self.row_at(source,'relations',lambda r:(r['relation'],r['left'],r['right'])==(rel,left,'Receiver'))
            require(f'RuleRelation("{rel}", "{left}", "Receiver", "{witness}")' in self.s.text(native),'relation changed')
            field={**operand,'residual':DeclaredFields(operand['residual'])} if isinstance(operand.get('residual'),dict) else operand
            refs += [ref,self.s.ref(native,line=153 if rid=='P6239' else 155),self.exact_dict(path,p,self.env(path,relation=DeclaredFields(field)),omit_id=True)]
        elif rid=='P6880':
            source='theory152-interactions-panel.json';path='apoly/theory152_atlas.py';data=self.data(source)
            operand=next(r for r in data['strict']+data['relaxed'] if 'T152Route'+r['name']==p['name'])
            require(p['arity']==3 and len(p['input_sorts'])==2 and p['semantic_executable'] is False,'arity guard changed')
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)]
            extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
        elif rid=='t155-winding':
            refs += [self.exact_dict('apoly/theory155_search.py',{**p,'collection':'nodes'}),self.s.ref('apoly/theory155_atlas.py',line=238)]
        elif rid.startswith('T111:Q5:'):
            source='theory111-search-routes.jsonl';entries=self.data(source)
            hits=[(i,x) for i,x in enumerate(entries) if x['id']==rid];require(len(hits)==1,'Q5 source ambiguous');i,operand=hits[0]
            expected={'id':rid,'role':'Theory111 reflective Q5','status':'candidate-retained','route':operand['route'],
                'guards':operand['guards']+['heuristic-only','native receiver required'],'base_records':operand['base_records']}
            require(expected==p and operand['authority']=='heuristic-only','Q5 projection differs')
            require(operand['base_records']==['T110-OPEN-WORK2','T110-OPEN-N14CHOICE'],'base residual identities differ')
            path='apoly/theory111_closure.py'
            publisher=self.s.text(path)
            require('base_route' not in operand and '**({"base_route": row["base_route"]}' in publisher and '{"base_records": row["base_records"]})' in publisher,'conditional publication branch differs')
            refs += [self.s.ref(source,line=i+1),self.s.ref(path,line=281,end_line=294),self.s.ref('apoly/theory111_search.py',line=121)]
        elif rid=='TOK-NEW-THEOREM-00003':
            source='evidence/Toric-observer-Kan-independent-reconstruction-v1.json';data=self.data(source)
            operand=data['new_theorems']['SR_Taylor_ETP'];require(operand=='Taylor lcm cells give d^2=0 for arbitrary finite SR monomial generators','Taylor declaration changed')
            require(self.c.nodes['tok-P1031']['carrier']=='StanleyReisnerTaylorETP' and self.c.nodes['tok-P1025']['carrier']=='ToricObserverKanFormalSpine','native nodes changed')
            expected={'id':rid,'evidence':source,'nodes':['tok-P1031','tok-P1025'],'role':'new-theorem',
                'status':'score-free-independently-promoted','witness':'StanleyReisnerTaylorETP','works':[2145,2146]}
            require(p==expected,'Taylor route projection differs')
            native='apoly/toric_observer_kan_promoted_atlas.py';text=self.s.text(native)
            require('"StanleyReisnerTaylorETP", "GKZFoldCovarianceResidual"' in text and 'name, (carrier[name], formal_node)' in text,'theorem route constructor changed')
            note='toric-observer-kan-independent-reconstruction.md';require('The price is nonminimality' in self.s.text(note),'Taylor nonminimality guard absent')
            refs += [self.s.ref(source,json_pointer='/new_theorems/SR_Taylor_ETP'),self.s.ref(native,line=425),self.s.ref(native,line=493),self.s.ref(note,line=84,end_line=101),self.s.ref('work-2145.md'),self.s.ref('work-2146.md')]
        elif rid=='t158s-h-ineq':
            source='theory158-supplement-reflection-panel.json';operand,ref=self.row_at(source,'overlay',lambda r:r['id']==rid)
            expected={k:v for k,v in operand.items() if k!='collection'};expected.setdefault('evidence',p['evidence'])
            require(expected==p and p['fiber']['authority']=='heuristic-only' and 'rank' not in p,'rankless overlay changed')
            refs += [ref,self.s.ref('apoly/theory158_supplement_atlas.py',line=242),self.s.ref(p['evidence'])]
        elif rid in {'t170-boundary-dilation-4','t170-tree-client-square'}:
            source='theory170-boundary-dilation-comparison-object.json';path='apoly/theory170_publication.py';data=self.data(source)
            if rid.endswith('-4'):
                operand=data['dilations'][3];env=self.env(path,i=4,dilation=operand);pointer='/dilations/3'
            else:
                indexed=[(i,x) for i,x in enumerate(data['three_automata']['observer_squares']) if 't170-'+x['id']==rid]
                require(len(indexed)==1,'square ambiguous');i,operand=indexed[0];env=self.env(path,square=operand);pointer=f'/three_automata/observer_squares/{i}'
            refs += [self.s.ref(source,json_pointer=pointer),self.exact_dict(path,p,env)]
        elif rid.startswith('t184-cell-'):
            index=int(rid.rsplit('-',1)[1]);pair=index-8;require(pair in {3,4},'allocation differs')
            name=f'counterfactual-{pair}';incidence=[f'positive-{pair}',f'hostile-{pair}','same ranking','opposite check']
            operand={'pair':pair,'incidence':incidence};path='apoly/theory184_publication.py'
            refs.append(self.exact_dict(path,p,self.env(path,index=index,name=name,incidence=incidence)))
        elif rid.startswith(('t224-e-benchmark-','t225-e-benchmark-','t228-benchmark-')):
            n=int(rid[1:4]);version=n-222;index=4 if n==224 else 1 if n==225 else 3
            source=f'benchmark-clients/manifest-v{version}.json';path=f'apoly/theory{n}_publication.py';entry=self.data(source)['clients'][index-1]
            operand=self.data(entry['path']);slug=entry['client_id'];node=f't{n}-benchmark-{slug}'
            require(entry['digest']==operand['digest'],'immutable client differs')
            refs += [self.s.ref(source,json_pointer=f'/clients/{index-1}'),self.s.ref(entry['path'])]
            if n==228:
                env=self.env(path,slug='benchmark-'+slug,name=entry['client_id'],status='stable-hard-state-open',carrier=entry['path'],rank=5,lineage='theory228-benchmark')
                base={k:v for k,v in p.items() if k!='features'}
                require(p['features']==[[r['id'] for r in operand['hard_obligations']]],'nested client feature projection differs')
                refs += [self.exact_dict(path,base,env),self.s.ref(path,line=349,end_line=353)]
            else: refs.append(self.exact_dict(path,p,self.env(path,index=index,entry=entry,spec=operand,slug=slug,node=node,nid=node)))
        elif rid.startswith('T229-HALO-'):
            source=p['evidence'];operand=self.data(source)
            expected={'id':rid,'role':'benchmark-halo','status':'hard-state-open','evidence':source,'route':[operand['id'],operand['role']],'authority':'manual-advisory','residual':'standing obligations remain open'}
            require(p==expected,'packet projection differs');refs += [self.s.ref(source),self.s.ref('apoly/theory229_publication.py',line=326)]
        elif rid=='T239-MACRO-02':
            source='theory239-adjudication.json';decision=self.data(source)['macro_adjudications'][1]
            search='theory239-search.json';operand,ref=self.row_at(search,'macro_rule_candidates',lambda r:r['id']==decision['macro_id'])
            expected={'id':rid,'role':'Hodge-macro-proposal-adjudication','status':decision['manual_decision'],'evidence':source,
                'route':[decision['macro_id']]+[f"{r['first']}->{r['second']}" for r in operand['instances']],
                'authority':'proposal','residual':['bounded support only','automatic registration false']}
            require(expected==p,'macro projection differs');refs += [self.s.ref(source,json_pointer='/macro_adjudications/1'),ref,self.s.ref('apoly/theory239_publication.py',line=562)]
        elif rid=='T240-HALO-03':
            source='theory240-halo.json';operand=self.data(source)['clients'][0]['obligations'][2]
            expected={'id':rid,'role':'benchmark-halo','status':operand['conditioned_status'],'evidence':source,'route':[operand['id']],
                'authority':'manual-advisory','residual':[operand['remaining']]}
            require(p==expected,'halo projection differs');refs += [self.s.ref(source,json_pointer='/clients/0/obligations/2'),self.s.ref('apoly/theory240_publication.py')]
        elif rid=='T243-SUCCESSOR-03':
            source='theory243-synthesis.json';path='apoly/theory243_publication.py';operand=self.data(source)['successor_frontier'][2]
            refs += [self.s.ref(source,json_pointer='/successor_frontier/2'),self.exact_dict(path,p,self.env(path,i=3,text=operand,item=operand,rid=rid))]
        elif '-e-bridge-' in rid:
            path='apoly/theory248_publication.py';require((p['source'],p['target']) in literal_assignment(self.tree(path),'bridges','atlas_bundle'),'bridge absent')
            operand,ref=self.s.by_id('atlas-deltas/theory247/atlas/nodes.jsonl','nodes')[p['source']]
            refs += [ref,self.exact_dict(path,p,self.env(path,source=p['source'],target=p['target']))]
        else:
            raise ValueError('No complete native declaration binding in this bounded pass; preserve without admission.')
        if row['collection']=='grammar': extra['all_uninstantiated_slots']=[{'slot':i,'sort':x} for i,x in enumerate(p['input_sorts'])]
        claim={'native_record':p,'native_operand':operand,'operative_scope':SCOPES[rid],**extra}
        if row['collection']=='higher_cells': claim['actual_boundary_roles']=self.boundary(row,p)
        return self.wrap(row,claim,refs,kernel='Theory264-exact-source-exception-binding')


def exception_review(write=False):
    packet=json.loads((ROOT/'adjudication/theory264/selection-frame-exceptions-v1.json').read_text())
    ids={r['record_id'] for r in packet['nonobserver_exceptions']};require(ids==set(SCOPES),'exception allocation changed')
    rows=[r for r in selected() if r['record_id'] in ids];reader=Reader(rows);out=[]
    for row in rows:
        rid=row['record_id']
        try:
            r=reader.bound(row);r.pop('review_complete',None)
            r.update(schema='Theory264ExceptionSourceRoleAdvisory-v1',baseline_commit=BASELINE,
                selected_payload=row['payload'],advisory_decision='supported-source-role',
                operative_claim=SCOPES[rid],argument=SCOPES[rid],semantic_review_complete=False,
                mathematical_claim_verified=False,fresh_mathematical_result=False,
                executable=False,main_adjudication_status='pending',automatic_promotions=0)
            r['retained_debt'] += [SCOPES[rid]]
        except (ValueError,KeyError,TypeError,IndexError,StopIteration,FileNotFoundError,AttributeError) as error:
            r={'record_id':rid,'collection':row['collection'],'payload_sha256':row['payload_sha256'],
               'selected_payload':row['payload'],'advisory_decision':'withheld','reason':str(error),
               'proposed_scope_not_admitted':SCOPES[rid],'mathematical_claim_verified':False,
               'main_adjudication_status':'pending','automatic_promotions':0}
        out.append(r)
    pins={}
    for s in (reader.s,reader.third.s):
        require(all(s.verify_unchanged().values()),'source changed');pins.update(s.pins)
    summary={'schema':'Theory264ExceptionSourceRoleAdvisorySummary-v1','allocated':len(rows),
        'counts':dict(Counter(r['advisory_decision'] for r in out)),
        'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision']=='withheld'],
        'source_pins':pins,'baseline_commit':BASELINE,'selection_manifest':MANIFEST,
        'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'code_sha256':file_sha(ROOT/'apoly/theory264_bulk_supplements.py'),
        'mathematical_claims_verified':0,'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write:
        path='adjudication/theory264/exception-role-decisions-v1.jsonl.gz'
        install(path,gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0))
        summary.update(records=out,records_path=path,records_sha256=file_sha(ROOT/path))
        install('theory264-bulk-exception-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k not in {'source_pins','records'}},indent=2));return out,summary


def residual_tail(write=False):
    ids={'T221-RESIDUAL-BENCHMARK-3','T221-RESIDUAL-BENCHMARK-5'}
    rows=[r for r in selected() if r['record_id'] in ids];require(len(rows)==2,'tail allocation changed')
    reader=FifthTail(rows);out=[]
    claims={3:('All-degree join and Mobius/representation factor formula remain missing.','A bounded degree-four discriminant factor is not a standard-invariant comparison.'),
            5:('Off-diagonal response and nonlinear moment correspondence remain missing.','A Gram response wall and root-cut residual do not provide a native categorical response map.')}
    for row in rows:
        p,occ=reader.s.selected_occurrence(row);i=int(row['record_id'].rsplit('-',1)[1])
        source='theory221-benchmarks.json';operand=reader.data(source)['lanes'][i-1];path='apoly/theory221_publication.py'
        ref=reader.exact_dict(path,p,reader.env(path,row=operand,index=i));require(p['kernel']==operand['native_missing'],'residual changed')
        claim,debt=claims[i]
        out.append({'schema':'Theory264ResidualTailSourceRoleAdvisory-v1','record_id':row['record_id'],
            'collection':row['collection'],'payload_sha256':row['payload_sha256'],'selected_payload':p,
            'source_ref':occ,'support_sources':[reader.s.ref(source,json_pointer=f'/lanes/{i-1}'),ref],
            'native_operand':operand,'kernel_id':'individually-reviewed-residual-source-projection',
            'operative_claim':claim,'argument':claim+' '+debt,'advisory_decision':'supported-source-role',
            'retained_debt':[debt],'record_role_verified':True,
            'source_role_review_complete':True,'individually_manually_reviewed':True,
            'mathematical_claim_verified':False,'main_adjudication_status':'pending','automatic_promotions':0})
    require(all(reader.s.verify_unchanged().values()),'source changed')
    packet={'schema':'Theory264ResidualTailSourceRoleAdvisoryPacket-v1','records':out,
        'source_pins':reader.s.pins,'baseline_commit':BASELINE,'code_sha256':file_sha(ROOT/'apoly/theory264_bulk_supplements.py'),
        'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'automatic_promotions':0,'main_adjudication_status':'pending'}
    if write: install('adjudication/theory264/residual-tail-v1.json',json_data(packet))
    print({'residual_tail_source_role_checked':len(out)});return packet


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('kind',choices=['exceptions','residual-tail']);parser.add_argument('--write',action='store_true')
    args=parser.parse_args();{'exceptions':exception_review,'residual-tail':residual_tail}[args.kind](args.write)
