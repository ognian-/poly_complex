from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent
from record_specs_v1 import F,test_families,FC
cache={}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def save(n,z):
 p=D/n;b=(json.dumps(z,indent=2,sort_keys=True)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
V=read('campaign-code/theory430/opening-engineering/projection-v1/analytic-view-v1.json');ords=V['ordinals'];assert set(ords)==set(test_families)
public=read(D/'public-checks-v3.json');assert public['all_pass']and public['calls']==72
# Every source mechanism below was read and implemented; current corpus search is prior to choice.
sources=[
('DLMF-beta-reflection','sources/primary-formula-provenance-v1.json',['cm'],'Actual elliptic oval/arc beta evaluation; exactGamma reflection and separatelychecked192bitregularizedintegral.','Principalrealbranches,dx/(2y),doubledclosedarc; originalmarkingrequiresactualmap.'),
('2609.39171','../poly-assist/sources/arxiv/2609.39171/source/hemisph_arxiv.tex',['period'],'Compose actual weightedP1 celloscillation estimateintotemporalcontinuation andinverseparameter bound.','Source sphericalequalarea theoremnot imported; actualbeta proofretained.'),
('Gamma-Dirichlet-0708.3932v2','campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf',['gamma'],'ActualGGC lawcomplete-monotonicity/Gamma-mixture mechanismreconstructedthroughnegativeaxis boundaryintoexecutablepositive densityandbase-scoreinverse.','alpha<=1positivebranch andexplicittails; nofull81chartorwholecomplexFoxH.'),
('2609.15902v1','../poly-assist/sources/arxiv/2609.15902v1/source/main.tex',['entropy','npt'],'Actualconditionalmarginal entropyregularization/nonfaithfulendpoint andproduct-cornerNPTboundaryfamily withrecomputedfullreference.','EP>=2alphaD convention; bounded/finite-modeproofscope; resetSchrodingervariance.'),
('2609.28986v1','../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex',['af'],'Source formcore/Gramenergyapproximationstrategy rebuiltasnestedactualcableP1core andretainedresolventlimit, withexact324incidenceandpotentialcontrols.','NoRCD/singularKahler theoremtransport; nobasisorstateidentification.'),
('Geisser-Hesselholt2005','campaign-code/theory429/analytic/sources/geisser-hesselholt-2005.pdf',['pd'],'ActualtruncatedlognormalformandWittidentitiesproduceFVRdandfinitefiltrationofnonconstantrootfamily.','AppendixA.1.1printed33; nonzeroimageonly, nogenericVinjectionorNygaardclaim.'),
('DLMF8.7.E1','sources/8.7.E1.txt',['bits'],'PositiveincompleteGamma serieswithrationalcoefficients andconditionalfreshuniformprecisiontail.','Prefactorballserviceisnotprovedallrationalbitcomplexity; conditionalindependencemustbeactual.')]
srows=[]
for ident,path,ks,mech,guard in sources:
 p=D/path if path.startswith('sources/')else Path(path)
 srows.append(dict(id=ident,body=pin(p),changed_receivers=ks,mechanism=mech,guards=guard,read_kind='Primaryformula/proofwindowonly; nowholesourcereadclaimed',actual_source_to_execution=True,automatic_promotions=0))
save('source-read-receipts-v1.json',dict(schema='Theory430AnalyticSourceReadReceipts-v1',rows=srows,source_search_before_choice=pin(D/'discovery-query-manifest-v1.json'),mirror_read_only=True,automatic_promotions=0))
# Peer/root inputs are advisory frozen snapshots, with no new independent credit.
donor_specs=[
('cm-carrier',['root/cm-carrier-probe-output-v1.json','root/cm3-curve-maps-output-v1.json'],'ActualchosenoriginalCM3 latticeVdet−1, rootC15homologytransferandperiodmarkN. Our exactarcproof discharges thephaseinput; theprimitiveCM15 componentoftheseH1mapsiszero. DoubledCMminus15carrierorder−60 andcocharacterindex2 donotfollowfromGammascaling.'),
('c49-cm3',['root/c49-cm3-map-probe-output-v1.json'],'ActualC49degree24maptoE3 uses the sameOmega/Gamma normalization. ItsD7elliptic factorisphi-anti anddoesnotrepairtheinheritedphi-invariantS8component.'),
('finite-haar',['root/plane-inverse-validation-v1.json'],'Actual512plane coefficientGramhas344rank/343primitive; finite8rootHaar diagonalizes thegeometricprimitivecup withbasisdet128. ThisrealgeometriccoefficientmapisnotuniformCantorbetaidentificationororiginalRDICgenerator/chainmap.'),
('theta',['geometry/theta-pic0-output-v1.json','geometry/theta-positive-cli-v1.json','geometry/theta-changed-cli-v1.json'],'Actual Pic0 bundle normalizes to O9 external O9 with the corrected period matrix. The new single-elliptic-factor constructor produces nine basis functions and all 81 ordered products with rank18; changed degree18 gives324 products and rank36. This does not yet construct the residual cyclic9 action, nine invariant sections or their final81 products. Completed Miller/deck operands remain complete. New product scalar trivialization, N/lambda/field/global original marking remain.'),
('dgr-polarized',['root/dgr-polarized-comparison-derivation-v1.md'],'Root written Eisenstein reduction identifies the original CM3 polarized surface abstractly with the DGR source: determinant6, minimum3, type(1,6). Our Gamma period fixes the elliptic differential normalization but does not supply the original-to-DGR marking, projective coordinates, divisor complement, dynamics, physical clock or RDIC operator map. Root remains sole adjudicator; no independent execution credit.'),
('cm-surfaces',['geometry/octic-cm-ideals-output-v1.json'],'ActualsaturatedCMsurfaceidealsare newequationproducers; fourmarkedoldCMclasses stillrequirecentralcoefficientmatrix/exceptionalcorrection. Ananalyticperiodinversecannotreplace thatmap.'),
('localization',['integral-history/localization-cup-output-v1.json'],'Actualcubical/deRhamlocalizationrealizestheoriginalrationalgraphsectionwithdenominator3 anddualvariance. Thisneworiginalmap isconsumedwithout erasingintegralMHSorder3 oridentifyingdifferentcurveperiodlattices.'),
('work2',['integral-history/work2-global-v2.json'],'ActualnamedWork2branch nowhasglobalcertificate; full84parameterfan,changedweights andgeometricmetric/Cayley-Menger comparisonsremainseparatefromnewNPT/cablebounds.')]
drows=[]
for ident,paths,comparison in donor_specs:
 snaps=[];originals=[]
 for i,path in enumerate(paths):
  src=Path('campaign-code/theory430')/path;target=D/'donor-snapshots-v1'/(ident+'-'+str(i)+src.suffix);target.parent.mkdir(exist_ok=True)
  if not target.exists():target.write_bytes(src.read_bytes())
  originals.append(dict(original_path=str(src),frozen_snapshot=pin(target)));snaps.append(pin(target))
 drows.append(dict(id=ident,evidence=snaps,original_provenance=originals,analytic_receiver_comparison=comparison,advisory_current_snapshot=True,independent_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
save('current-donor-consumption-v1.json',dict(schema='Theory430AnalyticCurrentDonorConsumption-v1',rows=drows,root_adjudication_required=True,automatic_promotions=0))
records=[]
for k,(out,code,recv,statement,guard,nxt)in F.items():
 records.append(dict(id='t430-analytic-'+k,mathematical_family=k,actual_receiver=recv,statement=statement,changed_receiver_local_result=statement,authority_class='advisory-written-receiver-proof-and-exact-or-certified-computation',authority=dict(root_adjudicated=False,written_derivation=True,exact_or_interval_computation=True,Lean=False,native_composable=False),evidence=[pin(D/out),pin(D/'derivations-v1.md'),pin(D/'public-checks-v3.json'),pin(D/'runtime-inputs-v1.json')]+([pin(D/'gamma-independent-output-v1.json')]if k=='gamma'else[]),derivation=pin(D/'derivations-v1.md'),code=pin(D/code),guard=guard,remaining_operand=guard,next_exact_test=nxt,consumed_test_ordinals=[o for o,ks in test_families.items()if k in ks],source_execution_boundary='Separately callable guarded checker plus writtenreceiverproof; fullscopeofeachwrittenclaim statedexplicitly',full_parent_closed=False,automatic_promotions=0,native_composable=False,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory430AnalyticDistinctMathematicalRecords-v1',records=records,record_count=9,original_test_count=25,root_adjudication_required=True,automatic_promotions=0));rp=D/'proposed-records-v1.json';ix={r['mathematical_family']:i for i,r in enumerate(records)}
tests=[]
for t in V['tests']:
 o=t['ordinal'];ks=test_families[o]
 tests.append(dict(ordinal=o,id=t['id'],exact_inherited_test=t['exact_current_occurrence'],original_test_source=t['exact_historical_test'],actual_receiver=t['actual_receiver'],substantive_current_pass=[ref(rp,'/records/'+str(ix[k]))for k in ks],changed_result=' '.join(F[k][3]for k in ks),remaining_operand=' '.join(F[k][4]for k in ks),next_exact_test=' '.join(F[k][5]for k in ks),current_analytic_receiver_qualification='Distinct actualreceivers andcompoundpredicates arepreserved; namedfamilies advance onlytheirtypedcomparison.',full_original_test_and_completion_preserved=True,original_compound_predicate_executed=False,completion_status='partial; originalcompoundquestionremainspending',full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory430AnalyticAll25TestHandoff-v1',tests=tests,automatic_promotions=0))
oldfamilies=read('campaign-code/theory425/review-continuity-semantic/full-facet-interface-families-v1.json')['families'];oldf={r['id']:(i,r)for i,r in enumerate(oldfamilies)}
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];byidentity={(r['commitment_id'],r['facet_id']):r for r in overlay};currentbindings=read('campaign-code/theory429/publication-engineering/assembled-v1/complete-binding-supplement.json.gz')['rows']
frows=[]
for fam in sorted(set(byidentity[(r['commitment_id'],r['facet_id'])]['interface_family']for r in V['literal_obligations'])):
 ks,comparison=FC[fam];i,old=oldf[fam]
 frows.append(dict(id=fam,actual_changed_producer_comparison=comparison,new_producers=[ref(rp,'/records/'+str(ix[k]))for k in ks],historical_exact_missing_source_hypothesis=old['exact_missing_source_hypothesis'],historical_next_receiver_test=old['next_receiver_test'],current_next_tests=[F[k][5]for k in ks],old_interface_preserved=ref('campaign-code/theory425/review-continuity-semantic/full-facet-interface-families-v1.json','/families/'+str(i)),current_donor_comparison=pin(D/'current-donor-consumption-v1.json'),completion_qualification='All145completedscopedoperands androot429v3precedencepreserved; source/currentproducerinvestigationdoesnotclosebroaderpredicate. CompletedMiller/deckandtime-dependentkinematicsnotreset.',original_completion_predicates_executed=False,full_parent_closed=False,automatic_promotions=0))
save('interface-family-probes-v1.json',dict(schema='Theory430AnalyticSpecificInterfaceInvestigations-v1',families=frows,independent_mathematical_families=9,automatic_promotions=0));fi={r['id']:i for i,r in enumerate(frows)}
lrows=[]
for r in V['literal_obligations']:
 old=byidentity[(r['commitment_id'],r['facet_id'])];binding=old['historical_binding_index'];current=currentbindings[r['current_array_index']];assert current['binding_index']==binding
 fam=old['interface_family'];lrows.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=binding,execution_owner=r['execution_owner'],exact_original_question=old['exact_original_question'],exact_original_completion_test=old['exact_original_completion_test'],exact_original_question_reference=r['exact_original_question'],exact_original_completion_reference=r['exact_original_completion'],current_binding=r['current_binding'],current_routing=r['current_routing'],changed_producer_applicability=ref(D/'interface-family-probes-v1.json','/families/'+str(fi[fam])),registered_missing_producer_obligation=r['facet_id'],all_variants_and_completed_operands_preserved=V['completed_scoped_operands'],classification='specific-changed-producer-and-source-hypothesis-investigation',original_full_predicate_executed=False,original_full_predicate_closed=False,full_parent_closed=False,independent_execution_credit=0,source_execution_credit=0,automatic_promotions=0))
save('literal-results-v1.json.gz',dict(schema='Theory430AnalyticLiteralApplicability-v1',rows=lrows,owned_bindings=sum(r['execution_owner']=='analytic'for r in lrows),shared_peer_bindings=sum(r['execution_owner']!='analytic'for r in lrows),original_question_completion_preserved=True,all_original_predicates_executed=False,automatic_promotions=0))
# Exact question lifecycle fields are transported unchanged, not recomputed from an old residual.
dc=[]
for r in V['current_discovery_consumers']:
 o=r['consumer_test_ordinal'];ks=test_families[o];life={k:r.get(k)for k in['question_closed','scoped_completion','latest_reopening','reopening_conditions','pending_substantive_pass_required','successor_research_mode','completed_history_replay_required']}
 dc.append(dict(question_id=r['discovery_id'],consumer_test_ordinal=o,exact_inherited_question=r['exact_question'],exact_previous_consumer=r['current'],actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(o))),changed_producer_probe=[ref(rp,'/records/'+str(ix[k]))for k in ks],guard_comparison=' '.join(F[k][4]for k in ks),original_interface_or_predicate_completed=False,independent_execution_credit=0,automatic_promotions=0,**life))
save('discovery-consumer-results-v1.json.gz',dict(schema='Theory430AnalyticDiscoveryConsumers-v1',rows=dc,all_inherited_questions_preserved=True,lifecycle_precedence_preserved=True,automatic_promotions=0))
sc=[]
for r in V['current_source_consumers']:
 o=r['consumer_test_ordinal'];ks=test_families[o];sc.append(dict(source_id=r['source_id'],source_kind=r['source_kind'],consumer_test_ordinal=o,exact_source_consumer=r['current'],exact_source=r['exact_source'],actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(o))),changed_receiver_hypothesis_probe=' '.join(F[k][3]+' '+F[k][4]for k in ks),source_hypotheses_must_be_checked=True,original_source_action_executed=False,independent_execution_credit=0,source_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
save('source-consumer-results-v1.json.gz',dict(schema='Theory430AnalyticSourceConsumers-v1',rows=sc,original_source_claims_preserved=True,automatic_promotions=0))
comment='ActualweightedbetaP1 nowexecutescontinuationandinverseparameterenclosure. Rootfull512plane/Haar cupinverseisadistinctfinitegeometriccoefficientproducer; geometrynewCMsurfaceequationsstillneedcentralmarkedspan. ExactCM3Gamma/arcperiodsandC15transferdonotproduceprimitiveCM15ordivisor maps. Completed422moving2,428Miller/deckand429kinematicoperandsremaincomplete.'
disc=[dict(**r,actual_current_consumer_pass=ref(D/'per-test-results-v1.json','/tests/'+str(ords.index(r['consumer_test_ordinal']))),comparison=comment,question_closed=False,automatic_promotions=0)for r in V['current_discussion_consumers']]
save('discussion-consumer-results-v1.json',dict(schema='Theory430AnalyticDiscussionConsumers-v1',rows=disc,mandatory_new_accepted_question=pin('campaign-code/theory430/root/accepted-prospective-extension-v1.json'),accepted_CM15_analytic_pass='The exactCM3Gamma period andactualC15quotient maponlytotheellipticfactor. Rootcocharacterparityindex2anddoubledorder−60dataareconsumed; neitheranalyticrescalingnorrationalcharacterspanconstructstheprimitivefourfoldtensor/cyclemap. TheacceptedCMminus15questionremainsopenwithallnamedconsumers.',automatic_promotions=0))
new=[dict(id='t430-analytic-'+k+'-remaining-interface',question=F[k][5],tests=[o for o,ks in test_families.items()if k in ks],producer=ref(rp,'/records/'+str(ix[k])),original_parent_retained=True,question_closed=False,automatic_promotions=0)for k in F]
save('new-discovery-questions-v1.json',dict(schema='Theory430AnalyticNewQuestions-v1',questions=new,automatic_promotions=0))
contracts=[]
for k in F:
 rr=next(r for r in public['rows']if r['service']==k and r['case']=='original')
 contracts.append(dict(id='t430-'+k+'-checked-v1',kind='checked-instance',code=pin(D/F[k][1]),request=pin(D/(k+'-public-original-request-v3.json')),positive_output=pin(D/(k+'-public-original-output-v3.json')),changed_request=pin(D/(k+'-public-changed-request-v3.json')),changed_output=pin(D/(k+'-public-changed-output-v3.json')),public_invocation=rr['command'],hostile_cases=['guard','boolean','extra','wrong-receiver','duplicate','nonfinite'],validation=pin(D/'public-checks-v3.json'),runtime_inputs=pin(D/'runtime-inputs-v1.json'),actual_receiver=F[k][2],guard=F[k][4],root_adjudicated=False,automatic_promotions=0,native_composable=False))
save('candidate-contracts-v1.json',dict(schema='Theory430AnalyticCandidateContracts-v1',contracts=contracts,automatic_promotions=0))
save('source-applications-v1.json',dict(schema='Theory430AnalyticSourceApplications-v1',rows=[dict(source_id=r['id'],application=r['mechanism'],hypothesis_comparison=r['guards'],receiver_families=r['changed_receivers'],evidence=[pin(D/F[k][0])for k in r['changed_receivers']],source_theorem_automatically_imported=False,native_composable=False,automatic_promotions=0)for r in srows],counting='Distinctsourceexecutionsonly; companionreceiptsandconsumerjoinsarezeroextraexecutioncredit.',automatic_promotions=0))
save('prospective-feedback-v1.json',dict(schema='Theory430AnalyticQuestionProposalProbeFeedback-v1',question_freeze=pin(D/'prospective-questions-v1.json'),retrieval=pin(D/'discovery-query-manifest-v1.json'),proposal_freeze=pin(D/'proposal-v1.json'),rows=[dict(question=k,proposal=F[k][3],probe=pin(D/F[k][0]),feedback=F[k][4],remaining_test=F[k][5],automatic_promotions=0)for k in F],automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory430AnalyticCoverage-v1',test_count=len(tests),ordinals=ords,literal_bindings=len(lrows),source_consumers=len(sc),discovery_consumers=len(dc),discussion_consumers=len(disc),interface_families=len(frows),distinct_math_families=len(F),completed_scoped_operands=V['completed_scoped_operands'],completed_scoped_operand_count=145,original_predicate_execution_count=0,source_execution_credit_from_consumer_rows=0,automatic_promotions=0))
print('PASS packet',len(records),len(tests),len(lrows),len(sc),len(dc),len(disc),len(frows))
