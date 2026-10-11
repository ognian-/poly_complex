from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).resolve().parent;R=D.parents[2]
def load(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,d):
 b=(json.dumps(d,sort_keys=True,indent=2)+'\n').encode();(D/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b)
f=load(D/'all260-facet-passes-v1.json.gz')['rows'];c=load(D/'candidate-records-v1.json')
statements=[
'For a bounded supplied finite free Q-exterior presentation, the exact adapter computes a minimal E-module cover of each full kernel via K/JK and returns a checked exact segment through up to3newsyzygies; examples havefree ranks1,2,3,4,5 andchanged1,2,2,1.',
'Every admitted finite stopped tag state with initializedhistoryh1 has an injective retained transition(s,h)→(F(s),m^v h+deletedprefix), with exact checked inverse. The genericboundedinterpreter executes arbitrarysuppliedfinitealphabetproductions onvalidmarker words.',
'On the original Work2 family withfixedcompactphases(1/9,-1/10,1/11,-1/12),R=(a+b)/14 throughout theclosedfivevertexpolygon3a<=4b,3b<=4a,11a+4b<=7,4a+11b<=7,a+b>=14/243. Outside(2/5,1/5),exactR1/20 provesphasechange.',
'The actual originalX3 power2 map haspi1index16,compactexterior actions2/4/8 anddecksemilinearityt_i→t_i². Itsselectedpi3generator has16nonzero auxiliarycubeimages and64faceboundary, obstructing thatfourcell extensionintoX3.',
'The directsum ofall16 integral signlocalcochains onoriginalX3 admits anexplicitlawfulassociativecubicalAW DGA. All16 actualpower2cochainmapsandintegralconesm atrices areconstructed; explicitnativecochains refutestrictpowercupnaturality.',
'The Heisenberg degree2normalizedcycleW=[A,T+[A-B,y]-[C-D,x]] isnonzero ofweight7 andhasallfaces0. AddingUwithfaces(W,0,0,0)andallnecessarydegeneracies givesanactualdegree3truncation withbothintervalendpoints and168checkedidentities.',
'The globalreal shiftedcubicEMLclone constructs6x²and12xy withretainedoperations. The actualgraph(x,y,12xy) hasinverseprojection,fullmetricdet1+144(x²+y²), andtransported-versusambientadditiondefect12(xb+ya).']
residuals=[
'Integral saturated and equivariant syzygies, signedPBW/SchreyerGroebnercomparison, fullresolutionandnative higher module map remain.',
'OriginalphysicalODE/recorder realization, wholecontinuousboxfloorseams, universal-machineinstance, completeinfinitetails, nativeforcing/observer andFoldoperationdictionary remain.',
'Maximalphase chambers, full84phaseclassification and every cochainminimizer/invariantchoiceorbit andtheir metric/historyoperationadapters remain.',
'Arbitraryprescribedhigher maps, actualchosenattachmentquotients/Whitehead/Postnikov descent, primitiveperiod/geometricmetricandHodgecarrier remain.',
'Fullcone cohomology/derivedsimplecomparison, coherenthighercup/powercomparison andnativeWhitehead/Postnikov/arithmeticbuilding realization remain.',
'Otherweight7cycles, allmatching maps, fullacycliccompletedresolution, augmentationsectionandoriginalintegral/geometric5/7receiver remain.',
'Division12andfullfield/generatorcompleteness, properimage/complexbranch cases, characteristic2/3, HSIalloperationcongruence andGamma/state/Hodgebinding remain.']
inds=[[89,97,98,126,171,172,173,254,256],[4,5,37,43,44,45,48,49,50,51,53,54,56,58,69,70],[59,65,73,74,75,178,179,192,193,194,195,196,197,199,200,201,210,211,212,213,214,257,259],[3,6,9,25,71,72,77,78,79,84,100,101,105,108,112,113,114,116,117,118,119,120,121,253],[124,125,127,128,129,130,131,132,133,134,181,215,216],[1,42,46,47,50,51,52,80,81,82,83,85,86,87,88,90,92,94,95,96,99,102,103,104,106,107,109,110,111],[11,12,13,14,15,16,18,19,20,21,22,23,24,27,30,31,32,33,38,57,140,141,142,143,145,146,147,148,149,150,151,152,153,154,155,167]]
for i,r in enumerate(c):
 r['statement']=statements[i].replace('conesm atrices','cone matrices');r['remaining_operand']=residuals[i];r['watched_facets']=[f[j]['facet_id']for j in inds[i]];r['clause_completed']='Exactly the displayed bounded construction and proof; no fullparentclosure';r['reopening_conditions']='A watched producer supplies one of the literal remaining operands, changes a coefficient/domain/realization guard, or extends the current bounded construction.'
dump('record-specs-v1.json',c)
# Small additional group discovery from a source-action probe; distinct from the Lie matching result.
extra=dict(id='t379-Heisenberg-index16-cocycle-contact-correspondence',title='Actual index16 Heisenberg correspondence with retained central cocycle and unequal metric scaling',statement='D(a,b,c)=(2a,2b,4c) is aninjectiveHeisenberg latticeendomorphism withindex16, centralcocyclemultiplier4, contactvolumemultiplier16, horizontalmetricmultiplier4 andcentralmetricmultiplier16.',parent_ids=['group-tree-path-presentation','discrete-lie-boundary-building','poly-log-metric-cell-adapter'],watched_facets=[f[j]['facet_id']for j in[46,47,85,86,87,88,90,92,94,95,96,102,104,122,123,180]],proof=pin(D/'receiver-comparisons-v1.md'),evidence=[pin(D/'receiver-probes-v1.json'),pin(D/'receiver_probe_v1.py')],guards=['Actualnilpotentlattice,notpropertyT/reductivearithmetic','Nogeneraloriginalgraphrelationdescent','FullmetricanisotropyandoriginalnonlinearGammaPsi retained'],remaining_operand='ActualpropertyT arithmeticgroupindices/cocycles/boundarybuilding, originalgraph/NielsenmetricnormalstateandnonlinearGammaclockintertwiner remain.',authority='advisory-root-review-pending',automatic_promotions=0,semantic_executable=False,native_ports=0,full_parent_closed=False)
dump('additional-group-candidate-v1.json',extra)
source=load(D/'source-reread-v1.json.gz');spec=[]
for id,impl,ins,outs,positive,changed,hostile,ordinal,env in[
('finite-rational-exterior-syzygy-covers','exterior_resolution_v1.py','FiniteRationalExteriorResolutionInput-v1','FiniteRationalExteriorResolutionResult-v1','exterior-positive-input-v1.json','exterior-changed-input-v1.json',['exterior-hostile-boolean-input-v1.json','exterior-hostile-float-input-v1.json'],8,'Sage Python launcher with Sympy'),
('initialized-reversible-stopped-tag','initialized_tag_v1.py','InitializedRetainedTagInput-v1','InitializedRetainedTagResult-v1','tag-positive-input-v1.json','tag-changed-input-v1.json',['tag-hostile-leading-symbol-input-v1.json','tag-hostile-budget-Boolean-input-v1.json','tag-hostile-threshold-input-v1.json'],44,'Python3 standard library')]:
 sr=next(r for r in source if r['ordinal']==ordinal);spec.append(dict(id=id,implementation=pin(D/impl),environment=env,launcher='campaign-code/theory361/run-python.sh'if ordinal==8 else'python3',command=['--input','INPUT_JSON'],input_schema=ins,output_schema=outs,positive=pin(D/positive),changed=pin(D/changed),hostile=[pin(D/x)for x in hostile],source_mechanism=dict(ordinal=ordinal,source_passages=[{k:v for k,v in x.items()if k!='text'}for x in sr['spans']],proof=pin(D/'primary-proofs-v1.md')),input_bytes_limit=100000,timeout_seconds=120,authority='separately-callable-pending-root-admission',native_composition=False,automatic_promotions=0))
dump('proposed-service-specs-v1.json',spec)
# Exact uses of every formerly completed binding and every new378 scoped clause.
x=load(D/'all19-completed-input-uses-v1.json.gz');uses={
'free-radial-resolvent':'Preserve the completed free-radial reset characterization as input; compare the new initialized deterministictagandnewretainedsimplexmap, neitherofwhich supplies thatoriginalclock/physicalstate.',
'minimum-invariant-integral':'Consume the completed minimum-orbit entropy formula; newexactphasepolygon andfullrankcarrycompare actualcochainswithoutdeclaringallminimizerorbitlaws solved.',
'native-semilinear-powers':'Consume the completed semilinear powerformula as thehigher-moduleinput foractual2I1615? no:1215nativecolumnand81auxiliarycolumn construction, withnonzero16cubeattachmentimage.',
'unpunctured-positive-scalar':'Consume the completed obstruction forpositive-scalarpi1maps ontheunpuncturedtarget; thenactual2Ipowersphere has64nonzero faces andcannotextendselectedfourcellintooriginalX3.',
'seam-compatible-period':'Consume completedseam/periodchoice result;newall26244power2carryidentities andquarterperiodextensionchoices1/8or5/8 preserve residualoriginalmetric/state maps.',
'finite-native-face-Markov':'Consume completedMarkovperiodrigidity asguard: normalizedpower2pullbackmaypreserveconstanttopcochainsbut scalespuncture data,so itisnotadmittedasallperiod-preservingoriginalMarkovoperator.'}
for r in x['rows']:
 fid=r['full_completed_binding']['binding']['facet_id'];r['use']=next(v for k,v in uses.items()if k in fid).replace('1615? no:','');r['new_comparison']='Explicit changedproducer application described in use; no originalcompletedproof replay'
dump('all19-completed-input-uses-v1.json.gz',x)
y=load(D/'all12-completed-clause-uses-v1.json.gz');use12=[
'Use oldrank2/3actualLaurent andbubbledistinction asbaseline; new2I retainsfullrank andnonzeroauxiliaryfourimage.',
'Use additivecarrytheorem tocompute newfullrankP2carryandP4compositiononactual486cochain.',
'Use exactfiniteQkernel premise;newNakayamaquotientaddsminimalE-modulegeneratorsandthreehigherexactcovers.',
'Use actualcoupledpolynomialspecialization asinputtorootmap-levelnullhomotopychecker; lengthshadowremainsinsufficient.',
'Oldsquareiscontainedinnewfivevertexpolygon; oldresultisinputnotrechecked, newfivecornersproveextension.',
'Use faithfulgraph/rawfinitehistorydistinction;newgenericinitializedtagretainsdeletedprefixwhileHeisenbergDsuppliesdifferentactualnilpotentcorrespondence.',
'Use provenclone macros directlytoimplement6x2and12xy withoutreprovingglobalclone.',
'Use priorgraphmetric/presentationdistinction;newEMLgraphfullmetricandambientadditiondefecttestactualnonlinearoperations.',
'Oldghostforcesmap-levelcomparison;rootnewp5familyhas625classes andactualcoupledmapnullhomotopy, notoldghostreplay.',
'Use boundedtypedASTingressasretainedauthorityboundary;newcheckerfamiliescannotreplaceactualM7signedoperatorenvironment androottrajectoryholdouts.',
'Consume exactdegree0..2facesanddegeneracies frompinnedoldreceipt;newW/Uextendsactualobjectthroughdegree3.',
'Consume priorstrictcommutativeDGCAfailure;newfullX3AWmodel islawfullyassociativewithall16charactersandconesm atrices.']
for r,u in zip(y['rows'],use12):r['use']=u.replace('conesm atrices','cone matrices')
dump('all12-completed-clause-uses-v1.json.gz',y)
chron=dict(schema='Theory379IntegralQuestionProposalProbeFeedback-v1',question_freeze=pin(D/'before-construction-question-freeze-v1.json'),searches=[pin(p)for p in sorted(D.glob('before-search-*-v1.json'))],source_reads=pin(D/'source-reread-v1.json.gz'),proposal_and_proof=pin(D/'primary-proofs-v1.md'),primary_probes=pin(D/'primary-seal-v1.json'),feedback=pin(D/'coverage-receipt-v1.json'),surprise='Minimalexteriormodulecovers producehigherrelations; nextLiecyclefirstappearsatweight7. Actualpower2removesoldkernelguardbutcreatesfiniteindextranslationchoicesandConduchefactorizationfailure. Initializeddiscretehistoryretains allfiniteprefixes butdoesnotmakestochasticgraphconditioningdeterministic.',historical_reopening='Originalfullranknativepower/character/higherattachment andinitializedhistory facets reopenedbecauseactualnewmapsnowexist.',automatic_promotions=0)
dump('question-proposal-probe-feedback-v1.json',chron)
# Pin finaladvisoryfiles; immutable primaryseal remainsunchanged.
files=[p for p in D.iterdir()if p.is_file()and p.name not in['final-seal-v1.json','facet-literal-summary-v1.txt']]
dump('final-seal-v1.json',dict(schema='Theory379IntegralAdvisoryFinalSeal-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=[pin(p)for p in sorted(files)],automatic_promotions=0,root_adjudicated=False));print('finalfiles',len(files))
