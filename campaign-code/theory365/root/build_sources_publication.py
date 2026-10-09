import json,hashlib,re
from copy import deepcopy
from pathlib import Path
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def smallpin(p):return{k:v for k,v in pin(p).items()if k!='bytes'}
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
sources=[]
def add_source(row):
 q=deepcopy(row);sources.append(q)
 def verify_refs(v):
  if isinstance(v,dict):
   if isinstance(v.get('path'),str)and isinstance(v.get('sha256'),str):assert pin(v['path'])['sha256']==v['sha256'],v['path']
   for a in v.values():verify_refs(a)
  elif isinstance(v,list):
   for a in v:verify_refs(a)
 verify_refs(q)
for row in read('campaign-code/theory365/higher-history/source-pins-v1.json')['sources']:add_source(row)
for row in read('campaign-code/theory365/geometry/source-selection-v1.json')['selected']:add_source(row)
for row in read('campaign-code/theory365/geometry/source-selection-snc-addendum-v1.json')['rows']:
 q=deepcopy(row);q['primary']=pin(q['path']);q['excerpt']=pin(q.pop('passage_path'));assert q['excerpt']['sha256']==q.pop('passage_sha256');add_source(q)
clock=read('campaign-code/theory365/clock-object/source-physical-pins-v1.json')
for row in clock['sources']:add_source(dict(primary=row,authority='Pinned clock primary bytes; selected proof spans in source-reader manifest',automatic_promotions=0))
for row in clock['anchors']:
 p=Path(row['path']);raw=b''.join(p.read_bytes().splitlines(keepends=True)[row['line_start']-1:row['line_end']]);assert hashlib.sha256(raw).hexdigest()==row['span_sha256'];add_source(dict(primary=pin(row['path']),selected_anchor=row,automatic_promotions=0))
extra=[
('2610.05892','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex',346,373,'DVRminorlength and finite Nygaard specialization guards; no positive-dimensional formal scheme supplied'),
('2610.05892','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex',551,568,'Finite cutoff and actualprismatic specialization obligations'),
('2609.12033','../poly-assist/sources/arxiv/2609.12033/source/main.tex',292,330,'Moment signs and involution; closed periodic p changes fixed locus'),
('2609.12033','../poly-assist/sources/arxiv/2609.12033/source/main.tex',369,411,'Spin/pi1 conditions before Floer criterion'),
('2609.12033','../poly-assist/sources/arxiv/2609.12033/source/main.tex',429,454,'Curvature-square printed formula qualified by full left/right A-infinity relation'),
('2609.32370','../poly-assist/sources/arxiv/2609.32370/source/Bossoto-Gatse-Mabiala.tex',292,348,'Twisted differential and ordinary unital Leibniz guard; no flat integral wrap2 local system'),
('2609.22737v1','../poly-assist/sources/arxiv/2609.22737v1/source/KV-affineCY.tex',875,956,'MultiRees logCY mechanism; dependent rank1 CM7 valuation not logCY')]
for i,(pid,p,a,b,guard)in enumerate(extra):
 raw=b''.join((R/p).read_bytes().splitlines(keepends=True)[a-1:b]);ep='campaign-code/theory365/root/source-spans/'+str(i)+'.tex';q=R/ep;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_bytes(raw)
 add_source(dict(paper_id=pid,primary=pin(p),start_line=a,end_line=b,excerpt=pin(ep),receiver_guard=guard,authority='Root physically read primary passage; receiver proof independent',automatic_promotions=0))
old=read('theory364-source-context-manifest-v1.json')
primarypaths=[]
def findprim(v):
 if isinstance(v,dict):
  for k,a in v.items():
   if k in ('primary','physical_primary','full_source','source')and isinstance(a,dict)and'path'in a:primarypaths.append(a['path'])
   findprim(a)
 elif isinstance(v,list):
  for a in v:findprim(a)
findprim(sources)
write('theory365-source-context-manifest-v1.json',dict(schema='Theory365AppendOnlySourceContext-v1',parent_manifest=pin('theory364-source-context-manifest-v1.json'),retained_parent_primary_paths=old['retained_parent_primary_paths']+old['selected_current_primary_paths'],new_sources=sources,new_primary_paths=list(dict.fromkeys(primarypaths)),current_selected_source_entries=len(sources),selected_current_primary_paths=len({str((R/p).resolve())for p in primarypaths}),count_boundary='Selected rows/spans include necessary reused foundations; not independent new papers or training samples',root_receiver_reviews=[pin('theory365-main-integration.md')],adjudicated_by='root',automatic_promotions=0,mirrors_read_only=True,source_paper_theorems_are_not_receiver_maps=True))
cards=deepcopy(read('theory364-external-sourcecards-v1.json'));cards.update(schema='Theory365ReviewedExternalSourceCards-v1',parent_inventory=pin('theory364-external-sourcecards-v1.json'),root_receiver_review=pin('theory365-main-integration.md'),selected_source_manifest=pin('theory365-source-context-manifest-v1.json'),source_reader_packet=pin('campaign-code/theory365/clock-object/manifest-v1.json'),activation_review_pending=False,adjudicated_by='root')
for pid,title,p,op,guard in [
('1210.3921','Ley Swan density Stein operator','campaign-code/theory365/clock-object/sources/ley-swan-LS12ECP.tex','Use density logarithmic derivative on compact support; root separately reconstructs arbitrary-probability distributional uniqueness.','Actual positive smooth density and open half-line; paper absolutely-continuous-law premises do not automatically include singular measures.'),
('2502.10483','Finite Gamma quotient FoxH Mellin definition','campaign-code/theory365/clock-object/sources/positive-foxh-primary.tex','Use the literal finite Gamma quotient and its Mellin contour/strip premises; root actual pole proof rejects a finite quotient for this clock.','Finite parameters, honest common strip and declared scaling; positive mixtures/infinite families remain separate.')]:
 anchors=[a for a in clock['anchors']if Path(a['path']).resolve()==(R/p).resolve()]
 cards['cards'].append(dict(id='t365-external-'+pid,name=title,paper_id=pid,collection='reviewed-external-source-card',text=title+' '+op+' Guard: '+guard,source_ref=pin(p),selected_passages=[],selected_primary_anchors=anchors,operation=op,guards=[guard,'Actual receiver-local proof required; no source-card cast'],receiver_adapter_obligation='Bind actual density/domain or Gammaquotient/strip before use',input_sort='SourceCard',executable=False,semantic_executable=False,authority='Pinned primary mechanism; root local proof separate',automatic_promotions=0))
cards['card_count']=len(cards['cards']);assert cards['card_count']==11
write('theory365-external-sourcecards-v1.json',cards)
book=read('theory365-discovery-candidates-v2.json');adj=read('theory365-commitment-adjudication-v1.json');proof='theory365-main-integration.md'
guards=['Actual receiver, coefficient, field, grading, orientation, variance, branch, effectivity and state/domain marks retained','Root written/independent/source/computational/Lean authority distinct','SourceCard never supplies an actual receiver or native input; automatic_promotions=0','Broad original questions partial; finite arithmetic ports execute only literal rational results']
components=[];schemas=[]
for i,f in enumerate(book['facets']):
 slug=f['facet_id'][5:];c=dict(slug=slug,parent_slug='question-'+f['parents'][0],title=f['current_local_result'],proof=f['root_written_proof']['path'],debt='; '.join(f['remaining_operands']),relation_kind='root-reviewed-scoped-receiver-discovery',adjudicated_by='root',automatic_promotions=0,metadata=dict(authority='Bounded written local mathematics or explicitly partial/conditional investigation; separate exact controls',semantic_executable=False,facet_id=f['facet_id'],status='partial',guards=f['guards']));components.append(c)
 schemas.append(dict(name='WrittenFacet'+str(i+1),inputs=['LiteralReceiver365_'+str(i+1),'RetainedGuards365_'+str(i+1)],output='ScopedWrittenResult365_'+str(i+1),proof=c['proof'],guards=f['guards'],executor=None))
for i,r in enumerate(adj['rows']):components.append(dict(slug='question-'+r['commitment_id'],parent_slug='question-'+r['commitment_id'],title=r['question'],proof='theory365-commitment-adjudication-v1.json',debt=r['exact_missing_operand'],relation_kind='guarded-fresh-source-investigation',adjudicated_by='root',automatic_promotions=0,metadata=dict(authority='Full original research question with fresh receiver/primary-source guard pass',semantic_executable=False,status='partial',commitment_id=r['commitment_id'],question_context=pin('theory365-question-context-v1.json'),question_context_pointer='/rows/'+str(i))))
native=[('marked-gem-map-metric-arithmetic','MarkedSamplingArithmeticInput365','MarkedGEMMapMetricArithmetic365','marked_sampling'),('original-graph-local-metric-arithmetic','OriginalGraphLocalMetricArithmeticInput365','OriginalGraphLocalMetricArithmetic365','graph_metric'),('original-clock-variational-arguments-arithmetic','OriginalClockVariationalArgumentsInput365','OriginalClockVariationalArguments365','variational_arguments')]
for name,ins,out,fn in native:
 components.append(dict(slug=name,parent_slug='original-clock-gem-density',title='Exact literal rational '+name,proof='campaign-code/theory365/clock-object/exact_local_ports.py',debt='Analytic/stochastic/geometric parent maps and independent expected goal required',relation_kind='reviewed-finite-native-arithmetic',adjudicated_by='root',automatic_promotions=0,metadata=dict(authority='Finite rational arithmetic only; expected goal checked literally',semantic_executable=True,input_sort=ins,output_sort=out,analytic_proofs_executed=False,automatic_promotions=0)))
 schemas.append(dict(name=name,inputs=[ins],output=out,proof='campaign-code/theory365/clock-object/exact_local_ports.py',guards=['Exact envelope input_sort/packet/expected_goal','Q literals; actual positive-domain/marking/branch/arity guards','No analytic theorem or inferred stochastic law'],executor='theory365_services:'+fn))
coords=[]
for slug,carrier,values,labels,meaning,guard in [
('embedded-lattice-indices','ActualCompactMarkedH1',[243,243,3,19683],['L','R','sum','intersection'],'Distinct embedded integral eigen/root lattices','Abstract lattice vectors are not geometric surfaces'),
('cm7-middle-tensor-dimensions','ActualPrimitiveCM7',[6,90,1860,44730,1172556],['two','four','six','eight','ten'],'Galois-balanced rational Hodge tensor dimensions','Named K7 carrier; not standing329/octic/KS maps'),
('full-deck-blowup-betti','ActualFull81DeckCommonResolution',[34,10,44,87165,174329],['even','odd','total','optionalN','optionalHermiteDegree'],'Blowup motive bounds','Q Artin factors retained; canonical projector does not need optional repair'),
('three-star-dual-norms','ActualOriginalWork2ThreeStar',[8,8,8,14,14,14,18],['a','b','c','ab','ac','bc','abc'],'Seven actual integral dual cuts','Uniform sixleafmass eachstar; arbitrary18unequal/global remains'),
('native-twist-cohomology','OriginalTruncatedCubicalXi0Twist',[0,0,0,81],['H0','H1','H2','H3'],'Exact torsionfree integral cohomology ranks','Auxiliary C4 not added original cell; wrap2 notflatlocal system'),
('native-twist-ranks','AuxiliaryT4Xi0Twist',[81,243,243,81],['D0','D1','D2','auxD3'],'Actual auxiliary integral differential ranks','All nonzero Smith factors1; native stopsdegree3'),
('global-route-inventory','Actual376Boxes',[14592,58368,1215],['branches','corners','originalcells'],'Whole actual route/prism inventory','Chosen-force one-way maps; not initialized-machine theorem'),
('central-cover-derived-homology','ActualHeisCentralKillingCoefficient',[1,1,0,0],['H0','H1','H2','H3'],'Derived central-cover integral homology','Not ordinary untwisted3torus homology'),
('CM7-central-cusp','ActualCM7TripleRees',[3,6,0],['delta','genericH1','centralH1'],'Flat proper irreducible central degeneration losesH1','Dependent scaled rank1valuations; no unchanged smooth Hodge compiler'),
('Frobenius-odd-mod3','ActualF2sTMod3Milnor',[2,1,1],['degree1scalar','degree2scalar','iteratedsymbolresidue'],'Shared oddFrobenius graded scalars','Characteristic2,mod3,tthenstameorder; imperfectfield')]:
 coords.append(dict(slug=slug,carrier=carrier,coefficient='Z',kind=meaning,values=values,axes=[dict(name='retained-coordinate',labels=labels)],scope=guard,proof=proof))
links=[('fermat-integral-deck-gluing-question','full-deck-same-affine-SNC-question','Embedded lattice distinction and same-open resolution provide an integral/native comparison question'),('primitive-cyclotomic-genus3-question','CM7-triple-Rees-degeneration-question','Actual new smooth CM carrier has an explicit flat degeneration that loses H1'),('original-selected-total-variation-question','clock-channel-cb-approximation-question','Same actual law bounds amplify to all normal ancillas without entropy continuity'),('finite-FoxH-pole-multiplicity-question','log-analytic-Mellin-effective-evaluator-question','Finite quotient obstruction redirects constructive evaluators toward logterms and mixtures'),('original-cubical-exterior-question','full-native-twisted-cohomology-question','Literal native cup/signs supply a new exact integral coefficient complex'),('free-Magnus-history-question','smooth-flat-germ-observer-obstruction-question','Faithful ordered history and smooth germ equality require different observers'),('all-branch-constraint-variance-question','full-field-energy-metric-question','Actual global recorder maps carry constraint and energy guards with different variance'),('closed-periodic-moment-Floer-question','original-cubical-global-prism-projection-question','Actual geometry supplies carriers; Floer and faithful originalpoly realization remain missing')]
spec=dict(schema='Theory365RootPublicationSpecification-v1',title='Primitive CM7 and full-deck SNC compiler, actual clock approximation/pole obstruction, original integral cup/twist and full history geometry',main_review=smallpin(proof),automatic_promotions=0,guards=guards,components=components,schemas=schemas,coordinates=coords,works=[dict(title=c['title'],proof=c['proof'])for c in components[:30]],first_work=41780,active_search='theory365-search-current-v1.json',coherences=[],links=[dict(source=a,target=b,meaning=m,authority_kind='root-reviewed-guarded-cross-line-construction')for a,b,m in links])
assert not(R/'work-41780.md').exists()
write('theory365-publication-spec.json',spec)
print('Root sources',len(sources),'entries;11externalcards;96components33schemas10coordinates30works')
