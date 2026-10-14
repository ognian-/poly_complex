from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory413/geometry')

def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
F=json.load(open(D/'family-results-v1.json'));families=F['families']
updates={
'mixed':(['campaign-code/theory413/root/marking/mixed-torsion-points-output-v1.json','campaign-code/theory413/analytic/period-de-rham-output-v1.json'], 'The actual mixed two-primary kernel has four named points in Eplus×Eomega^4 in the retained period marking; joining the inherited nine-point odd kernel gives order36. Eplus second-kind differential U dU/V has Legendre determinant/(2pii)=+3 and degree8 pullback residue cup24.', 'Expanded quotient equations, field/family descent, full original134/Work2 chain-level cup/deRham multiplication and global marking remain. Named2torsion points and the marked second-kind operand are completed inputs.', 'The target Eplus is not the original CM targetP. Point labels depend on origins, period bases and common complex place; the new residue cup is not a full higher chain map.'),
'conic':(['campaign-code/theory413/root/marking/original-a-local-monodromy-output-v1.json'], 'For original a=±1, two A5 degenerations with critical-value order2 give local NS18 rational monodromy character1^12 Phi3^3, hence order3. Any NS-trivializing finite cover has ramification divisible3 at those punctures.', 'Construct the marked18×18 matrices, global monodromy group and explicit cover, keeping a0 outside the ADE argument and all relative18/special84/original134 comparisons distinct.', 'All-order local conic existence and fixedNS18/Hodge40 are completed inputs. Rational character is not a marked global group or cover; a!=0,±1 is the smooth base.'),
'chow':(['campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'], 'Six actual opposite tau conics have explicit prime smooth ideals and marked classes, enlarging the catalog174→180. Each old/new pair is the divisor of its literal quadratic section, with multiplicity1. The48-divisor domain has NSrank18, fullrelationrank30 and saturated explicitprincipalrank28, leaving free residualrank2.', 'Construct functions for the two free residual relation directions, every remaining catalog class and all original312 product relations, correspondence composition and sameW translated/twisted Chow membership.', 'Literal equations, sheet signs and multiplicities are retained. Pair-divisor functions do not alone span every new principal relation or arbitrary CH2 equivalence.'),
'pd':(['campaign-code/theory413/integral-history/as3-actual-quotients-v1.json','campaign-code/theory413/analytic/witt-cech-output-v1.json'], 'Actual AS3 quotient q_c has Z2=w3−w+c2; tracezero q0 has deck(y+1,v+y−1), while the old deck belongs to trace−3 c2. Actual regular-base W4 differences [t+d]−[t] include all carry coordinates and satisfy the Witt Cech cocycle; naive[d] fails.', 'Reconstruct the actual AS3 integral crystalline/polarization/gluing operands, and the full derivedPD/Nygaard totalization, original positive-degree ordinaryWitt forms, Galois and solid completed tensor-limit comparisons.', 'The six old conditional package exclusions survive corrected quotient labels. Degreezero regular-base Witt cochains and smooth CM crystals do not identify the singular positive-form or AS3 receiver.')}
rows=[]
for k,(paths,result,remain,guard)in updates.items():
 for p in paths:json.load(open(p))
 families[k]=dict(evidence=[pin(p)for p in paths],result=result,remaining=remain,falsifier=guard,peer_only=True,current_campaign_producer=True,independent_execution_credit=0)
 rows.append(dict(family=k,actual_sources=families[k]['evidence'],receiver_local_comparison=result,remaining_operand=remain,guards=guard,independent_execution_credit=0,automatic_promotions=0))
op='campaign-code/theory413/integral-history/octic-actual-slice-v1.json'
assert Path(op).exists()
families['octic']['evidence'].append(pin(op))
families['octic']['result']+=' Integral currentproducer supplies literal original specialization a=u=v=C=x=1,D=zeta32,y=D2 giving(A-z2q,z8) and center(q,z8). Nonflat Rees basechange has nonzero q-torsionV.'
families['octic']['remaining']='Construct the ambient strict-transform/Rees correction across the supplied nonflat center specialization, and all24 original globally marked columns. The literal(q,z8)center map is now supplied; length2/4charts retain their own actual receivers.'
rows.append(dict(family='octic',actual_sources=[pin(op)],receiver_local_comparison=families['octic']['result'],remaining_operand=families['octic']['remaining'],independent_execution_credit=0,automatic_promotions=0))
(D/'family-results-v1.json').write_text(json.dumps(F,indent=2)+'\n')
R=json.load(open(D/'proposed-records-v1.json'))
for r in R['records']:
 fam=r['family_ids'];r['statement']=' '.join(families[k]['result']for k in fam);r['construction']=r['statement'];r['remaining_operand']=' '.join(families[k]['remaining']for k in fam);r['next_exact_test']=r['remaining_operand'];r['evidence']=[p for k in fam for p in families[k]['evidence']];r['guards']+= [families[k]['falsifier']for k in fam if families[k]['peer_only']]
(D/'proposed-records-v1.json').write_text(json.dumps(R,indent=2)+'\n')
(D/'crosslane-producer-consumption-v1.json').write_text(json.dumps(dict(schema='Theory413GeometryCrosslane-v1',rows=rows,independent_execution_credit=0,automatic_promotions=0),indent=2)+'\n')
print('PASS4actual currentpeerfamilyjoins')
