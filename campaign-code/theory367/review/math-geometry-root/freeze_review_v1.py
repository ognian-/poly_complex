"""Freeze advisory review inputs; does not mutate authoritative artifacts."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,subprocess
ROOT=Path(__file__).resolve().parents[4];OWN=Path(__file__).resolve().parent
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes()
    try:name=str(p.relative_to(ROOT))
    except ValueError:name=str(p)
    return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
manifest_paths=[
 'campaign-code/theory367/blind/freeze-manifest-v1.json',
 'campaign-code/theory367/geometry/advisory-packet-v2.json',
 'campaign-code/theory367/geometry/advisory-packet-v1.json',
 'campaign-code/theory367/geometry/new-discoveries-v1.json',
 'campaign-code/theory367/geometry/source-selection-v1.json',
 'campaign-code/theory367/geometry/source-selection-addendum-v1.json',
 'campaign-code/theory367/geometry/source-selection-toric-v1.json',
 'campaign-code/theory367/geometry/source-selection-frontier-v1.json',
 'campaign-code/theory367/orthogonal/source-before-constructor-v1.json',
 'campaign-code/theory367/orthogonal/source-higher-Nygaard-before-constructor-v1.json',
 'campaign-code/theory367/orthogonal/source-projective-Raynaud-foundation-v1.json',
 'campaign-code/theory367/orthogonal/source-sign-field-before-constructor-v1.json',
 'campaign-code/theory367/orthogonal/selective-Lean-receipt-v1.json']
checked=[];seen=set()
def walk(v):
    if isinstance(v,dict):
        p=v.get('path',v.get('canonical_path',v.get('full_path')))
        digest=v.get('sha256',v.get('full_sha256'))
        if p and digest and (p,digest) not in seen:
            seen.add((p,digest));q=pin(p)
            assert q['sha256']==digest,(p,digest,q['sha256'])
            if 'bytes' in v:assert q['bytes']==v['bytes'],p
            checked.append(q)
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
for name in manifest_paths:walk(json.loads((ROOT/name).read_text()))
proofs=[
 'campaign-code/theory367/geometry/cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md',
 'campaign-code/theory367/geometry/weighted-CM7-toric-choice-and-nearby-proof-v1.md',
 'campaign-code/theory367/geometry/genus2-three-boundary-cycle-maps-v1.md',
 'campaign-code/theory367/geometry/literal329-sixparameter-plane-obstruction-v1.md',
 'campaign-code/theory367/orthogonal/moment-poly-full-proof-v1.md',
 'campaign-code/theory367/orthogonal/projective-higher-Nygaard-proof-v1.md',
 'campaign-code/theory367/orthogonal/sign-field-derived-comparison-proof-v1.md']
def c(i,conclusion,authority,guards,residual):return dict(id=i,conclusion=conclusion,advised_authority=authority,guards=guards,residual=residual,automatic_promotions=0)
accepted=[
 c('cubic4-all-cycle-parity','accept within stated receiver','written mathematical derivation with explicit imported K0/leading-character/RR foundations','smooth projective cubic4; integral intersection degrees; rational Chow calculation; virtual Chern integrality','no full Chow-mod2 equality or integral cohomology isomorphism'),
 c('Hermitian-geometric-numerical-saturation','accept numerical lattice facet','written local parity plus actual inherited rational-span/Gram inputs and independent exact cosets','actual smooth sumXi^3 overFbar2; all3discriminant halfcosets; numerical equivalence','Chow generators, effective recipes, characteristic-prime integral comparison, other targets'),
 c('weighted60-global-proper-models','accept stated model family','written global projective ideal/blowup/etale argument with exact monomial controls','actual weighted equation; pulled exceptional Cartier ideals; retained words; Q geometry','nonisomorphic count, independent valuations, nonisotrivial/logCY geometry'),
 c('positive-DVR-resolved-SNC-full-nearby','accept subsequently resolved model','written alln local proper refinement and full nearby formula; changed exact fixtures','Q-algebra positive arcs; units absorbed; subsequent ab=s^n resolution; multiplicities1/mu1; full component-node cancellation','raw ramified model not regular for n>1; no inference from H1rank'),
 c('genus2-three-CH2-cycle-maps','accept cycle existence under fixed source moduli receiver','written sheaf evaluation/pushforward and closure construction','unmarked dimension5 stack, sigma0chi-1, rational Chow, actual uniquePTlabel, finite graph quotient','numeric PT executable degree tuple, independence/nonzero/basis, localization and targetpairings'),
 c('literal329-sixparameter-unit-obstruction','accept exact bounded incidence obstruction','independently checked exact coefficient and multiplied unit certificate','literal pinned cubic; characteristic0; triangular6parameterchart; all10coefficients','full9parameter chart,19othercharts,other surfaces and Hodge targets'),
 c('moment-native-map-lost91-and-span','accept ordinary topological construction','independent actual CW/cups/integerdual reconstruction and written continuous/PD argument','unchanged X3; roots retained; integral3/5/83; all91modulechoices; PD onlyP,L; orderedorientation signs','Floer/nativefiller/category adapters'),
 c('moment-universal-80-loss','accept all ordinary L-target maps','written cup-factorization proof and independent48exactmaps','L=S1xS2; integral H1/H2 exterior groups; topabpullbacks; ordinarycontinuousmaps','different targets,higheroperations,nativerecordereffects'),
 c('integral-unit-sign-derived-comparison','accept changed local-system receiver','written unimodular-tensor argument and independently reconstructed actualSmith/field/cover controls','unitrho=-1 overZ; original truncation; noncanonical Z81+Z2^3; actualderivedF2Tor; integralindex2','unchangedintegralwrap2 is distinct; noTor81module/actionidentification'),
 c('central-torus-index2-span','accept central-only geometry','written literal finite-etale square/identity construction','Gm; characteristicnot2; domain image2Z; retainedcocharacter','noncentral lattice/building/cocycle/rigidity interfaces'),
 c('Milnor-and-crystalline-Frobenius-observers','accept stated separate actual receiver maps','written symbol/residue/finitecone argument','actualFp(tvariables), suppliedcoordinateflag; degree-dependentp^d; actualP1crystallineclass; finitecutnonflatcone','nointegral/differential/Chow/native reconstruction inverse'),
 c('selective-Lean-arithmetic','accept exact two formal kernels only','formally checked actualpinnedLean4.33toolchain','suppliedRRintegeridentity conditional; powadditionchain-square','geometricRR/cycle/lattice/PD/projective/source comparison not formalized')]
qualified=[
 c('Nygaard-actual-residue-naturality','accept after explicit twist identification','written importedsourceprojectivecone proof plus independently checked semilinear controls','actualcompletealgclC andactualk; phi_s=sigma^-s; rawsource multiplierp^gap sigma^(s-s_prime); WlengthdistinctfromZpcardinality','rootannouncedappendrefinement must remain pinned whenpromoted'),
 c('quantum-product-obstruction','accept conditional guard rejection only','algebraic contradiction under supplied product hypothesis','b*b=q1, nonzeroinvertibleq, actualunitalproductadapter','noFloerproductcalculation or unobstructedness inference'),
 c('full9parameter-search-status','accept inconclusive bounded status only','frozen120secondbudget-stop receipt','actualpivot012 mod101 attempt; bound120seconds','noemptiness/no-lifting/no-allplanes claim')]
rejected=[dict(id=i,reason=r,automatic_promotions=0) for i,r in [
 ('Hermitian-Chow-generation','numerical saturation does not present CH2 or its kernel'),
 ('parity-full-Chow-mod2','proof establishes degrees, not equality of Chow classes'),
 ('raw-DVR-regularity','ab=s^n at n>1 is singular before subsequent refinement'),
 ('nearby-from-H1-rank','omits rational-tail,node,Tate and multiplicity/cover data'),
 ('genus2-rank5basis-or-CH2isogeny','no localization/pairings; specialisogenygraph isCH3'),
 ('literal329-allplanes-empty','sixparameter bound and inconclusive fullchart do not coverGrassmannian'),
 ('moment-ring-retraction-or-continuous-section','choice-independentdegree2defect obstructs it'),
 ('ordinary-cochains-are-Floer','no samecategorical/Floerproductadapter'),
 ('untwisted-raw-Nygaard-naturality','rawtwistedWcoordinates need Frobeniuspower'),
 ('fixedFp-is-actual-source-residue','actualcompletealgclC has actualk; fixedFpport isarithmeticonly'),
 ('torsion-cone-is-quotient','nonflatkernel contributes adjacentcohomology'),
 ('unit-sign-is-unchanged-integral-wrap2','transport2 isnonunitoverZ'),
 ('integral-half-deck-projector','divisionby2 isnotintegral'),
 ('char2-square-torus-etale','squareisinseparableincharacteristic2'),
 ('Frobenius-uniform-Milnor-scalar-or-integral-inverse','scalardependsondegree andcharprimeintegral/differentialmapsare notinverted'),
 ('Lean-proves-geometric-packet','only two arithmetic kernels areformalized')]]
packet=dict(schema='Theory367IndependentGeometryRootAdvisoryReview-v1',frozen_utc=datetime.now(timezone.utc).isoformat(),reviewer='/root/t367_skeptic_geometry_root',automatic_promotions=0,authoritative=False,root_alone_promotes=True,review_open_for_new_Milnor_adapter=True,baseline_commit='f6c172ddf59afee0c76f26f56192ca279e084904',review_start_commit='f83d879e409982c0222711caea9cab1253ab03b1',accepted=accepted,qualified=qualified,rejected_overclaims=rejected,source_and_packet_pin_checks=dict(status='PASS',unique_checked=len(checked),checked_pins=checked),explicit_proof_pins=[pin(p) for p in proofs],manifest_pins=[pin(p) for p in manifest_paths],review_artifacts=[pin(p) for p in [OWN/'advisory-review-v1.md',OWN/'independent_controls_v1.py',OWN/'independent-controls-receipt-v1.json',OWN/'independent_sage_v1.py',OWN/'independent-Sage-receipt-v1.json']],commands=[dict(command='campaign-code/theory361/run-python.sh review/independent_controls_v1.py',exit_code=0),dict(command='/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python review/independent_sage_v1.py',exit_code=0),dict(command='./lean-env.sh lake env lean absolute/campaign-code/theory367/orthogonal/FiniteKernels.lean',exit_code=0)],remaining_debts=['physicalFermatnative/integral/MHSmarks','same-target329/octic/KScorrespondences','genus2localizationandpairings','independentnonisotriviallogCYvaluations','actualFloer/categoricaladapters','building/boundarycoherence','infinitecondensed/prismaticinterfaces'],training_family_boundary='generatedcosets/roots/charts/coefficients/multipliers are companion receipts, not independentexamples')
(OWN/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
print('PASS review freeze',len(checked),'unique pinnedinputs;',len(accepted),'accepted localclaims;',len(qualified),'qualified;',len(rejected),'rejected overclaims; review remainsopen fornewMilnoradapter')
