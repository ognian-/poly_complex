from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];H=R/'campaign-code/theory400/root'
def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
sel=pin('campaign-code/theory400/root/selected-records-input-v1.json')
data=[
('classical-hodge',[17,18,19,23,24,29,32,33,68],
 'Eight retained-choice actual K3 anti-involution divisors complete the rational18-dimensional NS span; a reviewed rational Chow projector and actual reduced simple kernel provide explicit cycle and derived operands.',
 'The kernel Ext2>=142 versus HH_-2 dimension28 rejects its semiregularity route. Integral O-basis, orderedPham marking,2/3 gluing and different compatible full perfect objects remain. CM15 total elliptic-constraint fibre classes and the17CM57 donor family have bounded obstructions.',
 'Make the actual divisor maps effective and compute their integral Gram/gluing; pursue different full kernel objects and nondivisorial same-surface CM15 producers, while retaining every prescribed target.'),
('categorical-kahler',[20,21,22,24,32,33],
 'The literal moment Lagrangian hasrank7 with actual normal Gram and connection; fixed nodal compactified Jacobian has explicit conductor gluing; the K3 normalization sheaf has computed fullch2 and Ext obstruction.',
 'The normal geometry is supplied but Fourier/physical normal-frame, coupled Floer/quilt response, all six energy terms and collision/universal15/6 pushmaps remain absent. The full compatible kernel cannot be inferred from its cohomological action.',
 'Bind the original physical functions to actual normal vectors and connection, then compute disk/quilt transport; compare alternate compatible perfect objects and original compactification maps.'),
('discrete-lie',[2,3,4,25,37,38,39,42,46,53,58,66,73],
 'All120 original outer22words and3720relation disks are explicit, with unaugmentedFox checks, integralaugmentedhomotopies and mod5cup equivariance. Actual rank3 arithmetic module maps into order125 Picard subgroup of C11^12/F9.',
 'The finite-field torsion module is a geometric target with full quotient action, but rational cycle class iszero. Higherunaugmented coherence, Q8transgression, state/cup and completebuilding/recorder maps remain. Characteristic-zero marked AS lift has a scoped obstruction.',
 'Construct section-defect composition homotopies and originalcellular cup comparison; seek smaller geometric module receivers, integral correspondence data and actual basedbuilding/recorder functors.'),
('condensed-perfectoid',[26,27,31,43,48,50,51,57,69],
 'Bilateral perfectcoefficients repairF/V while restriction exposesrank1memory. Singularcotangent retainsnine negativeclasses and noFpreimage forTeich(e); an allprecisionpolarizedrank10lattice model hasan exactunit identity. ExplicitHermitian maps replaceTateexistence.',
 'The bilateral and algebraiclattice receivers are changed; originalCechgauge, singularhigherWittforms, kernel/cokernel and completed/solidcomparisons remain. Nonzero5torsion is killed in rational/3adic arms, and zerodifferential doesnot implyzerohomomorphism.',
 'Construct originalsingularderived boundary-memory F/V comparison and actualCechlattice maps; computeHermitian integralHom/degree and enforceCRT2/5,delta7kernel and theoriginalprescribedpair.')]
clients=[dict(client_id=c,test_ordinals=ns,changed_typed_inputs=i,conditioned_result=o,reopening_condition=n,current_results=sel,hard_gate_closure_claimed=False)for c,ns,i,o,n in data]
j=dict(schema='Theory400RootConditionedHalo-v1',automatic_promotions=0,blind_before_conditioned_literature=True,blind=pin('campaign-code/theory400/root/blind-adjudication-v1.json'),blind_publication_qualification=pin('campaign-code/theory400/root/blind-publication-qualification-v1.json'),clients=clients,hard_gates=15,hard_gates_closed=0,unaffected_clients=[],no_global_no_path_claim=True,root_mathematics=pin('campaign-code/theory400/root/mathematical-adjudication-v1.md'))
p=H/'conditioned-halo-v1.json';assert not p.exists();p.write_text(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(pin(str(p.relative_to(R))))
