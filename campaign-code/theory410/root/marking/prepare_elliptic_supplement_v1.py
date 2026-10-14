from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory410/root/marking')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads(Path(p).read_text())
def put(n,j):
 p=D/n;b=(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
ev=[pin(D/q)for q in ['conic-elliptic-maps-output-v1.json','conic-elliptic-bridge-v1.md','conics_to_elliptic_maps_v1.py']]
inds=[3,17,18,23,24,29,31,39,43,51,52,53,68,76,78,80,81,82,83,84,85,88,89]
qual='The actual anti-conic equations now provide explicitdegree6 maps C6→Eomega with four independent holomorphicpullbacks (indices24,27,48,51), hence Jac(C6)→Eomega4 with fullprimitive6 rationalH1rank8. Pairingany with the literal degree8Eplus map supplies an explicitfixedfibre C6→compilerproduct afterthedeclaredtargetnormalization. GeneralmissingEomegaequations is no longer a currentresidual. The particular originalP-markedcomponents, integralBettiindices/polarization, normalization, originalhighercochains andfamilytransport remain.'
put('elliptic-bridge-supplement-v1.json',dict(schema='Theory410MarkingEllipticBridgeSupplement-v1',status='PASS-ADVISORY',automatic_promotions=0,previous_packet=pin(D/'advisory-packet-v1.json'),previous_seal=pin(D/'seal-v1.json'),evidence=ev,affected_consumer_ordinals=inds,qualification=qual,original_predicates_preserved=True,independent_review_required=True,new_authoritative_mutations=False))
j=read(D/'new-discoveries-v1.json');j['previous_revision']=pin(D/'new-discoveries-v1.json');j['questions'].append(dict(id='t410-conic-elliptic-Betti-Work2-comparison',question='The actualconics give fourindependent degree6 maps toEomega; how do their integralBetti matrices compare with the chosenoriginalWork2P and the mixed degree8Eplus map? Compute the actual imageindex, polarization and compiler normalization, then transport these maps with monodromy ratherthan infer the marking from sector dimension.',consumer_test_ordinals=inds,candidate_successor_test_ordinals=inds,evidence=ev,remaining_operand='IntegralBetti matrices, particularPquotient identification, targetnormalization and combinedcup/polarization; explicitfourmaps are completedinputs.',next_exact_test='Lift the twentyactualcycles through the four explicitellipticmaps; compute integerperiod/winding matrices and Smithdata, solve forP in the resulting Z[zeta6]-module and compare the actualmixedtarget marking.',status='pending',automatic_promotions=0));put('new-discoveries-v2.json',j)
e=read(D/'effort-v1.json');e.update(total=56,protected=22,previous_revision=pin(D/'effort-v1.json'),revision_reason='Six additional substantive units, four source-mechanism implementation units, for the unexpected actualconic→ellipticmap construction; no peerproof or duplicateconsumercredit.');e['rows'].append(dict(work='Actualconic equations to fourindependent ellipticmaps and deRhamcomparison',total=6,protected=4));put('effort-v2.json',e)
put('seal-v2.json',dict(schema='Theory410MarkingSeal-v2',previous_seal=pin(D/'seal-v1.json'),automatic_promotions=0,files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name not in ['seal-v1.json','seal-v2.json']]))
print('PASS append-onlyellipticbridge; newquestion23consumers; effort22/56')
