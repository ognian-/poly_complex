"""Review completed path receipts against the already reviewed code and data.

No continuation replay: this verifies artifact identities, endpoint claims,
exact matrices and exact declared path orientation after execution completes.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
import json
D=Path(__file__).parent;R=D.parent/'root'/'marking'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
finitep=R/'anti-monodromy-certificate-v7.json';outerp=R/'anti-monodromy-outer-certificate-v1.json'
finite=read(finitep);outer=read(outerp)
oldreview=read(D/'advisory-packet-v1.json')
reviewed={Path(r['path']).resolve():r['sha256'] for r in oldreview['inputs']}
for previous_path in [D/'family-lattice-checks-v1.json',outerp]:
    frozen=next(p for p in oldreview['inputs']+oldreview['outputs'] if Path(p['path']).resolve()==previous_path.resolve())
    assert sha256(previous_path.read_bytes()).hexdigest()==frozen['sha256']
    for dependency in read(previous_path)['pins']:
        reviewed[Path(dependency['path']).resolve()]=dependency['sha256']
assert finite['status']=='ALL_THREE_LOOPS_CERTIFIED' and outer['status']=='OUTER_LOOP_CERTIFIED'
assert finite['automatic_promotions']==outer['automatic_promotions']==0
assert finite['statistics']['initial_identity_disks']==outer['statistics']['initial_identity_disks']==288
assert finite['statistics']['endpoint_identity_disks']==864
assert outer['statistics']['endpoint_identity_disks']==288
assert finite['parameter_counts']==outer['parameter_counts']==dict(r=4,k=32,s=2)
assert finite['precision_bits']==outer['precision_bits']==256
for receipt in [finite,outer]:
    assert float(receipt['smallest_strict_Rouche_margin'])>0
    assert len(receipt['transcript_sha256'])==64
    for p in receipt['pins']:
        actual=pin(p['path']);assert actual==p
        assert reviewed[Path(p['path']).resolve()]==p['sha256']

proposal=read(R/'anti-monodromy-candidate-v2.json');oproposal=read(R/'anti-monodromy-outer-candidate-v1.json')
group=read(R/'monodromy-group-probe-v1.json');bycenter={v['center']:v for v in proposal['results']+oproposal['results']}
assert [r['center'] for r in finite['results']]==[1,0,-1]
assert [r['center'] for r in outer['results']]==[2]
results=[]
def winding(vertices,puncture):
    total=0
    for left,right in zip(vertices,vertices[1:]):
        x0,y0=Q(str(left[0]))-puncture,Q(str(left[1]));x1,y1=Q(str(right[0]))-puncture,Q(str(right[1]))
        cross=x0*y1-x1*y0
        assert not(cross==0 and x0*x1+y0*y1<=0),'Path touches puncture'
        if y0<=0<y1 and cross>0:total+=1
        elif y1<=0<y0 and cross<0:total-=1
    return total
for receipt in [finite,outer]:
    for row in receipt['results']:
        proposed=bycenter[row['center']]
        assert row['all96_endpoint_labels_certified'] is True
        assert row['anti_conic_permutation']==proposed['anti_conic_permutation']
        assert sorted(row['anti_conic_permutation'])==list(range(96))
        assert row['proposed_full_NS_matrix']==proposed['NS18_matrix']
        assert row['statistics_delta']['endpoint_identity_disks']==288
        loops={str(p):winding(proposed['vertices'],Q(p)) for p in [-1,0,1]}
        expected={str(p):int(row['center']==2 or row['center']==p) for p in [-1,0,1]}
        assert loops==expected
        if row['center']!=2:
            stored=next(r for r in group['generators'] if r['center']==row['center'])['NS18']
        else:stored=group['outer_positive_matrix']
        assert [[str(x) for x in r] for r in stored]==row['proposed_full_NS_matrix']
        results.append(dict(center=row['center'],all96_actual_endpoint_labels_bound=True,
          proposed_NS18_matrix_exactly_same_as_reviewed=True,winding_numbers=loops,
          accepted_segments=row['statistics_delta']['accepted_segments']))
assert sum(row['statistics_delta']['accepted_segments'] for row in finite['results'])==finite['statistics']['accepted_segments']

out=dict(schema='Theory416CompletedContinuationIndependentAdoption-v1',status='COMPLETED_RECEIPTS_MATCH_REVIEWED_PROOF_AND_MARKING',automatic_promotions=0,root_adjudicated=False,
 pins=[pin(p) for p in [finitep,outerp,R/'anti-monodromy-candidate-v2.json',R/'anti-monodromy-outer-candidate-v1.json',R/'monodromy-group-probe-v1.json',D/'advisory-packet-v1.json',D/'mathematical-review-v1.md',Path(__file__)]],
 results=results,finite_statistics=finite['statistics'],outer_statistics=outer['statistics'],
 finite_margin=finite['smallest_strict_Rouche_margin'],outer_margin=outer['smallest_strict_Rouche_margin'],
 authority='Reviewed interval proof and exact algebra with completed root execution receipts; no full independent continuation replay or formal verification.',
 recommendation='Finite and outer transports may receive receiver-local geometric adjudication. The previously conditional finite-group144, rank10kernel16, Q8 geometric origin and minimal retained-NS marking cover degree144/genus49 now have the missing execution evidence.',
 topology='The three positive finite meridians have disjoint small squares attached to a common upper-half-plane tree and generate pi1(C minus {−1,0,1}); the positive outer square is inverse positive local inertia at infinity.',
 remaining=['Root promotion decision.','No transcendental marking trivialization, arbitrary-family extension or original Work2 cochain/cup/deRham equivalence follows.','No portable formal proof object: full interval inequalities are reproducible from pinned code, with digest/summary retained here.'])
(D/'final-continuation-adoption-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS completed finite3+outer receipts, all384 label identifications, exact matrix bindings and winding guards')
