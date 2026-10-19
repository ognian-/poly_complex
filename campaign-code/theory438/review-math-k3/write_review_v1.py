from pathlib import Path
from hashlib import sha256
import json
P=Path(__file__).resolve().parent;R=P.parents[2]
paths=[
'campaign-code/theory438/root/k3/actual-kummer-proof-v2.md',
'campaign-code/theory438/root/k3/actual-kummer-proof-v1.md',
'campaign-code/theory438/root/k3/explicit-donor-cover-v1.md',
'campaign-code/theory438/root/k3/kummer_quotient_checker_v1.py',
'campaign-code/theory438/root/k3/validate_v1.py',
'campaign-code/theory438/root/k3/donor_cover_check_v1.py',
'campaign-code/theory438/root/k3/sources/schutt-shioda-0907.0298v3.pdf',
'campaign-code/theory438/root/k3/sources/schutt-shioda-0907.0298v3.txt',
'campaign-code/theory437/k3/sources/morrison-k3Picard-1984.pdf',
'campaign-code/theory437/k3/integral-lattice-proof-v2.md',
'campaign-code/theory437/k3-successor/involution-derivation-v1.md',
'campaign-code/theory438/review-math-k3/independent_k3_v1.py',
'campaign-code/theory438/review-math-k3/independent-k3-output-v1.json',
'campaign-code/theory438/review-math-k3/independent_octic_v1.py',
'campaign-code/theory438/review-math-k3/independent-octic-output-v1.json']
def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
out={
'schema':'Theory438FreshK3MathematicalReview-v1','status':'RECOMMEND-SCOPED-ACCEPTANCE-TO-ROOT','automatic_promotions':0,'atlas_mutations':0,
'role':'Fresh independent skeptical mathematical reviewer; root remains sole admission authority',
'final_proof':'campaign-code/theory438/root/k3/actual-kummer-proof-v2.md',
'source_review':[
 {'source':'Schuett-Shioda arXiv0907.0298v3, locally pinned PDF/text','passages':['section4.5 Table1','Lemmas7.3 and7.4','Theorem11.5','section11.8 Table4','section11.10'],'binding':'Orders3,3,2,4 give I0*,I0*,IV,IV*. Component groups force prime2 corrections only at I0* and prime3 only at IV/IV*. Table4 yields maxima2 in each case; height4+2(P.O)-corrections excludes torsion. Determinant144 follows from the actual trivial lattice once rank18 is known.'},
 {'source':'Morrison1984 pinned scanned PDF','passages':['p.115 Proposition4.3','p.115 Corollary4.4(ii)','p.115 proof of Corollary4.4','p.116 Lemma5.2'],'method':'Visually inspected source page images; empty extracted OCR was not treated as evidence.','binding':'The rank18 criterion requires U(2) plus an even scaled rank2 lattice, which the actual target has. The proof explicitly equates Kummer property with primitive T(Y) embedding into U(2)^3, validating the rank-jump use. Symplectic involution quotient has eight points and resolved K3 target.'}
],
'accepted_written_derivations':[
 {'claim':'Actual nonisogenous quotient is Kummer and the displayed involution is Shioda-Inose','reason':'The invariant function field comes from the actual inherited involution, and x=dX,y=dv gives the displayed Y. The graph pushforward is integral before applying the determinant argument; its norm gives pairing multiplier2. Both rank4 source T(Q)(2) and target T(Y) have determinant144, so the actual inclusion has index1. The primitive embedding and Morrison criterion then apply to this Y, not merely a determinant-matched surface.','guards':'C; a not0,+1,-1; rank4 formula requires E_plus not isogenous to E_omega.'},
 {'claim':'The same actual involution has a Kummer quotient on every smooth parameter, including rank jumps','reason':'The v1 family paragraph was only a proposed extension. Reviewed v2 supplies the missing relative argument: locally constant ADE models admit simultaneous resolutions, the involution has eight disjoint fixed sections in the two smooth fibres r=plus/minus a, and blowing up those sections gives a relative quotient graph. Persistent rank18 divisor lattices are primitive because they equal NS at a nonisogenous point of every disk. Their rank4 orthogonal local systems carry the same constant integral graph isomorphism. At a special point the rational (1,1) portions V_Q,V_Y correspond by the Hodge isomorphism; T_s=V_s-perp intersect M_s gives equality of the exact integral transcendental sublattices. Their primitive embedding into U(2)^3 persists.','guard':'No fixed rank4 Gram at a rank jump; no individual special-fibre Gram, explicit abelian equations or field descent follows.'},
 {'claim':'Abelian NS=U(3), degree3 elliptic addition and absence of principal polarization on the nonisogenous locus','reason':'The discriminant group Z/3 squared and the even unimodular complement calculation force the rank2 NS to U(3), not just determinant9. Its primitive isotropic nef classes are elliptic subgroups of intersection3, so the addition kernel is their order3 intersection. Every NS square is divisible by6, excluding polarization square2.','guard':'These assertions about this NS remain restricted to the nonisogenous locus; do not infer them at rank jumps.'},
 {'claim':'Explicit degree6 E0 times genus2 cover, elliptic quotient quartics, and degree3 correspondence','reason':'The cover substitutions generate a faithful commuting order3/order2 action and have exactly six generic inverse choices. Generic equations and differential pullbacks independently check. The sextic discriminant vanishes exactly at the excluded parameters. Both quartics are smooth on the same guard. On the Jacobian, kappa tau kappa=tau-inverse and 1+tau+tau-squared=0 imply alpha-dual alpha=[3], hence the correspondence is an actual degree3 isogeny. The reciprocal plus quartic has a rational flex P=(0,4/D), whose displayed tangent has triple intersection.','guard':'The E_plus identification via j is only over C and does not establish the old integral H1 marking or arithmetic-field isomorphism.'}
],
'finite_reconstruction':{'artifact':'independent-k3-output-v1.json','method':'Fresh symbolic code imports no campaign mathematical producer for its equation/lattice/curve reconstruction; only afterwards probes the submitted service.','changed_positive':'a=7/4','hostiles':8,'result':'PASS','development_note':'An initial independent test compared differently factored SymPy expressions structurally; replaced by exact rational difference zero before freezing. This was a reviewer test-expression issue, not a source or theorem correction.'},
'resolved_review_issue':{'v1':'Rank-jump paragraph did not specify the relative graph map and the exact special-fibre rational(1,1) orthogonal argument.','v2':'Reviewed strengthened argument explicitly supplies both, including local fixed sections and primitive persistent divisor lattices; acceptance recommendation binds v2 only.'},
'pending_and_nonclaims':[
'Identification of the proposed cyclic3-glued (E_plus times E0)/<(P,(0,i))> with the actual abelian A remains UNPROVED.',
'The displayed P is not yet identified with ker(alpha); the written degree3 correspondence is accepted independently of that identification.',
'No explicit integral H1 marking, abelian equations, Kummer birational formula from that guessed gluing, or abelian field descent is admitted.',
'The finite service certifies only a sufficient rational nonintegral-j nonisogeny locus. Integral j rejection is deliberately conservative, not a proof of isogeny. Other CM fields are not excluded by the geometric theorem.',
'Finite arithmetic, written/source-dependent geometry, and kernel-checked formal proof remain distinct authority levels. No native grammar port is created.'
],
'supplemental_octic_review':{'status':'PASS-SCOPED-INDEPENDENT-RECONSTRUCTION','artifact':'independent-octic-output-v1.json','method':'Reconstructed the literal complete-intersection determinant and all36 unsimplified eta/sine simplex coefficients in Q(zeta16,r); no campaign producer imports.','results':['all128 periods and full36 integral duals','Gram determinant2^276 and Smith32^4,128^16,512^16','eight literal equation conjugations and integral coefficient-action matrices','fixed rank6 and normSmith1,1,2,2,8,8','four integral marked preimages'],'source_review':'Read Degtyarev-Shimada published eq2.1/Thm2.1, Villaflor Thm1.1/Remark3.1 and inherited437 pole-three derivation; Gamma factors reconstructed by duplication/reflection.','boundaries':'Full integral duals prove this span primitive, not all Hodge classes. Norm index is not the entire integral Chow descent image. Rational projector image is not an integral projector. A separate reviewer handles final octic/moving service and descent integration.'},
'inputs':[pin(q)for q in paths]}
(P/'mathematical-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
manifest={'schema':'Theory438FreshK3ReviewManifest-v1','automatic_promotions':0,'files':[pin(str(q.relative_to(R)))for q in sorted(P.iterdir())if q.is_file()and q.name!='manifest-v1.json']}
(P/'manifest-v1.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'status':out['status'],'proof_sha256':out['inputs'][0]['sha256'],'review_path':str(P/'mathematical-review-v1.json'),'files':len(manifest['files'])},indent=2))
