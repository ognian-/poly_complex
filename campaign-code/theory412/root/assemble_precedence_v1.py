"""Serialize root's receiver-specific precedence decisions; no historical edits."""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory412/'
H = D+'root/'

def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def freeze(p,j):
    b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    f=R/p
    assert not f.exists() or f.read_bytes()==b, 'Frozen '+p
    f.write_bytes(b)

rows=[]
def add(ns, completed, guard, residual, probe, paths):
    rows.append(dict(consumer_test_ordinals=ns, completed_input=completed,
        qualification=guard, remaining_boundary=residual, next_probe=probe,
        evidence=[pin(D+p) for p in paths]))

add([3,17,18,23,24,29,31,38,43,47,50,51,52,53,68,76,78,80,81,82,83,86,88,89],
    'Actual Eplus Betti labels, cup8J and combined five-map index36 are completed inputs. '
    'The explicit nine-point Eomega4 dual kernel, geometric quotient polarization(2,2,6,6), '
    'distinct order81 odd-Prym graph, exact mixed congruences, cover polarization(1,1,1,3,12) '
    'and actual intersection Eplus[2] are also completed.',
    'Do not conflate the order9, order81 and index36 constructions. The old chosen finite '
    'cokernel marking is not automatically canonical Cartier duality. Mixed-glue-v2 '
    'reconciles the final analytic metadata pin; the mathematics is unchanged.',
    'Named mixed2-torsion graph points, expanded quotient maps, polarized marking/descent, '
    'original higher cochains/cups/de Rham comparison and global monodromy remain.',
    'Compute the actual adjoint modulo2 and translate its kernel to declared elliptic '
    'half-period points; check the graph against literal pullbacks and nonkernel controls.',
    ['analytic/eplus-betti-output-v1.json','integral-history/quotient-polarization-v1.json',
     'integral-history/mixed-elliptic-glue-v2.json','integral-history/peer-pin-reconciliation-v1.json',
     'root/marking/geometric-dual-kernel-output-v1.json','root/marking/derivations-v1.md'])

add([23,29,39,76,78,80,81,82,83,86,88,89],
    'All22 integral relations on the declared36-divisor catalog have exact homogeneous '
    'principal-function recipes, with generic multiplicity1 including infinity.',
    'The24 norm conics and12 branch curves form the entire stated domain; arbitrary '
    'catalog relations or CH2 composition are not admitted by the function checker.',
    'The other138 catalog divisors, full312 product relations, composition, degree bounds '
    'for inverse reconstruction and family/marking compatibility remain.',
    'Compute missing opposite sheets of the retained tauplus conics and eliminate '
    'their extra components before extending the declared factor domain.',
    ['root/marking/norm-branch-principal-lattice-output-v1.json',
     'root/marking/branch-factor-output-v1.json','root/marking/derivations-v1.md'])

add([23,24,29,52,68,76,78,80,82,83,88,89],
    'Both retained conics have unique algebraic etale-local lifts in the original '
    'a-family to all orders. The rank18 integral Hodge subsystem has finite monodromy.',
    'This uses the actual order12 action, exact rho18 at a=2 and the411 etale coefficient '
    'scheme. It requires a!=0,+1,-1 and the selected local component. A rational '
    'cyclotomic projector is not an integral projector; finite monodromy is not triviality.',
    'Explicit finite NS monodromy matrices/cover, global continuation, special-fibre '
    'behavior and relative18/special84/original134 comparison remain. All-order local '
    'original-a existence is no longer a missing operand.',
    'Compute loop or algebraic-conjugate actions around0,+1,-1,infinity on the actual '
    'marked NS18 classes, separating the rank4 transcendental action.',
    ['root/marking/original-family-character-output-v1.json','root/marking/derivations-v1.md',
     'geometry/root-symmetry-review-v1.json'])

add([2,3,16,38,46,60],
    'All175 original sphere addresses were already constructed; the refined grid now '
    'has an explicit primitive175 chain inverse and chain homotopy.',
    'A chain inverse is not a point-set inverse wedge map or a compatible original '
    'attaching-cell diagonal. Existing addresses must not be reasserted missing.',
    'Point-set comparison with the original attaching diagram, its Heisenberg3-cell '
    'diagonal and full cup/cochain/geometric marking remain.',
    'Use the actual175 basis and inverse with the prescribed attaching maps, retaining '
    'character signs and based tethers, and test the diagonal compatibility.',
    ['integral-history/refined-global-inverse-v1.json','integral-history/derivations-v1.md'])

add([15,22,26,27,31,42,48,51,68],
    'All six specified abstract AS3 operand packages fail the polarized integral '
    'nonscalar deck condition by an exact mod3 norm contradiction. Actual regular-base '
    'root-cover Cech arrows and four stages, and negative-class divided-power images, '
    'are completed local inputs.',
    'The six-model rejection does not reject the actual curve or all possible crystals. '
    'Smooth CM Nygaard lattices and regular-base covers do not identify the original '
    'singular Witt/solid receiver.',
    'Reconstruct actual AS3 curve crystalline operands; obtain full filtered Witt/PD '
    'totalization, original Galois/K_n and solid tensor/limit comparisons.',
    'Derive the actual deck/polarization/Frobenius matrices from the curve and compare '
    'their integral lattice to the rejected six packages before reusing that classification.',
    ['integral-history/as3-polarized-deck-obstruction-v1.json',
     'analytic/regular-base-cech-output-v1.json','analytic/primary-proofs-v1.md'])

add([17,18,19,43,47,50,57,68,69],
    'The actual CM11 isogeny has b=0 and degree1323, with a separate Frobenius-square '
    'trace36 convention check. Its Kummer normalization has28 geometric A1 points.',
    'The earlier degree_candidate and convention-pending labels are computation-stage '
    'history. Geometric points are not closed-field centers, and zero exceptional '
    'CH1 push does not identify the full detector.',
    'Expanded half-map, integral3/7-primary kernel, delta7 and the oriented55-term '
    'original detector remain.',
    'Expand the actual half-map and compare its kernel and proper Gysin images in the '
    'frozen original detector basis, including the Galois orbit data.',
    ['geometry/Hermitian-weighted-output-v1.json','geometry/Hermitian-square-control-v1.json',
     'geometry/mathematical-precedence-v1.json','geometry/geometry-derivations-v1.md'])

add([24,51,80,81,86],
    'The same nonzero W has actual local conormal gauges, Atiyah coboundaries and '
    'eight extension jets on its six verified normalization charts.',
    'Local codimension2 Cohen-Macaulay/projective-dimension calculations do not give '
    'a global Ext truncation merely from support dimension. Local torsion20 is not '
    'a global Ext dimension, and conic semiregularity concerns another object.',
    'Global ambient overlaps, the local-to-global differential, global Ext and '
    'reduced obstruction/trace on O_W remain.',
    'Construct actual global overlap maps and apply the displayed local extension '
    'classes before asserting a global Ext dimension or deformation transfer.',
    ['geometry/same-W-extension-Atiyah-output-v1.json','geometry/mathematical-precedence-v1.json',
     'geometry/geometry-derivations-v1.md'])

add([20,33,86],
    'For a nonzero coefficient vector the unipotent T5xS2 local system has total free '
    'rank64 and32 Z/g summands, g=gcd(a_i)>0; primes dividing g recover fiber rank128.',
    'At the zero coefficient vector the system is trivial with integral rank128, '
    'so the rank64 formula is inapplicable. The holonomies must commute.',
    'Original ambient Floer/quilt, brane, orientation, Novikov, bubbling and physical '
    'insertion adapters remain; this local cotangent calculation does not supply them.',
    'Use the actual nontrivial unipotent extension in a declared ambient comparison '
    'and test orientation and bubbling prerequisites rather than only eigenvalues.',
    ['geometry/moment-unipotent-integral-output-v1.json','geometry/geometry-derivations-v1.md'])

freeze(H+'current-producer-precedence-v1.json',dict(
    schema='Theory412RootCurrentProducerPrecedence-v1', root_adjudicated=True,
    adjudicated_by='root',automatic_promotions=0,qualification_only=True,
    full_parent_closed=False,qualifications=rows))
print('Root precedence decisions',len(rows))
