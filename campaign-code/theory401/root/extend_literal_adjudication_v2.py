"""Root adjudicates the literal-audit discoveries; preserves every earlier revision."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[3]; D=R/'campaign-code/theory401'; H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(p,x):
 b=json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
 if p.exists(): assert p.read_text()==b; return
 p.write_text(b)
receipt=dict(schema='Theory401NativePeriodFormalQualification-v1',status='PASS',command='./lean-env.sh lake env lean ../campaign-code/theory401/root/NativePeriodAdapter401.lean',exit_code=0,
 formal_source=pin(H/'NativePeriodAdapter401.lean'),compiler_output=pin(H/'native-period-lean-run-v1.txt'),actual_receiver_comparison=pin(H/'literal-centering-period-output-v1.json'),
 theorem_scope='Explicit Fin324 address and 27-term compact periods: integral translation invariance implies period divisible by27 and not1.',
 axioms=['propext','Classical.choice','Quot.sound'],python_identification_kernel_checked=False,geometric_identification_kernel_checked=False,new_native_ports=0,automatic_promotions=0)
save(H/'native-period-formal-qualification-v1.json',receipt)
old=H/'selected-records-input-v3.json';s=json.loads(old.read_text());s['previous_revision']=pin(old)
rows={r['ordinal']:r for r in s['records']}
def extend(n,receiver,statement,guard,evidence,next_test=None):
 r=rows[n];r['actual_receiver']+=' '+receiver;r['statement']+=' '+statement;r['guards'].append(guard)
 for p in evidence:
  q=pin(D/p)
  if q not in r['evidence']:r['evidence'].append(q)
 if next_test:r['next_exact_test']=next_test

extend(31,'The actual characteristic-zero CM11 Jacobian and its powers are a separate historical completed input.',
 'The literal CM11 reflex-kernel/Hodge-torus/divisor question is already proved in Theory370: the saturated reflex kernel has rank4, Hg is the rank5 norm-one torus, and actual polarization and mixed Poincare divisors generate every rational Hodge class on every power. Root now consumes that complete local predicate explicitly.',
 'Historical completed CM11 Betti/divisor theorem, not a new Theory401 theorem, integral Chow generation, prescribed KS/cubic map, or broad-parent closure.',
 ['review-final/historical-local-closure-candidate-v1.json'])
rows[31]['evidence'] += [pin(R/'campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md'),pin(R/'campaign-code/theory370/root/selected-records-input-v2.json')]
extend(17,'The same actual CM15 circle lifts, rational symplectic chart and both Schwartz switches also carry a distinct arithmetic level calculation.',
 'At every good prime the actual compact ratio character is trivial: the only nonsplit class is p=14 modulo15, and finite SU3 generation plus congruence Lie coinvariants kills every smooth character. Together with the retained bad-prime depths, M=2^23*3^10*5^15*31^10 is a sufficient common Weil level.',
 'The level proof imports the explicit smooth source circle lifts, standard odd-prime Schwartz normalization and Steinberg generation. It supplies no same-surface H1 maps, ordered nonzero period, exceptional cycles or minimal conductor.',
 ['review-final/weil-good-primes-proof-v1.md','review-final/weil-good-primes-output-v2.json','review-final/exact-source-receipt-v1.json'])
extend(51,'A separate exact coefficient comparison uses the actual elliptic base Z A plus Z B with chi(A)=-1,chi(B)=1 over a commutative ring R.',
 'For this sign-character receiver H1=(R/2R) direct sum R[2]. A cocycle (a,b) can be centered precisely when a is in2R and b=0, and centers then form a torsor under R[2]. Thus the Z/4 B-value2 is an obstruction independent of divisibility of the A-value.',
 'Retain the named generators, ring, character, obstruction and center torsor. Complex centering or localization cannot erase an original integral obstruction; this is not an original physical connecting map.',
 ['root/literal-centering-period-proof-v1.md','root/literal-centering-period-output-v1.json'])
extend(56,'The literal address formula and four compact27-face periods are separately compared with the actual Python receiver.',
 'A new Lean theorem directly on Fin324 proves that each compact period of an integer translation-invariant cochain is27 times its slot value and cannot equal1. The exhaustive adapter checks324addresses,26244translations and four actual zero-boundary coordinate cycles.',
 'Lean checks the explicit finite formula. Python/geometry identification is a separate computational adapter, and rational period-one invariants and integral noninvariant period-one functionals are retained hostile controls.',
 ['root/literal-centering-period-proof-v1.md','root/literal-centering-period-output-v1.json','root/native-period-formal-qualification-v1.json'])
extend(34,'The separately named LF570 tensor flat-T4 receiver admits a marked Nielsen transport and a scalar-trace Gamma comparison.',
 'The actual Nielsen action s1->s1s2 has factor-two marked word-length bounds, so its transported Gamma generator has the same maximal and form domains with equivalent graph norms, while unchanged-clock commutation fails already on s1. The unchanged joint Gamma semigroup has complete modified entropy decay at least exp(-2/3)/120 relative to the ancillary marginal, by iterating its actual interval-jump CP floor.',
 'The Gamma inequality is modified entropy production with the ancillary-marginal reference, not Gross LSI2 or the original fixed-B/E81 reference. Neither this nor the PB theorem supplies an original physical-state or clock map.',
 ['continuity-review/literal-reopening-proofs-v1.md','continuity-review/free-nielsen-entropy-output-v1.json'])
extend(52,'Orientation-line transport is also tested after the actual nonlinear chart and a reflection.',
 'The orientation-sensitive local Q8 changes sign under the reflected chart while its paired tensor is invariant. Taking matrix trace does not repair either original Pauli candidate: the ordered-bracket antisymmetry defect has trace4i, and the alternating local Leibniz defect has trace-2i.',
 'These are actual local orientation and traced-Pauli controls. Integrated, cyclic or higher alternatives need their own operations and global coherence.',
 ['review-final/reopening-probes-output-v1.json','review-final/review-proofs-v1.md'])
s['root_decisions']['literal_semantic_audit'] = ('Literal semantic audit is authoritative over historical ordinal adjacency. Add the exact coefficient/Fin324/Nielsen-Gamma/Weil/orientation results with distinct receivers; historical CM11 torus/divisor theorem is a completed input. No native or broad-parent promotion.')
save(H/'selected-records-input-v4.json',s)
print(json.dumps(pin(H/'selected-records-input-v4.json')))
