"""Root corrects stale inherited carrier prose before search publication."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory399';H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
s=json.loads((H/'selected-records-input-v2.json').read_text());by={r['ordinal']:r for r in s['records']}
receivers={
5:'Integral LEFT signed-skew degree-ten coefficient kernel of rank159 and relation lattice of rank216. The480 multiplied degree-nine relation columns span integrally; the next relation rank is264. The degree-at-most-ten ring acts on its286-dimensional integral regular module. Degree-nine results and original degree-four torsion remain historical inputs.',
7:'The changed324-edge Work2 cable realizes the original85 linear marks and84-constraint static energy, with a flux-dependent period shift. The actual punctured surface U, its80 Green residues and four torus classes, original weighted minimal/maximal domains and pointwise metric remain distinct comparison targets.',
14:'Literal time-five singular Thorin measure with its capped exponential auxiliary and four damped-feature derivative error bounds. A separate six positive BetaPrime scale family, fixed last inverse scale30, matches seven residues and three regular Mellin values; its public rational fibres retain their own moment targets.',
24:'Proper reduced graph resolution Y→S×A on the literal Picard-rank18 K3 and its compatible rank-four transcendental donor. Seventeen ordered primitive NS rows are a required target, not an already constructed basis: the current24 explicit curves span rank10 with nine primitive h-orthogonal rows inside their selected lattice. The original Picard19/eighteen-row carrier remains distinct.',
27:'The actual common-denominator uniform-tail Ainf cone for the xi_h transitions, with F_shift(x)_h=phi(x_(h+1)) and the supplied continuous full-cohomology SDR. The natural V candidate retains its coordinate-zero defect. The changed W2(F3[e]/e10) coefficients map only modulo9; historical dyadic W3(F4[e]/e10) operators are separate inputs, not transported inverse Frobenius.',
28:'Actual compact Heisenberg D3 cover with81 preimages and full smooth charged-core horizontal/central scaling9 and81, tensored only with the declared compatible PF state/domain. Historical D4 scaling16/256 and its subdivision remain separate retained inputs.',
35:'Explicit changed countable direct product of reducing matrix corners, with summable entropy weights, fixed reducing supports and zero global floor; its declared product with the original scalar critical-log cusp. The historical finite M9/M6 trajectory is an input, not an arbitrary moving-support or infinite original PF theorem.',
36:'Changed compact Heisenberg D3 cover and the same declared smooth horizontal/central core, used for the single-clock principal-symbol test. The original open-strip prescribed-force/collar problem and historical periodic resolvent shear remain distinct physical receivers.',
38:'Original22-generator31-relator arithmetic group with its actual120-section weak quotient action and nonabelian associator, plus separate local geometric sphere AW chains. The historical RAAG/Heisenberg completion is an input; the original recorder attachment and a RAAG/N/torus cellular comparison remain unsupplied.',
42:'Actual compact prime-five CM elliptic/abelian Frobenius-Tate and complex Betti-isogeny cup receivers with multiplier5 and top degree25. The original81-puncture open would require2025 source punctures; the changed finite-field81-section and old characteristic-three Artin-Schreier receivers remain explicitly separate.',
48:'Actual changed3-primary W2(F3[e]/e10), with constants Z/9, explicit ring/F/V/residue operations and the W1 ordinary de Rham kernel/cokernel. The original dyadic W3(F4[e]/e10) initial/higher-form question remains a distinct pending receiver.',
54:'Actual original marked Work2 affine phase chamber at the coordinate198 release and subsequent13-negative wall, with exact adjacent derivative data. The historical central61-variable fibre count and its orbit/stabilizer strata remain unchanged inputs; they do not automatically transfer to this new face.',
55:'Original Work2 metric and all85 periods on the current branch releasing coordinate198 at the exact wall approximately1783.3143519350467 and reaching coordinate13 negative at approximately2725.6652157996955. The changed independent84-parameter point and full marked cable energy are current comparisons; Green-residue smooth metrics remain separate.',
58:'Actual Heisenberg D3 cover and transfer with81 preimages on the full charged smooth core, retaining anisotropic scaling9/81 and the declared compatible PF product state/domain. Historical D4 subdivisions, bar overlaps and the changed solvable Einstein extension remain separate inputs.',
67:'Actual degree3 Heisenberg scalar cover with normalized conditional expectation, exhibiting E3(f)=0 and E3(|f|²)=1, plus the separate finite Work2 projection-memory comparison. Original conditional-H polynomial returns, PF matrix units and common original source/core maps remain distinct inputs or targets.',
70:'Actual killed Q over Qsqrt1609, stationary Doob P, survival prefix with exact P continuation, and mass-metric diameter mu[w]². The current pre-unitary variational comparison proves O(e_n) norm-resolvent convergence whenever both endpoint buffers diverge and density/kernel errors e_n tend uniformly to zero. Stronger multiplier-energy estimates, transported unbounded domains and original physical/PF maps remain distinct.'}
changes=[]
for n,new in receivers.items():
 r=by[n];changes.append(dict(ordinal=n,field='actual_receiver',before=r['actual_receiver'],after=new));r['actual_receiver']=new
statements={9:'Throughout the certified amplitude cube, the fixed-real enlarged phase variation has strictly negative curvature: the corrected leading coefficient includes1/lambda and its full epsilon remainder is controlled. Consequently the actual amplitude critical point is a saddle in this enlarged family; arbitrary cube points are not asserted stationary.',23:by[23]['statement'].replace('polarized Z_ell isomorphisms','Z_ell isomorphisms with polarization similitude12'),33:by[33]['statement'].replace('donor variation is essential.','the donor varies in this constructed family. This does not obstruct every possible fixed-donor family.')}
for n,new in statements.items():
 r=by[n];changes.append(dict(ordinal=n,field='statement',before=r['statement'],after=new));r['statement']=new
oldguard=by[70]['guards'][0];assert oldguard.startswith('No norm rate')
newguard='The O(e_n) norm-resolvent bound is proved for the declared exact P continuation with uniformly close positive kernels/densities and divergent endpoint buffers. It does not prove transported unbounded-domain equality or an original physical/PF comparison. Failure of the6/5 multiplier-energy estimate is not nonconvergence.'
by[70]['guards'][0]=newguard;changes.append(dict(ordinal=70,field='guards/0',before=oldguard,after=newguard))
a=dict(schema='Theory399CurrentReceiverPrecisionAdjudication-v1',root_adjudicated=True,automatic_promotions=0,previous_selection=pin(H/'selected-records-input-v2.json'),trigger='Publication review found stale inherited degree-nine, D4, dyadic and norm-rate descriptions in current receiver fields. Current prose now names the actual changed operands; prior records and inherited receiver targets remain preserved.',changes=changes,mathematics_changed=False,authority_changed=False,evidence=[pin(D/p)for p in ['integral-history/derivations-v1.md','geometry/geometry-derivations-v1.md','analytic/primary-proofs-v1.md','analytic-review/review-packet-v1.json','analytic-review/norm_resolvent_reopening_v1.md','root/mathematical-adjudication-v1.md','root/mathematical-adjudication-v2.md']])
p=H/'receiver-precision-adjudication-v1.json';assert not p.exists();p.write_text(json.dumps(a,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
md=H/'mathematical-adjudication-v3.md';assert not md.exists();md.write_text('''# Theory399 final root mathematical qualification

Adopt mathematical-adjudication-v1.md and its v2 supplement together with
receiver-precision-adjudication-v1.json. Before public serialization, root
compared every selected current receiver with its current claim. Sixteen
current carrier descriptions and three claim/guard phrasings are corrected in
the pinned precision record; all earlier selection bytes and original target
references remain preserved. This changes no computation or theorem.

In particular the signed algebra is degree10, the new charged cover is D3,
the new singular Witt coefficient ring is W2 over F3, and the Work2 chamber
releases198 and next meets13-negative. Seventeen primitive K3 divisor rows
are a target still to construct, not a supplied basis. The variational result
has the proved O(e_n) norm-resolvent estimate. Negative phase curvature holds
on the cube; the saddle conclusion applies at the actual amplitude critical
point. Polarization12 is a similitude. Donor variation is proved only in the
constructed family. These operative statements supersede stale primary prose
while retaining its provenance and all unresolved original receiver guards.

The75 receiver-local results are admitted with these qualifications. Five
runtime-checked services remain separately callable bounded constructions;
no native composition or complete original parent is inferred. All2288
compound original bindings,63 broader parents and15 hard gates remain pending.
''')
s['previous_selection']=pin(H/'selected-records-input-v2.json');s['root_decisions']=pin(md);s['receiver_precision_adjudication']=pin(p)
for r in s['records']:
 r['evidence'] += [pin(p),pin(md)];r['current_guard_adjudication']=pin(md)
out=H/'selected-records-input-v3.json';assert not out.exists();out.write_text(json.dumps(s,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(json.dumps(pin(out)));print('Precision changes:',len(changes),'currentreceiverfields:',len(receivers))
