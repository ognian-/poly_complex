"""Root-reviewed portable contracts with frozen question/proposal/probe feedback."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return {'path':p,'sha256':hashlib.sha256((R/p).read_bytes()).hexdigest()}
def write(p,x):
 q=R/p;assert not q.exists();q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
profiles=read('campaign-code/theory360/native-profiles.json')['profiles'];contracts=list(read('theory359-mechanism-contracts-v2.json')['contracts'])
rows=[
 ('closed-resonant-contour','Closed resonant contour and actual integral marking',['triple-identity','triple-projective'],'literalclosedXcycles/seams/nonzerocoordinates/branches and exactphase/linking/fullperiods','primitiveindex729 and rationalweightpremises; no Hodge target'),
 ('integral-deck-weight','Integral deck and rational sector intersection',[],'actual integral84deck/period matrices and explicit rationalSNCGriffiths premise','ordinaryintegralcomplements versus deckequivariant3^73 obstruction; actualMHSmap absent'),
 ('coupled-cut-hall','Coupled cut and guarded positive Hall transport',['two-star'],'all324f/486h/85periods;positivebalancedT<=1/4 and commonsinkHallguard','unbalanced/mixedsign/arbitrary84 optimization'),
 ('nonabelian-endpoint-filtration','Nonabelian endpoint and integral H-series',['d8-filtration','d8-cover'],'actualbasedWork2F14/nativewords and literalD8multiplication/Zcoefficients/Hseries','generalgroup/higherattaching/oldZ4disk and boundarybuildingmaps'),
 ('original-mellin-gap','Original Mellin inversion with retained constant mode',['mellin-positive','mellin-zero','mellin-operator'],'actualoriginalclock,0<c<u/2,T>0,actualscalar orSNCpositivegap withP0','Gammaquotient/FoxH/diffusealgebra/endpointhypotheses'),
 ('support-entropy-domain','Complex support logarithm and entropy-domain wall',['complex-support','complex-large-ancilla'],'actualC3^4complexSchmidt2 rankdeficientfamily/normtrace/spectralgap and originalGamma','generalcomplexGram/optimalcompleteconstant/diffuseinfiniteadapter'),
 ('moment-groupoid','Moment graph as symplectic groupoid unit',[],'actual intrinsicSNCchart,radians2pi,unit/compositionoffset and symplecticpullbacks','closedcyclic/Floer/Novikov/globalresponse'),
 ('crystalline-point','Actual crystalline point and derived thickness',[],'actualZ2prism/pointcohomologypremise,Nygaard2^r,dividedphi/inclusionmap','Ainfmultihorizontal/positivedimension/solidinfinite'),
 ('exp-log-branch','Retained exp-plus-log rational macro',[],'namedlog2/log3,rationaldivision,compatiblelogsheet/nonzeroexpdenominator','primitiveclassification/nongeneratorinvariant/originalobject/Foldlaw')]
for cid,title,ps,guard,debt in rows:
 contracts.append(dict(schema='Theory360ReviewedPortableMechanism-v1',id='t360-contract-'+cid,title=title,adjudicated_by='root',automatic_promotions=0,visibility='searchable written typed contract with literal native probes only when listed',question=guard+'; which exact changedreceiver permits transfer?',proposal='Retain the declared guards and supply the changedreceiver producer; root exactlocal mathematics decides acceptance.',native_probes=[r['native_binding']for r in profiles if r['native_binding']['profile']in ps],receiver_guards=[guard],exact_feedback='independent receiver-local reconstruction and rootadjudication; no automatic promotion',remaining_producer=debt,automatic_receiver_adapter=False,inherited56proposal_service_extension=False))
write('theory360-mechanism-contracts.json',dict(schema='Theory360ReviewedPortableMechanisms-v1',parent=pin('theory359-mechanism-contracts-v2.json'),contracts=contracts,reviewed_contracts=len(contracts),new_contracts=9,automatic_promotions=0,proposal_service='unchangedtheory35856; these14writtencontracts require supplied literalports or explicit newproof'))
family={'triple-identity':'actual-Fermat-periods','triple-projective':'actual-Fermat-periods','two-star':'actual-Work2-coupled-correction','d8-filtration':'actual-D8-integral-cover-filtration','d8-cover':'actual-D8-integral-cover-filtration','complex-support':'actual-complex-support-domain','complex-large-ancilla':'actual-complex-support-domain'}
actions=[]
for row in profiles:
 n=row['native_binding'];f=family.get(n['profile'],'actual-original-clock-Mellin')
 actions.append(dict(schema='Theory360CanonicalTypedAction-v1',id=row['id'],mathematical_family=f,question_before_proposal=pin('campaign-code/theory360/root-prospective.json'),typed_input=pin(n['input_path']),typed_goal=pin(n['goal_path']),request=pin(n['request_path']),input_sort=n['input_sort'],output_sort=n['output_sort'],action=n['interface'],reviewed_evidence=row['evidence'],guards=row['guards'],feedback='independent reconstruction/rootmanualadjudication; actual currentexecution required separately',automatic_promotions=0,trained_model=False))
write('theory360-canonical-trajectories.json',dict(schema='Theory360CanonicalTrajectories-v1',baseline=pin('theory360-baseline.json'),actions=actions,new_action_count=10,family_upper_bound=5,independent_training_effective_sample_size=0,leakage_groups='samecarrier/parametercompanion/sharedsourceproof/wholelineage grouped; root-prospective before primarymath, sourcequestions before source-triggered probes',holdouts=dict(temporal='not scored without fittedmodel and independent labels',whole_lineage='not scored without fittedmodel and independent labels'),readiness='closed; no returnconditioned/RLtraining',automatic_promotions=0))
print('Prepared14 portablecontracts exact5inherited+9new;10canonicalactions/5familyupperbound')
