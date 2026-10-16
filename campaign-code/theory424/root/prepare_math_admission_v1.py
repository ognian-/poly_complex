"""Root receiver qualifications and current projections after named fresh reviews."""
from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory424'); H=D/'root'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
 p=H/name;b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
rows=[];candidate_paths=[D/'analytic/proposed-records-v2.json',D/'integral-history/proposed-records-v1.json',D/'geometry/proposed-records-v1.json',H/'proposed-records-v2.json']
allrows={r['ordinal']:r for p in candidate_paths for r in read(p)['records']}
assert len(allrows)==88 and 87 not in allrows
qual=[]
def q(key,cs,statement,evidence,guards=()):
 qual.append(dict(id='t424-'+key,consumer_test_ordinals=sorted(set(cs)),statement=statement,guards=list(guards),evidence=[pin(D/p)for p in evidence]))
q('physical-prior-novelty',[6,7,8,11,30,36,63,65],
 'The constant-leading Gaussian log-squared obstruction is a completed Theory420 input with zero new-result credit. The new Theory424 physical result is a compatible nonpower Gaussian four-jet; open-interval and original endpoint/clock compatibility remain pending.',
 ['analytic/physical-novelty-qualification-v2.md','review-lanes/advisory-v1.json'])
q('C11-torsion-coefficients',[n for n,r in allrows.items()if 'C11' in r['statement']],
 'The C11 no-lift assertion is over W2(F3)=Z/9: no nonzero mod3 Hom direction lifts. Hom modulo9 is not zero and has cardinality 729 in this calculation. Coefficient extensions with nontrivial Frobenius remain outside this result.',
 ['geometry/C11-torsion-Hom-output-v2.json','review-lanes/independent-checks-output-v1.json'])
q('same-W-dual-direction',[n for n,r in allrows.items()if 'same-W' in r['statement']or 'sameW' in r['statement']],
 'The operative completed-stalk Hom map is transpose(T1) by precomposition from Hom(Kr,B) to Hom(Kv,B), with degree-two multiplier -r/v. Global cover, triple-overlap, Ext and semiregularity data remain pending.',
 ['geometry/same-W-transition-output-v2.json','review-lanes/advisory-v1.json'])
q('conic-principal-phase',[23,29,76,78,82,88],
 'The cubed conic relation gives a candidate cubic locus. The original principal cube-root phases, complex place, uncubed equality and intersection multiplicities still require verification.',
 ['geometry/conic-subresultant-output-v2.json','review-lanes/advisory-v1.json'])
q('actual-receiver-propagation',range(1,90),
 'A current result used by several tests retains its exact producer receiver. Such use does not supply missing comparison maps to the original consumer, and shared propagation receives no independent mathematical or source-execution credit.',
 ['root/mathematical-adjudication-v1.md','review-lanes/advisory-v1.json'])
q('C49-geometric-orientation',[2,3,4,16,38,39,46,53,60,61,73,83,88,89],
 'The operative full C49 marking uses sphere v4 and cellular v2 with the positive branch orientation and global product/infinity guards. Genus 49 alone passes known wrong constructions. Original consumer markings and the remaining order-144 actions are not inferred.',
 ['root/orientation-qualification-v1.md','review-primary/manifest-v1.json'])
q('octic-rational-transfer',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],
 'The octic rank-900 transfer is rational and parameter-natural. Native parameter T, its cover action T^8 and homogeneous mu8 are distinct. Graph Smith invariants do not give the integral fourfold lattice or original rank24 comparison.',
 ['root/octic-specialization-addendum-v1.md','review-primary/manifest-v1.json'])
q('entropy-Haar-authority',[35,52,70,84,85],
 'Entropy continuity uses the stated finite ancillary marginal and does not imply early-time absolute continuity. Retained octic Haar detail improves the L2 integrand approximation at equal integration cost; its total period integral is unchanged.',
 ['analytic/derivations-v1.md','review-lanes/advisory-v1.json'])
q('changed-AF-building-carriers',[10,25,28,34,37,56,58,62,64,66,67,71,72,74,75],
 'The AF boundary tensor extension and the Z-suspended building are explicitly changed carriers. Their inclusions and UCP maps do not supply an equivariant normalized-state return or descent to the original unsuspended action. The fresh orbit-law adapter proves finite-support shift defect at least 2/N; near-invariant uniform laws escape every finite set.',
 ['review-lanes/source-surprise-output-v1.json','review-lanes/review-v1.md'])
save('receiver-qualifications-v1.json',dict(schema='Theory424RootReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=qual))

producer_descriptions={
 'work2':'the original 85-by-324 weighted Work2 system in its new primary-radius phase',
 'heisenberg':'the actual C49 curve and its six retained elliptic loops, with the source Heisenberg cocycle and diagonal class',
 'combined':'the actual C49 geometric pairing, original rank-eight Q8 module, actual central abelian surface G times F with degree-72 phi and D/Theta, and original signed22 module, each separately typed',
 'q8':'the original rank-eight integral Q8 representation and its selected primitive rank-four submodule',
 'signed':'the original signed22 PBW/Moore complex over Z with explicit d3 and d4',
 'physical':'the actual forced viscous curl equations at r=1 with D=exp(r^2/2); no initialized endpoint solution is supplied',
 'building':'Z times the original 373-vertex carrier and Z times P2(Q2), with the shift and slice-conjugated compact actions; this differs from the unsuspended constant-generator action',
 'ports':'the actual rank-three/rank-five positive M81 ports and their Stinespring dilations, plus the separately typed suspended building',
 'recorder':'the retained two-attempt Gamma–GEM iid history with shape parameters and nested prefixes; the physical recorder clock is separate',
 'crystalline':'the actual AS3/A5 crystalline coefficient-selection formula with its integral normal-basis and minor hypotheses',
 'witt':'the stated singular F3[t,e]/(e^10) ordinary de Rham–Witt receiver and explicit classical PD targets; no smooth crystalline or solid identification'}
groups={'work2':[1,54,55],'heisenberg':[2,16,46,60,73],'combined':[3,38,39,53,61],'q8':[4],'signed':[5],'physical':[6,7,36,63],'building':[25,28,58,66,67],'ports':[37,56,72,75],'recorder':[40,44],'crystalline':[42],'witt':[48]}
receiver={n:producer_descriptions[k]for k,ns in groups.items()for n in ns}
p=D/'integral-history/proposed-records-v1.json'
for i,r in enumerate(read(p)['records']):
 n=r['ordinal'];assert n in receiver
 over=dict(id=f't424-integral-history-{n:02d}',actual_receiver='Original consumer: '+r['actual_receiver']+' Current scoped producer: '+receiver[n]+'. Missing original comparison obligations are retained.')
 if n in [6,7,36,63]:over['statement']='For D=exp(r^2/2), exact B,C four-jets at r=1 satisfy all six original forced curl coefficients, while the zero-B-jet shortcut fails. The constant-leading log-squared exclusion is an inherited Theory420 input. No open-interval or initialized-endpoint construction is supplied.'
 rows.append(dict(ordinal=n,original_candidate=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True),overrides=over))
save('current-record-overrides-v1.json',dict(schema='Theory424RootCurrentRecordOverrides-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=rows,original_candidates_preserved=True))
review=[]
for n in sorted(allrows):
 files=['review-primary/manifest-v1.json']if n in [77,79,83,89]else['review-lanes/advisory-v1.json']
 if n==88:files.append('review-primary/manifest-v1.json')
 review.append(dict(ordinal=n,reviews=[dict(manifest=pin(D/p),json_pointer='',actual_review_depth_preserved=True,review_scope='Use the named bounded written review and independent reconstructions. Copied consumer rows are not additional proof.')for p in files]))
save('current-review-map-v1.json',dict(schema='Theory424RootCurrentReviewMap-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=review,pending_runtime_ordinal=87))
save('research-effort-v1.json',dict(schema='Theory424RootResearchEffort-v1',unit='Retrospective estimated substantive agent-minutes',total=56,protected_source_implementation=30,uncertainty_fraction=.25,evidence=[pin(H/p)for p in ['ns-ribbon-derivation-v1.md','ns_sphere_monodromy_v4.py','ns_ribbon_homology_v2.py','octic-unit-derivation-v1.md','octic-specialization-addendum-v1.md']],qualification='Source-mechanism implementation comprises geometric branch continuation, integral ribbon construction and the parameter-natural monodromy transfer. Source reading, pinning, copied consumer views, administrative work, waiting and failed repeated guard debugging earn no protected credit. Independent reviews and later new mathematics must be counted separately.'))
print(json.dumps(dict(qualifications=len(qual),integral_overrides=len(rows),reviewed_mathematical_records=len(review),runtime_pending=True)))
