from pathlib import Path
import json,hashlib,subprocess,datetime
D=Path(__file__).parent; ROOT=D.resolve().parents[2]
def get(f):return json.loads((ROOT/f).read_text())
def pin(p):
    p=Path(p); b=p.read_bytes(); return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
# Each entry concerns the submitted local claim, never its broader completion test.
A={
8:('accept','Gamma change of variables and negative-binomial stopping calculation are valid under declared independent streams; geometric access is separate.','written proof and physical code read; independent physical probe'),
9:('restrict','The derivative-sign box optimum concerns the quartic ratio. The independent matrix-log result certifies one actual finite point, not the actual full box/global/angular optimum.','written expansion and certificate statement reviewed; numerical optimization not independently replayed'),
10:('accept','Smooth elliptic core and Markov-resolvent return bound are valid; ancillary traceless constant proves reverse error one.','written functional-analytic argument reviewed'),
11:('accept','OU odd kernel, positive Doob transform and Gaussian integral yield the stated entrance density; the singular conditioned limit keeps absorption.','written transformations and endpoint argument reviewed'),
12:('accept','The branch gap and Robin ground-state shift give the stated bounded obstruction and new domain map, without excluding noninvertible CP maps.','written spectral/domain calculation reviewed'),
13:('accept','Mellin cutoffs and shared retained-shape majorant control both endpoints; p must be below the actual interval-lower retained shape. Positive atomic convergence is an infinite representation only.','proof and raw checker arithmetic reviewed; dyadic endpoint audit'),
14:('accept','Bounded Beta-prime observers have the stated Stein cancellation; shared legs retain a positive Gram. Learned arm abstention is not a ranking result.','written derivation and authority boundaries reviewed; trajectory root-owned'),
26:('restrict','Canonical Witt specialization and finite split Roos comparison are valid. No original infinite analytic/solid model or product/tensor exchange is thereby constructed.','written argument, finite matrices and exact BMS/omega source windows reviewed'),
27:('accept','Surjective reductions compute scalar derived completion as c0; degreewise-free unbounded example is valid. Uniform tails do not establish arbitrary solid comparison or kill Bhat.','written derived-completion argument reviewed'),
30:('accept','Transported logarithmic endpoint gluing represents the full angular torus and its actual state/symbol. Original force, history access and full marked carrier are separate.','written coordinate/domain proof and density code reviewed'),
34:('accept','Uniform ellipticity on the compact torus gives the smooth spectral core; spectral theorem yields the stated L2 sector estimate, not infinity/complete contour bounds.','written functional-analytic proof reviewed'),
35:('restrict','Pair inequality is valid and finite spectral overlaps preserve it. C exp(3N) with fixed positive floor gives the one declared diagonal limit; C=64 numerical rows do not certify the original metric constant or joint UI.','written inequality and limit argument reviewed'),
41:('accept','Derivative error uses positive endpoint oscillations plus both tails and full prefactor. Ordered two-atom rational features are identifiable at three distinct dampings; unrestricted/moving-law/Fisher claims excluded.','proof and derivative code reviewed; exact source double-shift window reviewed'),
45:('restrict','Finite faithful-ancilla witness and preserved fixed algebra are scoped computational results. Neither the stated lower constant nor the witness proves sharpness.','written source calculation and receipt inspected; finite search not independently replayed'),
49:('restrict','Changed execution of the existing Euler native component is a bounded receipt, not registration of any new native analytic checker or physical-law cast.','native receipt boundaries inspected; root wrapper outside review'),
52:('accept','Same geometric normalizer and full angular seam are valid angular partials; full Work2 marked-state/force equivalence remains absent.','proof/code reviewed and changed geometric probe passed'),
59:('accept','Weil-Brezin reindexing and normalized adjoint coefficients are exact for positive central frequency; operator closure uses matched evolving positive metrics and smooth cores.','written global/domain review and changed n3,m3,j2 probe passed'),
62:('accept','Orthogonal expectation differences give closed forms/cores; positive norm-convergent expectation mixtures are normal CP. Nonproduct PB eigenvalues do not identify canonical zeta state.','written infinite proof and finite reconstruction code reviewed'),
64:('accept','O(16^-k) clock remainder gives holomorphic correction for Re(t)>tc-2 and preserves the vertical poles. Reflection gives the complex-slope Gamma formula for the pole term only.','written normal-convergence and reflection arguments reviewed'),
65:('accept','Rank-two density formula, Cauchy Laurent tail and directed box integrals justify correlations/CDF. Conditional uniformization requires actual continuous coordinate access.','written proof/code reviewed; changed order13 cutoff5/11 and hostile cutoff probe passed')}
I={
1:('accept','Original period-derived integer boxes and exact relation enumeration recover all162 sectors/105minima; all primary duals,104strict secondary bounds and repaired220 KKT pass.','independent complete certificate reconstruction at new t14'),
2:('accept','Declared product rank2 graph satisfies source branching/irreducibility/diameter conditions; original length3 edge-image factorization has no intermediate source object.','written construction and exact Farsi source windows reviewed'),
3:('accept','Original addressed rectangle is an actual disk; adjoining q and the q-minus-disk sphere gives dq=dv,dt=q-v and the stated free integral contraction.','written topological construction and signed address-generation code reviewed'),
4:('accept','Associative commutator identity is the stated Jacobi consequence; applying it to the existing normalized filler preserves other zero faces. Only this overlap is claimed.','written identity and expansion/filler code reviewed; 672-term list not independently reexpanded'),
5:('accept','Saved A5 kernel is independently saturated rank29 and the submitted generation matrix has29unit Smith entries. Literal multiplication code preserves skew signs.','independent kernel/Smith check; multiplication-coordinate generation code reviewed but not regenerated'),
6:('restrict','New flipped cylinder fits the displayed endpoint clearance in the declared encoding. Its saved mass is Bernoulli disclosure, not a geometric-density integral of the actual physical itinerary.','written distance/mass proof and construction code reviewed'),
7:('accept','Tensor and marked-column Jacobian transport give invariant energy; unchanged numerical column is a legitimate hostile. Pole/domain restriction retained.','written nonlinear tensor calculation reviewed; rational value not recomputed'),
16:('accept','Same genuine signed original2/3cell attachment as test3; integral contraction is stable under coefficient tensoring.','same mathematical family as test3, counted once'),
25:('restrict','Use H0=Z^3 for the displayed integer matrix model and H0=Z_2^3 after base change to actual Q2 lattice modules. Chosen representative cosheaf needs rescaling comparison and does not meet complex-toric source hypotheses.','written lattice/coefficient construction reviewed; full Smith computation not independently replayed'),
28:('accept','Integral alpha,beta,theta cocycles and primitive cycle/tori yield the stated bar-to-CW homology comparison for the changed nonabelian nilmanifold.','written cochain and homology proof reviewed'),
36:('accept','Fixed new force and weighted Hamiltonian velocity have the declared seam and a local nonzero pressure-curl obstruction. This does not recover original force.','written local obstruction reviewed; symbolic value not independently recomputed'),
37:('accept','Same nilmanifold comparison and degree n^4 cochain correction as test28; orientation and nonabelian-source change retained.','same mathematical family as test28, counted once'),
38:('accept','Tree Bestvina-Brady presentation is F3; Cayleytree resolution is exact. The character-specialized kernel remains dimension2 and cannot inherit finite-group acyclicity.','written free-group/tree proof and source bar-resolution convention reviewed'),
39:('accept','Collapsing the original2skeleton then assigning three integer degree cochains defines a genuine map to the three3sphere target; this is topological, not an MHS realization.','written geometric map construction reviewed; evaluation matrix not independently replayed'),
40:('accept','Recorder partial injectivity is now independently established for every allowed local transition; actual asynchronous two-component square remains distinct from one deterministic-machine diamond.','independent16683transition check and new500step forward/inverse run'),
42:('accept','All three invariant elliptic quotient equations independently hold; prime-to3 norm projectors split H1 overZ2. Distinct nonzero geometric2torsion points give only a mod2 marking.','independent quotient algebra; written Z2 norm/projector and mod2 pairing proof reviewed'),
44:('accept','For principal Arg in(-pi,pi], the logarithm cancels the imaginary part and returns floor(Re u), including integers. Alternate branch changes integer boundary.','written branch identity reviewed'),
46:('restrict','Ordinary chain lift is actual via PS=I and Pdelta=0. Failure of the lower-identity signedmod32 lift is not a no-go for corrected lower maps, and its Bockstein test passes.','written algebraic proof and stated signed counterexample reviewed; full matrices not independently replayed'),
48:('accept','In characteristic2 the nilpotent unit group has exponent dividing16, so11 inverts cubing. The degree1 etale3 quotient reduction kills the critical jet as claimed.','written finite-ring and Kummer argument reviewed'),
53:('accept','Same recorder/product-square family as test40; the saved square prism passes an independent integer chain-homotopy identity.','native inverse plus independent prism check; counted once withtest40'),
54:('restrict','Retain the4/2048/4 full fibres and4/32/4 invariant fibres as scoped exact computational evidence for the named retained group; no full-automorphism classification or fresh independent exhaustive proof is supplied by this review.','written enumeration design and output statement read; all486wall enumeration not independently replayed'),
55:('accept','Same Work2 family as test1 plus independently checked original324x486 coboundary filling, denominator clearing and half-open rounding bound3.','independent exact verification; finite l1 volume only'),
58:('accept','Same integral nilmanifold comparison; complete nonoverlapping semisimplicial subdivision and original abelian Work2 target map still missing.','same mathematical family as test28, counted once'),
67:('accept','Same branching rank2 source/Farsi application as test2; dimension2 cannot retain a nonzero Heisenberg degree3 class.','same mathematical family as test2, counted once')}
ar=get('campaign-code/theory390/analytic/proposed-records-v1.json')['records']; ir=get('campaign-code/theory390/integral-history/per-test-results-v1.json')['rows']
rows=[]
for lane,rr,lookup in [('analytic',ar,A),('integral-history',ir,I)]:
    for r in rr:
        t=r['test_ordinals'][0] if lane=='analytic' else r['ordinal']; verdict,reason,level=lookup[t]
        rows.append({'lane':lane,'test':t,'claim_id':r['id'],'verdict':verdict,'reason':reason,'review_depth':level,'full_parent_closed':False,'automatic_promotions':0})
assert len(rows)==44
claims={'schema':'Theory390FreshAnalyticIntegralClaimReview-v1','role':'fresh skeptical and exact-source reviewer','rows':rows,'all_claim_statements_read':True,'independent_reconstruction_is_selective':True,'requested_correction_test25':'Distinguish finite integral matrix H0=Z^3 and actual 2-adic coefficient H0=Z_2^3.','root_wrapper_reviewed':False,'source_shared_work_counted_once':[13,22],'unreviewed':['Fresh full-text reading of every cited source','Independent replay of the complete quartic/population numerical searches','Independent replay of486wall-fibre enumeration','Independent reconstruction of all lattice-intersection Smith matrices','Independent replay of full signed torsor matrices','Every successor binding individually','Root analytic public wrapper and registered services','Formal Lean proof'],'automatic_promotions':0,'authoritative_edits':False}
(D/'claim-review-v1.json').write_text(json.dumps(claims,indent=2)+'\n')
receipts=[]
for f,field in [('campaign-code/theory390/analytic/seal-v1.json','artifacts'),('campaign-code/theory390/integral-history/advisory-seal-v1.json','files')]:
    errors=[]; entries=get(f)[field]
    for entry in entries:
        p=Path(entry['path']); p=p if p.is_absolute() else ROOT/p
        actual=pin(p)
        if actual['sha256']!=entry['sha256'] or actual['bytes']!=entry['bytes']:errors.append(entry['path'])
    assert not errors,errors
    receipts.append({'seal':pin(ROOT/f),'verified_files':len(entries),'mismatches':errors})
out={'schema':'Theory390AnalyticIntegralFreshReviewSeal-v1','sealed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'input_packet_integrity':receipts,'reviewed_claims':44,'per_claim_dispositions':{'accept':sum(x['verdict']=='accept'for x in rows),'restrict':sum(x['verdict']=='restrict'for x in rows),'reject':sum(x['verdict']=='reject'for x in rows)},'files':[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json'],'root_adjudication_required':True,'all_broader_bindings_remain_pending':True,'automatic_promotions':0}
(D/'seal-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'reviewed_claims':44,'dispositions':out['per_claim_dispositions'],'input_files_verified':sum(x['verified_files']for x in receipts)},indent=2))
