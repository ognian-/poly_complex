"""Append-only goal-reference and scope metadata repair; original services unchanged."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return {'path':p,'sha256':sha256((R/p).read_bytes()).hexdigest()}
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
rows=[json.loads(s)for s in (R/'adjudication/theory359/records.jsonl').read_text().splitlines()];new=[];profiles=[];pins={r['path']:r for r in read('adjudication/theory359/manifest.json')['pins']}
for row in rows[46:]:
 row=json.loads(json.dumps(row));n=row['native_binding'];old=n['goal_path'];goal=read(old);assert goal['accepted_statuses']==['constructed'];goal['accepted_statuses']=['constructed','obstructed'];path=old.replace('-goal.json','-goal-v2.json');write(path,goal);n['goal_path']=path
 row['goal_reference_revision']={'previous':pin(old),'reason':'match exact inherited bound-goal convention; literal fixture still must construct','receiver_or_authority_changed':False}
 new.append(row);profiles.append(dict(n,registry_id=row['id'],adjudicated_evidence=row['evidence']));pins[path]=pin(path)
raw=(R/'adjudication/theory358/records.jsonl').read_bytes()+''.join(json.dumps(r,sort_keys=True)+'\n'for r in new).encode();p='adjudication/theory359/records-v2.jsonl';(R/p).write_bytes(raw)
delta='adjudication/theory359/goal-reference-delta-v2.jsonl';(R/delta).write_text(''.join(json.dumps({'id':r['id'],'native_binding':r['native_binding'],'goal_reference_revision':r['goal_reference_revision'],'adjudicated_by':'root','automatic_promotions':0},sort_keys=True)+'\n'for r in new))
m=read('adjudication/theory359/manifest.json');m.update(schema='Theory359ManualReceiverRegistry-v2',parent_manifest=pin('adjudication/theory359/manifest.json'),records=pin(p),records_delta=pin(delta),pins=list(pins.values()),revision_reason='13 goal-reference updates; exact46 inherited prefix and allreceiverauthority unchanged');write('adjudication/theory359/manifest-v2.json',m)
write('campaign-code/theory359/runtime-profiles-v2.json',{'schema':'Theory359RuntimeProfileInventory-v2','automatic_promotions':0,'profiles':profiles,'previous':pin('campaign-code/theory359/runtime-profiles.json')})
scopes={
'coupled-star':'Actual retained native star B_v,2–8 positive aligned face amplitudes,S≤1/2, full supplied f/h0/J0 and85 period constraints; native rational budget separate',
'chosen-higher':'The actual chosen54-word F14→Z4 comparison, its abelianized Laurent relation module, specified X2/X3/Y3 maps and bounded finite Koszul filtration; originalC4 absent',
'source-filtration':'Elementary integral/rational augmentation powers of Z[C2] plus selected-source H-series obligations; no arbitrary group H-series adapter constructed',
'full-log-metric':'Actual radius torus in the specified local chart of1+Σz_i³=0⊂(C*)4 with full ambient angular Gram, fixedvolume closed form and explicit two-sided comparison',
'original-gamma-trace':'Original exact Psi clock acting on that actual compact metricT3 and its constants; Hilbert trace iff u>3, normalized invariant state is separate',
'original-mellin-strip':'Negative moments of the original probability clock S_u: finite iff0<s<u/2; no FoxH evaluation',
'local-moment':'Chosen intrinsic logarithmic symplectic cotangent neighborhood, exact radiusLagrangian/action graph and integral smallgraph Morse data; full ambientmetric is a distinct structure',
'local-poisson-cover':'Smooth momentum-only commuting cutoffs on that local cotangent neighborhood; no closedambient supports descent',
'elliptic-tubes':'Ten boundaryFermatelliptic pairs,nine sheetcycles each,two normalcircles,strict radius/seam/linking choices; actual primitive rank40 native lattice',
'period-matrix':'The actual120 chosen tubes/tori and44 specified regular3forms; exactQzeta3 normalized matrix rank44 with allrelations',
'boundary-cm':'Actual compact Eisenstein ellipticcurve with primitiveH1 marking and rational Weierstrass map; fulltube cancellation residual retained',
'primitive-source-correction':'Rawproductnorm source shortcut and compact primitive closure in its stated Fermat boundary input; independent oldproofs quarantinedunchanged',
'hermitian-fourfold':'Actual ΣZi³=0P5/F4 with all891geometricplanes and fullplane-generated numerical lattice rank23/discriminant4; named Betti/cyclepremises separate',
'gram-thickness':'The literal actual23plane Gram map and its kernels modulo2^m,m1to8; separateleft/right Smith bases; no prism/solidmap',
'galois-descent':'Actual coefficientF4/F2 conjugation on suppliedindependentstable23plane markings; quotientscomputedperbasis. Fullplane fixture admits rank12 fixedcycle realization; halfprojector excludedbyactualpairing',
'milnor-product':'Actual F2(s,t)→F2(s,u),t=u^(2^r),r1to8 and admittedoddprime coefficients; nonzero degree2 symbol certifiedbyiteratedresidue and coincidenceguards',
'direct-cube-prior':'Actual n2 direct uppergraph ofnormalizedhalfopen cube,full metric/area density and addressed dyadic masses; no conditionedGaussian/Borelkernel',
 'thorin-observer-fibre':'Two explicitly supplied atomicThorin measures agreeingin mass andonederivative but differingat2; no replacementoforiginalcontinuouslaw',
 'derived-wall':'DeclaredF2 Raynaudmodule zero-wall cone retaining Hminus1/H0; no actualpositive-dimensional prism',
 'recorder-domain-clock':'Selectedsource initialized/arbitrary-tape domain distinction and boundedcost2(n+2−wprime)+4; no universalnative recorder/responseclock',
 'source-observatory':'All63 selected-source/receiver-local investigations,39physicalsourcefiles/48passages and restoredoriginalactions; global sourcetheorems not imported',
 'search-visibility':'Frozen bounded46-row and current59-row advisory familyvisibility on explicitquestions; no native operands inferred and no firstorigin discovery proof',
 'trajectory':'Canonical13 relatedtypedactions/7familyupperbound and deterministic symbolic equalbudget evaluations; no fittedmodel/holdout advantage'}
components=read('theory359-publication-spec.json')['components'][:23]
corrections=[]
for c in components:
 corrections.append({'node_id':'t359-'+c['slug'],'frozen_field_name':'receiver_scope','frozen_value':c['metadata']['receiver_scope'],'actual_receiver_scope':scopes[c['slug']],'remaining_parent_obligation':c['debt'],'proof':pin(c['proof']),'adjudicated_by':'root','automatic_promotions':0,'scope_refinement_only':True})
write('theory359-receiver-scope-clarification.json',{'schema':'Theory359ReceiverScopeClarification-v1','automatic_promotions':0,'original_publication':pin('theory359-publication.json'),'corrections':corrections,'reason':'firstserializer metadata put remainingdebt inreceiver_scope; actual acceptedmathandnativeguards unchanged'})
for kind in ['mechanism-contracts','canonical-trajectories']:
 d=read('theory359-'+kind+'.json')
 def fix(x):
  if type(x)is dict:
   if x.get('goal_path','').startswith('search-examples/t359-'):x['goal_path']=x['goal_path'].replace('-goal.json','-goal-v2.json')
   if type(x.get('typed_goal'))is dict:
    old=x['typed_goal']['path'];x['typed_goal']=pin(old.replace('-goal.json','-goal-v2.json'))
   for v in x.values():fix(v)
  elif type(x)is list:
   for v in x:fix(v)
 fix(d);d['previous']=pin('theory359-'+kind+'.json');write('theory359-'+kind+'-v2.json',d)
print('PREPARED append13goalreference deltas and23 precise receiver-scope corrections; no mathguard changed')
