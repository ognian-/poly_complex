"""Write the mathematical synthesis after actual publication/public validation."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[3]
def read(p): return json.loads((R/p).read_text())
def freeze(p,s):
 b=s.encode(); f=R/p
 if f.exists(): assert f.read_bytes()==b,p
 else: f.write_bytes(b)
pub=read('theory410-scoped-math-publication-v1.json')
v=read('campaign-code/theory410/root/public-validation/review-v1.json')
assert v['status']=='PASS' and v['root_adjudicated'] is True
assert pub['cumulative_reviewed_records']==2664 and pub['total_checked_services']==244
freeze('theory410-synthesis-v1.md', '''# Theory410: explicit elliptic producers and retained geometric comparisons

Theory410 is the first campaign in the requested Theory410–413 sequence.
It starts from e75655eaac64d1431cc09ae1f9b03b33b9396e29 and consumes the full
Theory409 successor. The typed atlas remains the deliverable; the fixed
geometric benchmark supplies actual equations, classes and comparison tests.
No general Hodge conjecture claim follows from the fixed-object results.

The two retained target classes now have individual prime, saturated,
multiplicity-one conic ideals in a common degree192 field with one retained
complex place. The equations pass containment, smoothness and all28 marked
residue tests. This closes their individual-ideal subproblem. The earlier
180-class automorphism orbit miss remains an exact bounded failure; the1620
class census is still not a1620-equation census.

Those conics supplied an unplanned bridge. With the actual quadratic Q2 and
cubic B3, containment gives
B3²−Q2³=P6. On C6:v6=P5, X=Q2/v² and Y=B3/v³ satisfy Y²=X³+1.
Twelve literal maps have degree6; four independent differential pullbacks
span the primitive-six holomorphic sector. Xomega=−X and Yomega=iY identify
the actual compiler elliptic equation. Combining any of these maps with the
degree8 Eplus map gives an explicit fixed-fiber map to the compiler product
with rational H1 rank4. General equation existence and model normalization
are now inputs. Identifying particular components with original P, integral
Betti labels, image indices, cups and family transport remains real work.

Separately, the exact P gives a connected-kernel quotient of Jac(C6) to an
elliptic square, with polarization type(2,12). The original ribbon cup form
and actual geometric de Rham blocks are available for the next comparison.
A graph H1 map alone does not supply higher cochains or geometric cup data.

The fixed352-generator cycle catalog consists of348 divisor products, two
fixed point axes and two fixed raw graphs. Its class map is an isomorphism
onto the fixed integral Hodge40 lattice: transverse graph independence and
Künneth separate the components, and K3 Picard injectivity makes the312
saturated cohomological relations Chow-trivial. An actual quotient of conic
equations gives one principal witness. The new bounded equality checker
decides this catalog; arbitrary CH2, all effective principal functions,
multiplicative sections and correspondence composition remain open.

On the same nonzero W, normalization modules at the six singular stalks have
Ext1 equal to B plus the ideal(r,k^(m−1)), with local double-dual defects
summing to8. The graph-chart overlap is explicit. These are inputs to a
global deformation calculation, not global Ext dimensions or a completed
semiregularity theorem. The thick octic resolution retains multiplicities
8 through1, and the original24 marked equations remain a separate target.

The wider frontier received concrete passes. Work2 crosses a transverse
dual-release wall, with a strict quadratic energy gain while retaining all85
marks,324 constraints and81 sectors. Complement-supported cap correction
remains obstructed even after the weaker H3 choices. Signed repair and Q8
filtered cups advance the integral relation line. A bounded uniform recorder
puts its partition and history on the input tape; it does not settle physical
initialization or native arithmetic. The actual enlarged CP receiver supports
the full120 action, while ordered K0 obstructs extending the specified AF
embedding's desired action. Heat-sandwich maps, coherent entropy contraction
and the actual PPT boundary keep their state and domain guards.

Four bounded log-Laplace observers of the original infinite-mean clock have
a certified local inverse on a cube of radius1/400000. Certified density and
derivative evaluation is now separately callable. The original GEM and
all-a selected TV/channel theorem was already proved in Theory365: it is
restored as a completed input, with no new proof credit. Other approximants,
effective normalizers, arbitrary requested domains, native arithmetic and
the original physical clock remain distinct.

CM15 has four actual independent H1 maps on a product surface, yet the tested
product/Pontryagin switch still vanishes on its12 exceptional supports.
CM19's finite-residue filter leaves lambda=1/2 without repairing the rejected
CM type. CM11 has an actual odd-degree isogeny recipe and elliptic norm15;
the full polarization and original detector remain. Moment holonomy retains
32 derived Tor terms, nodal theta descends with retained choices, and
intrinsic Nygaard/semilinear comparisons preserve the missing global,
filtered, Galois and solid interfaces. All15 broad gates across the four
benchmark clients remain open, with explicit current operands and obstructions.

Fresh blind sentinels preceded conditioned corpus work. Exact-source,
adapter and surprise work, fresh independent reconstructions, complete
continuity review and deterministic trajectory checks all ran. Protected
paper-to-execution effort is124/442 estimated substantive units, above25%.
There are89 new reviewed records in36 conservative shared-producer groups,
20 work records and three new detached services. The current library has2664
records, of which2419 are scoped results and245 historical questions; the
service registry has244 entries. Eighteen historical current-view corrections
give38 qualified record IDs while preserving historical evidence. Native
composition is unchanged; no new Lean proof, trained policy or ranking gain
is claimed. The trajectory suite has28 states,56 traces, three families and
30 final calls; effective independent training sample size is zero.

The actual public validation receipt checks the documented commands,
changed/hostile service inputs, native contracts and current projections.
Official continuity checks and clean committed remote equality are separate
closure gates. The frozen Chow contract's unrelated old Eomega-absence
sentence is informational history, superseded by the explicit current
elliptic supplement; its execution predicate never used that absence.

The complete successor preserves89 tests,2299 pending compound bindings,
131 completed historical inputs,562 facets,63 parents,5353 contexts and601
literal variants. It carries607 discovery groups/3164 consumers and129
source obligations/489 consumers, including39 new questions and six new
source mechanisms. Completed local subproblems reduce current residuals;
none is used to close a broader compound predicate. The strongest successor
is the integral geometric comparison of the new elliptic maps, alongside
effective Chow functions, same-W global obstruction and family transport.
Every other carried facet and watched relation remains in that scope.

Evidence: `campaign-code/theory410/root/mathematical-adjudication-v1.md`,
`root/selected-records-input-v1.json`, fresh review packets, the work/evidence
manifest, `theory410-search-manual-v3.md`, and the complete unopened
`planning/after-theory410/scope-v3.json`. Theory411 is not opened by this
synthesis. The enclosing four-campaign goal remains active.
''')
front=(R/'campaign-code/theory410/root/successor-primary-frontier-v1.txt').read_text().strip()
freeze('next-campaign-after-theory410-v1.md', '# Complete unopened Theory411 frontier\n\n'+front+'\n\nThe authoritative scope is `planning/after-theory410/scope-v3.json`, including\nits full89-test portfolio, current qualified residuals, all607 discovery groups\nand129 source obligations. Read exact pins, not guessed latest filenames.\nTheory410 must pass its actual clean closure and remote equality before opening\nTheory411. This is campaign2 of the active410–413 goal. Use fresh blind\nbenchmark and corpus roles, preserve every accepted commitment, and reserve at\nleast25% of substantive effort for actual paper-to-execution.\n')
roadmap=R/'global-relation-complex-roadmap.md'
section='''
## Theory410 — conic-derived elliptic maps and fixed-catalog Chow comparison

The [Theory410 synthesis](theory410-synthesis-v1.md) constructs both retained
individual conic ideals over one complex place. Their equations yield four
independent degree-six maps spanning primitive-six H1, normalized to the actual
compiler elliptic model and paired with the degree-eight Eplus map. The P
quotient has polarization type(2,12); identifying its particular integral
marking with these explicit maps is the next comparison. The fixed352-generator
catalog has an additive Chow inverse to integral Hodge40 and312 trivial
relations. Effective principal functions, composition and family transport
remain. Same-W local Ext1, a transverse Work2 phase, actual CM15 H1 donors,
uniform recording, original clock densities and intrinsic Nygaard comparisons
add cross-line operands with their exact obstructions retained.

The atlas has2664 reviewed records and244 separately callable services, with
no new native action. Original GEM TV is restored as completed historical
input, not new proof credit. The [complete411 frontier](next-campaign-after-theory410-v1.md)
carries607 discovery groups/3164 consumers and129 source obligations/489
consumers, preserving every old compound predicate and completed input. All
89 tests received current passes; protected source implementation is124/442
estimated substantive units. Fresh benchmark, corpus, surprise, independent
review and constrained trajectory lanes ran. The four-campaign goal remains
active; clean closure and push are recorded separately.
'''
old=roadmap.read_text()
if '\n## Theory410 —' in old: assert old.endswith(section)
else: roadmap.write_text(old+section)
print('Root synthesis and complete successor instructions written')
