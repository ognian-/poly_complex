from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
root=Path.cwd()
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(root))if p.is_absolute()else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,v):(D/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
primary=Path('campaign-code/theory384/root/prismatic/primary-seal-v1.json')
seal=json.loads(primary.read_text())
for old in seal['files']:
 got=pin(old['path']);assert got==old,(old,got)
record_path=Path('campaign-code/theory384/root/candidate-records-v1.json')
sourcepaths=[
 'campaign-code/theory384/root/prismatic/derived-limit-proof-v1.md',
 'campaign-code/theory384/root/prismatic/cm-descent-proof-v1.md',
 'campaign-code/theory383/review-prismatic/review.md',
 'campaign-code/theory383/root/prismatic/sources/bkf-cm-1707.08857.txt',
 'campaign-code/theory383/root/prismatic/sources/bkf-cm-erratum.txt',
 'campaign-code/theory383/root/prismatic/sources/bms-integral-padic-hodge.txt',
 'campaign-code/theory379/geometry/primary-proofs-v1.md',
 'campaign-code/theory384/root/prismatic/sources/stacks-0CQC.html',
 'campaign-code/theory384/root/prismatic/sources/stacks-091N.html',
 'campaign-code/theory384/root/prismatic/sources/stacks-0BKF.html',
 'campaign-code/theory384/root/prismatic/sources/lubin-tate-web-rendered-v1.txt']
records=[dict(
 id='t384-CM-Nygaard-derived-Witt-comparison-failure',decision='QUALIFY',admissible=True,
 authority='Independently reconstructed written derived-module mathematics using the accepted actual finite geometric adapter; finite arithmetic separately checked.',
 qualification='Derived3-complete ordinary module categories only. No solid/topological realization. Restore both nonzero degree positions under the geometric odd shift. Review corollaries require root adjudication.',
 reviewed_statement='D=(W derived-tensor Rlim L_s)^completed has H0=W^2 and H1=B_W; B_W is complete torsion-free with residue Q. Specialized finite tower has zero derived limit, so comparison fails. In addition, the canonical unit B→B_W is an isomorphism and W(m)B=0; when C=C3 each Q_j and B_j is nonzero.',
 retained_residual='Compute dimensions/ranks or an actual infinite representative, construct solid/topological realization and comparison, and retain the full original-carrier obligations.',
 new_review_deductions=['B descends canonically to W and B→B_W is an isomorphism, proved both by derived Nakayama and an explicit Teichmuller-root annihilator argument.','For C=C3, tilt separability follows from the countable discrete quotient inverse limit; both row defects Q_j are nonzero by nested-coset diagonalization.'],
 broader_parent_closed=False,native_composable=False,formal_verification=False),dict(
 id='t384-CM-elliptic-Lubin-Tate-arithmetic-descent',decision='QUALIFY',admissible=True,
 authority='Written source-dependent arithmetic descent with independent rational-map and formal-parameter reconstruction.',
 qualification='Specify C=completed Kbar for K=Q3(i), or supply compatible continuous G_K-action. Continuity follows from identification with actual geometric descent. Explicit target direction is fG_g=q_g^r G_gf.',
 reviewed_statement='The actual formal elliptic group is Lubin–Tate for pi=-3; H1 uses the inverse Tate character. In the retained eigenbasis its actual G_K-descent is diag(u_g h_g,phi(u_g h_g))g, with h_g=conjugate(chi(g))^-1; entries are integral units, the Frobenius square and cocycle law hold, and the divided-map target twist is retained.',
 retained_residual='The remaining G_Q3 coset, numeric period coordinates/arbitrary Galois-element algorithm, actual filtered/solid comparison and original-carrier tensor map remain pending.',
 broader_parent_closed=False,native_composable=False,formal_verification=False),dict(
 id='t384-CM11-elliptic-H1-slope-separator',decision='QUALIFY',admissible=True,
 authority='Independently reconstructed exact finite-field arithmetic plus smooth-proper comparison and isocrystal slope theorem; accepted absolute simplicity used as necessary input.',
 qualification='No nonzero abelian group homomorphisms or H1 isocrystal maps; this is not a prohibition on constant maps, translations, higher tensors or cycle correspondences.',
 reviewed_statement='CM11 zeta numerator is 1+24T^5+243T^10, with slopes1/5 and4/5 each fivefold. Independent Euler sums confirm n=1..8. Elliptic slopes1/2 share none, so rational crystalline H1 Hom groups vanish both directions; absolute simplicity excludes characteristic-zero abelian group homomorphisms both directions.',
 retained_residual='Construct and test higher tensor/correspondence routes retaining weights, slopes, integral lattices, algebraic realizations and effectivity.',
 broader_parent_closed=False,native_composable=False,formal_verification=False)]
assert {r['id']for r in records}=={r['id']for r in json.loads(record_path.read_text())['records']}
out=dict(schema='Theory384PrismaticIndependentReview-v1',status='QUALIFIED-ADVISORY',automatic_promotions=0,
 input_primary_seal=pin(primary),input_records=pin(record_path),primary_seal_files_verified=len(seal['files']),records=records,
 source_inputs=[pin(p)for p in sourcepaths],proof=pin(D/'fullmathreview.md'),
 independent_checks=[pin(D/'independent-arithmetic-v1.json'),pin(D/'independent-service-v1.json')],
 primary_web_reinspection=['https://stacks.math.columbia.edu/tag/0BKF','https://kskedlaya.org/cft/sec_lubin-tate.html'],
 service_review=dict(id='t384-cm-roos',decision='ADMIT-AS-CHECKED-INSTANCE',direct_calls=20,independent_parameter_cases=512,public_dispatcher_tested=False,native_ports=0,
 qualification='Only finite specialized Roos equations and rational tail bounds. Direct parser duplicate-key handling is not automatically a public wrapper guarantee.'),
 root_adjudication_required=True,root_authority_mutated=False,primary_files_modified=False,
 new_review_corollaries_require_root_adjudication=True,mathematical_family_count=3,extra_independent_families_from_receipts=0,
 estimated_substantive_effort=dict(total=4.5,actual_paper_to_execution=1.5,unit='Estimated substantive units, not elapsed time; exact receiver implementation and independent guard validation.'),
 validation_note='The first arithmetic run completed all mathematical assertions then failed Sage Integer JSON serialization; integer normalization was corrected and final run passed. No primary mathematics was changed.')
save('review-v1.json',out)
files=[p for p in D.iterdir()if p.is_file()and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory384PrismaticIndependentReviewSeal-v1',status='SEALED-ADVISORY',automatic_promotions=0,files=[pin(p)for p in sorted(files)]))
print(json.dumps(dict(status='SEALED-ADVISORY',records=len(records),files=len(files),review=pin(D/'review-v1.json'),seal=pin(D/'seal-v1.json')),sort_keys=True))
