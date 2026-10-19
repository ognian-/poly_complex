import json,pathlib,re,hashlib,collections
O=pathlib.Path(__file__).resolve().parent
rs=[json.loads(x) for x in (O/'repairs-draft.jsonl').read_text().splitlines()]
titles={
'2610.22111':'The monodromy conjecture for high-order poles, and norms of residue antiderivatives',
'2610.20430':'Deformations of Holomorphic $p$-Contact Structures',
'2610.20044':"Markman--Markushevich principle and Lagrangian fibrations on O'Grady six-manifolds",
'2610.13645':'Finding the Birman-Series set',
'2610.13931':'Constructive Bounds for the Topological Expressivity of Neural Networks',
'2610.08342':'Stable constant mean curvature disks with circular boundary in homogeneous three-manifolds',
'2610.08163':'Complete non-orientable minimal surfaces of finite total curvature: Approximation and interpolation',
'2610.22248':'Evolution algebras: a survey of results and a list of open problems',
'2610.18689':'Classification of $3$-dimensional unital commutative algebras',
'2610.14010':'The geometric classification of Novikov--Poisson and Gelfand--Dorfman algebras',
'2610.12583':'Global obstruction property and its applications',
'2610.12478':'Operator Algebras and Their Applications (Part 1)',
'2610.12479':'A unified approach to the definition of anti-algebras',
'2610.12481':'Quasi-derivations of Block Lie algebras $\\mathcal{B}(q)$',
'2610.11406':'A Counterexample to Left-Right Symmetry for Diagonal Auslander-Regularity',
'2610.18876':"Complete counterexamples to Mubayi's supersaturation conjecture for graphs",
'2610.11829':'A rank bound for bases and circuits in binary matroids',
'2610.11426':'The chromatic number of the associahedron: simple and logarithmic',
'2610.10035':'The tableaux monoid: a rewriting-theoretic approach',
'2610.09362':'The Higher-order Stirling Triangles',
'2610.08865':'Distributions of Mesh Patterns of Short Lengths on Separable Permutations',
'2610.11979':'Tensor Triangular Geometry of BAND Algebras',
'2610.12087':'Group maps on initial intervals',
'2610.19534':'On a problem on partitions into distinct primes',
'2610.12169':'Geometric families of multiple elliptic Gamma functions and arithmetic applications, III: Higher elliptic units',
'2610.12032':"Further bounds in the polynomial Szemerédi theorem",
'2610.10881':'Equidistribution of number theoretic point sets in the torus and the sphere in Wasserstein metric and $L^2$ discrepancy',
'2610.10572':'The Integer Values of $\\sum_{i=1}^{n}\\frac{1}{\\gcd(n,i)}$',
'2610.08633':'Local newforms, Paškūnas-Stevens Whittaker functions, and explicit test vectors for GL(n) × GL(n)',
'2610.07538':'Primitive normal progressions in finite fields',
'2610.07375':'On eutactic forms',
'2610.21077':'Adaptive Randomized Neural Networks for PDEs: Structure-Aware Feature Redistribution and Residual-Driven Block Enrichment',
'2610.12821':'A kernel-independent precorrected-FFT method'}
questions={
'2610.21822':('integral_group','Can the weighted cluster character and z→X_delta specialization produce a guarded cluster-tube embedding checker, restricted to coefficient-free acyclic affine skew-symmetric exchange matrices?'),
'2610.22111':('geometry','Can the explicit eigencycle construction be reconstructed on a small resolved polynomial at a pole of order at least n−1, while retaining the exceptional-stratum and motivic-pole guards?'),
'2610.20430':('geometry','Which non-jumping H^(p,0) assumption makes p-contact existence deformation-open, and does a receiver family satisfy it together with dimension n=2p+1=4l+3?'),
'2610.20044':('geometry','Can a receiver nef BBF-isotropic class be placed in the Markman–Markushevich parameter space modulo Tate–Shafarevich twists, without promoting conjectural O’Grady-six consequences?'),
'2610.12071':('geometry','Can the canonical-degree-zero rational curves in Picard modular threefold compactifications supply a hostile control against unguarded ampleness or interior-curve exclusion?'),
'2610.11802':('integral_group','Can invertibility of integers on the base be tracked against the reduced affine-line motivic suspension spectrum, with regularity and prime-inversion guards explicit?'),
'2610.09714':('geometry','Can the rank-one Ax–Schanuel statement certify a receiver bi-algebraic coset obstruction, without importing the excluded triple-torus or Qbar assertions?'),
'2610.21953':('integral_group','Can a finite filtered complete L-infinity example reconstruct the Postnikov invariant and its image under integration, retaining nilpotence, completion and rational coefficients?'),
'2610.20376':('integral_group','Can filtered cosheaf Morse cancellation be reconstructed as an exact chain equivalence with invertible matched maps, preserving the filtration and persistence output?'),
'2610.19012':('integral_group','Which historical Segal construction in this survey could reopen a currently guarded group-completion or higher-category receiver question?'),
'2610.10402':('integral_group','Can the explicit Cech-to-holonomy equivalence for discrete 2-group bundles on S² be checked for a finite categorical extension (G,A,alpha), including its 3-cocycle coherence?'),
'2610.13897':('analysis','Does the reported Lean endpoint type faithfully express geometric geometrization and have an audited axiom/dependency closure? This packet contains author report only, no local Lean verification.'),
'2610.12930':('analysis','Can the trace-derived quadratic Ricci identity be reconstructed on a cyclic-parallel soliton example and tested against the exact rigidity assumptions?'),
'2610.12548':('analysis','Do the triality-rotated connections preserve the receiver metric and Dirac conventions, and does the bi-invariant Cartan–Schouten family provide an exact control?'),
'2610.12446':('geometry','Does the non-injectively immersed section of a polar SU(3) action obstruct any receiver step that silently replaces immersed sections by embedded sections?'),
'2610.08615':('analysis','Can distributional scalar-curvature positivity be used under the precise W^(1,p), p>n and decay tau>(n−2)/2 assumptions, without silently restoring smoothness at infinity?'),
'2610.08891':('integral_group','Can finite conjugates generating a nonamenable subgroup yield the claimed exponential centralizer cogrowth and C*-simplicity under rapid decay and trivial amenable radical? No Lean claim is locally verified.'),
'2610.22248':('integral_group','Can an explicit small evolution algebra realize a chosen finite automorphism group over the stated field, with simplicity and algebraic-group versus rational-point meanings distinguished?'),
'2610.18689':('integral_group','Can trace-kernel decomposition and automorphism orbits of symmetric bilinear forms yield an independently checked 3-dimensional complex unital commutative algebra classifier?'),
'2610.14010':('integral_group','Can one degeneration and its obstruction be reconstructed in the 3-dimensional complex Novikov–Poisson or Gelfand–Dorfman classification?'),
'2610.12583':('integral_group','Can the global obstruction property be certified on a bounded Artin-algebra family through repeated nonprojective summands in syzygies, without generalizing beyond finitely generated modules?'),
'2610.12479':('integral_group','Does the proposed common definition of anti-algebras induce a receiver-local identity checker with the characteristic and operadic duality conventions recorded?'),
'2610.12481':('integral_group','Which parameter values q admit exceptional quasi-derivations of Block Lie algebras, and can a finite-degree identity test expose the necessary parameter guards?'),
'2610.11406':('integral_group','Can the explicit global-dimension-three algebra reconstruct failure of left-right diagonal symmetry and thereby guard variance-sensitive homological transfers?'),
'2610.21812':('integral_group','Can the rank-at-most-three Orlik–Solomon-to-Tutte determination be reconstructed on small matroids without extending its rank bound?'),
'2610.11829':('integral_group','Can exact enumeration verify 2b≥(r+1)d and its Fano equality guard for small nonempty simple binary coloop-free matroids?'),
'2610.10035':('integral_group','Can the finite quadratic convergent column presentation and coherent higher-dimensional relations be checked for a bounded tableaux alphabet, distinguishing biautomaticity from coherence?'),
'2610.09953':('integral_group','Can snake-graph path weights yield an exact q-rational identity with orientation and normalization guards?'),
'2610.09990':('geometry','Can the claimed Mahler-volume/flag-number relation be evaluated on a low-dimensional polytope hostile control before any broader convex-geometric transfer?'),
'2610.09443':('integral_group','Can admissible clique-tree orientations be reduced to a separate 2-SAT checker for chordal L-EPG graphs while preserving fixed-tree versus tree-search distinctions?'),
'2610.11979':('integral_group','Can the Balmer spectrum and stable-subset ideal classification for finite left regular bands be reconstructed on a tiny band, retaining R Noetherian and non-rigidity guards?'),
'2610.12087':('integral_group','Can a proposed nonabelian initial-interval multiplication map be checked as a finite table under the exact size and partial-product assumptions?'),
'2610.13919':('analysis','Can the Meijer-G derivative identity and one conservative-matrix-field recurrence for Euler’s constant be independently reconstructed with branch and asymptotic error guards, without an irrationality claim?'),
'2610.12169':('analysis','Can a low-degree higher-elliptic-Gamma cocycle evaluation be reproduced with cycle and congruence data pinned, keeping algebraicity of higher elliptic units conjectural?'),
'2610.10881':('analysis','Can a fixed torus or Fibonacci-sphere point set compare exact Wasserstein/discrepancy scaling against random controls under the paper’s metric normalization?'),
'2610.07375':('geometry','Can a bounded positive-definite eutactic-form enumeration retain GL_n(Z) equivalence and distinguish class counts from automorphism bounds?'),
'2610.21077':('analysis','Can frozen-operator proposal screening and nonlinear residual acceptance become a guarded numerical proposal checker, with the conditional discrete error estimate kept separate from analytic correctness?'),
'2610.19637':('analysis','Which explicit noise-level dependence is needed for a receiver neural inverse solver to satisfy the stated regularization framework, rather than treating training regularization as stability?'),
'2610.12821':('analysis','Can pointwise-kernel proxy shells and spreading grids accelerate a receiver sum with independently measured error, without presuming Green-identity structure or exactness?'),
'2610.06459':('analysis','Can delta redistribution preserve a receiver steady-state residual while retaining its small-cell stability assumptions and explicitly accounting for lost monotonicity?')}
questions.update({
'2610.19243':('analysis','Can the claimed higher-order Briot–Bouquet classification be independently stress-tested on entire and meromorphic solutions, preserving P nonzero, irreducibility and degree qualifications rather than accepting the headline conjecture claim?'),
'2610.13931':('integral_group','Can the proposed topological expressivity invariant be computed for a small network and compared with decision-boundary Betti numbers under the exact regression/classification setting?'),
'2610.13645':('geometry','Can the finite simple-extension criterion quantitatively certify proximity to a geodesic lamination, with length 2 log(1/epsilon)+20 and epsilon<1/10 retained?'),
'2610.08163':('geometry','Which approximation/interpolation hypotheses preserve completeness, nonorientability and finite total curvature simultaneously for a receiver minimal-surface construction?'),
'2610.21946':('integral_group','Can finite abelian Cayley character calculations reproduce one positive and one negative Grover-walk perfect-state-transfer case, restricting to the specified vertex-type states?'),
'2610.08394':('analysis','Can the proposed Markov process generate an exact finite MSTD-set control with its long-run probability claim kept distinct from finite observed frequencies?')})
for r in rs:
 ident=r['arxiv_id']
 if ident in titles:r['recovered_title']=titles[ident];r['title_recovery_method']='manual transcription/whitespace normalization from pinned source header'
 # Add marker-local evidence beyond the generic header, not invented abstract recovery.
 for sp in r['source_pins']:
  p=pathlib.Path(sp['path'])
  if p.suffix!='.tex':continue
  raw=p.read_text(errors='replace');cleaned=re.sub(r'(?m)(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),raw)
  pats=[r'(?i)\bAbstract\b',r'\\icmltitle\{',r'EnglishTitle\{']
  for pat in pats:
   for m in list(re.finditer(pat,cleaned))[:2]:
    a=max(0,m.start()-500);z=min(len(raw),m.end()+3500)
    sp['ranges'].append(dict(start_line=raw.count('\n',0,a)+1,end_line=raw.count('\n',0,z)+1,kind='manual metadata marker window'))
    r['bounded_metadata_excerpts'].append(dict(path=str(p),start_line=raw.count('\n',0,a)+1,end_line=raw.count('\n',0,z)+1,text=raw[a:z]))
 if ident in questions:
  lane,q=questions[ident];r.update(triage='retain guarded question for '+lane,proposed_lane=lane,promising_question=q)
 else:r['triage']='bounded header reviewed; no specific receiver construction established; retain searchable metadata and reopen on matching producer'
 if ident=='2610.18943':r.update(triage='unresolved PDF metadata; retain pending text inspection',promising_question=None)
 r['remaining_missing_fields']=[k for k in r['original_missing_fields'] if not r['recovered_'+k]]
 r['metadata_status']='recovered requested fields' if not r['remaining_missing_fields'] else 'bounded source excerpt retained; incomplete extraction'
 r['guards']=['Header/abstract claim is source-scoped and unverified.','No atlas mutation, native execution, novelty finding, or automatic promotion.','A relevance triage is not an exclusion verdict.']
 if ident=='2610.13897':r['guards'].append('Formalization claims are author report only; no local Lean build, theorem-semantic audit, axiom audit, or external repository inspection.')
(O/'repairs.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rs))
inv=[json.loads(x)for x in (O.parent/'inventory-v1.jsonl').read_text().splitlines()]
expected={r['arxiv_id']for r in inv if r['available'] and(not r['title'] or not r['abstract'])}
assert len(rs)==len(expected)==70 and {r['arxiv_id']for r in rs}==expected
assert all(r['source_pins'] and r['bounded_metadata_excerpts']for r in rs)
report=dict(schema='wave46-metadata-repair-v1',rows=70,all_available_missing_metadata_accounted=True,source_mirror_read_only=True,inventory_v1_sha256=hashlib.sha256((O.parent/'inventory-v1.jsonl').read_bytes()).hexdigest(),repaired_titles=sum('title'in r['original_missing_fields'] and bool(r['recovered_title'])for r in rs),repaired_abstracts=sum('abstract'in r['original_missing_fields'] and bool(r['recovered_abstract'])for r in rs),fully_recovered=sum(not r['remaining_missing_fields']for r in rs),guarded_questions=sum(bool(r['promising_question'])for r in rs),automatic_promotions=0,pdf_limitation='2610.18943 PDF signature pinned; pdftotext and Python PDF libraries unavailable, no text inspected',validation='exact ID-set equality, uniqueness, every row pinned and excerpted; metadata incomplete where marked')
(O/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
(O/'findings.md').write_text('# Wave46 missing-metadata repair and bounded semantic triage\n\nAll 70 available inventory rows missing title or abstract are accounted for in `repairs.jsonl`; original inventory and existing lane packets are unchanged. This is a pre-campaign advisory packet, with no authoritative mathematical integration.\n\nThe braced extractor now counts preceding backslash parity; titles containing `\\texorpdfstring{\\\\}{}` are recoverable. Nonstandard bilingual metadata, manually typeset titles, input abstract files and environment variants are recovered where directly parseable. Manual abstracts remain bounded excerpts rather than being presented as complete extracted abstracts. Source paths, complete-file SHA-256 digests, and inspected line windows accompany every row.\n\nThe most consequential metadata misses expose distinct questions: cluster-tube embeddings (2610.21822); p-contact deformation guards (2610.20430); Markman–Markushevich twists and conjectural O’Grady consequences (2610.20044); affine-line motivic coefficient guards (2610.11802); rational Postnikov integration (2610.21953); filtered cosheaf Morse reduction (2610.20376); S² discrete-2-group holonomy (2610.10402); tableaux coherent rewriting (2610.10035); non-rigid band-algebra tensor geometry (2610.11979); Meijer-G recurrence construction (2610.13919); and pointwise-kernel pcfft (2610.12821). The packet preserves these as questions, not accepted transfers.\n\n2610.08891 reports a finite-conjugates argument leading to centralizer cogrowth and C*-simplicity. Its narrative explicitly distinguishes an earlier LLM/Lean report from the authors’ written proof. 2610.13897 reports a Lean geometrization formalization, but this packet supplies no local Lean build or axiom/theorem-semantic audit. Both retain source-scoped authority only.\n\n2610.18943 contains PDF bytes named `.tex`; its digest and signature are pinned, but PDF text remains pending because no pdftotext or Python PDF parser is installed. Two unavailable inventory rows are outside this repair set and remain the root inventory’s obligations. Book-length sources retain bounded introductory/header windows; missing metadata is not evidence of mathematical irrelevance.\n\nNo benchmark, atlas, grammar, trajectory or execution work was attempted in this bounded support lane. No commits were made.\n')
print(json.dumps(report,indent=2))
