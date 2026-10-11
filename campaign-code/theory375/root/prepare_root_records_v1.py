"""Prepare two explicitly written advisory records; this does not admit them."""
from pathlib import Path
import hashlib, json
R=Path(__file__).resolve().parents[3]
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
common=dict(schema='Theory375RootWrittenCandidate-v1', record_kind='scoped-result',
    authority_class='root-written-receiver-local-proof-pending-independent-review',
    full_parent_closed=False, semantic_executable=False, native_ports=0, automatic_promotions=0)
records=[dict(common,id='t375-native-integer-affine-carrier-classification',
    statement='An integer affine torus map preserves the original marked X3 precisely if it has a grid-valued zero row (entire image collapses into X3), or is a nonsingular monomial integer matrix with grid translations. The monomial case is cellular; a determinant-one shear has an explicit forbidden native face point.',
    remaining_operand='Construct full signed negative-axis/permutation/grid-translation chain maps, based Laurent coefficient and retained-choice actions on the actual monomial carrier; compare original nonlinear EML/object/Fold/prism/history/fullmetric/Gamma/force receivers. The collapsed alternative is not automatically cellular.',
    parents=['376-poly-whole-box-map','376-object-retained-transition','compiler-general-higher-fillers','poly-affine-metric-distortion','object-jacobian-metric-gamma-rdic'],
    guards=['Actual X3 is union of coordinate hyperplanes x_j in (1/3)Z/Z; A is integer4-by4 and c an arbitrary torus point.','Measure-zero argument on each source H_j establishes necessity for ALL real native face points; no finite grid sampling substitute.','Collapsed zero-row alternative may fail to preserve original vertices and lower skeleton; only monomial alternative is automatically cellular.','Negative entries reverse orientations; no signed implementation or native action is inferred from carrier preservation.'],
    evidence=[pin('campaign-code/theory375/root/affine-native-grid-proof-v1.md'),pin('campaign-code/theory375/root/affine-native-grid-question-v1.json'),pin('campaign-code/theory375/root/affine-native-grid-before-constructor-search-v1.json'),pin('campaign-code/theory375/root/affine-native-grid-after-feedback-search-v1.json')]),
    dict(common,id='t375-native-fixed-puncture-invariant-law-obstruction',
    statement='A G81-invariant probability law supported on one fixed integer native period profile can exist only when all81 puncture charges vanish. Covariance, transitive cube addresses and total signed charge zero prove impossibility for every nonzero fixed puncture vector without coefficient cutoffs.',
    remaining_operand='Determine exact minimum entropy and equality/attainers for arbitrary four compact integer periods with zero puncture charges; separately construct covariantly varying-profile or subgroup-invariant laws with full readout and retained object/history maps. The completed compact ray is an input.',
    parents=['work2-original-nonuniform-radius','poly-work2-polynomial-extension','376-object-retained-transition','376-fold-full-tail-history','retained-splitting-parallel-transfer'],
    guards=['Exact atomwise fixed profile on integer324-face cochains and actual fullG81 translations.','P81 translation covariance and transitive81 cube action; sum all charges zero over Z.','Variable profiles, smaller subgroup invariance, approximate periods and torsion coefficients are distinct receivers; no general machine/VN-state claim.'],
    evidence=[pin('campaign-code/theory375/root/fixed-puncture-invariant-law-proof-v1.md'),pin('campaign-code/theory375/integral-history/source-first-receipt-v1.json'),pin('campaign-code/theory375/root/fixed-puncture-invariant-law-after-feedback-search-v1.json')])]
p=R/'campaign-code/theory375/root/scoped-written-candidates-v1.json'
b=(json.dumps(dict(schema='RootWrittenCandidates-v1',records=records,automatic_promotions=0),sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Prepared two root-written candidates; no admission.')
