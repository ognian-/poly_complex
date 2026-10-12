"""Serialize the root's explicit37 scoped mathematical decisions after full proof review."""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/';O=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert (q['bytes'],q['sha256'])==(x['bytes'],x['sha256']),x['path']
  else:
   for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def seq(x):return [x] if isinstance(x,str) else x
seals=[D+'review-'+k+('/review-seal-v1.json' if k=='integral' else '/seal-v1.json') for k in ['geometry','integral','analytic','prismatic']]
for p in seals:verify(read(p))
rs=read(O+'selected-records-draft-v1.json')['records'];assert len(rs)==37
reviews={k:{q['id']:q for q in read(D+'review-'+k+'/review-v1.json')['records']}for k in ['geometry','integral','analytic','prismatic']}
service_map={9:['t385-geometry-k3-clifford-component-v1'],14:['t385-sevenary'],15:['t385-local'],18:['t385-exterior'],19:['t385-law'],20:['t385-jets'],21:['t385-transpose'],24:['t385-gamma'],25:['t385-angular'],26:['t385-dirac'],27:['t385-cir'],28:['t385-contact'],29:['t385-thorin'],30:['t385-stein'],31:['t385-history'],32:['t385-sector'],33:['t385-entropy'],35:['t385-cm-solid-prefix']}
# Root-selected current guards replace predecessor-scoped guard descriptions, preserving those descriptions historically.
intguards={
13:['The declared neighboring chamber and weighted wall only; all162 admissible sectors and105 minimizers are certified. The diagonal coordinate metric is retained, not identified with every original geometric metric.'],
14:['Seven-input defect/filler degrees are5/6. The ordinary-carrier contraction does not descend integrally to arbitrary signed coefficients; power3 nonzero witness was stopped by a declared resource bound.'],
15:['Source local system is chi^m and target is chi. For the specified sign character the actual H3 rank is81 and relative boundary image has index2; no ordinary84/80/81 rank substitution.'],
16:['The specified C3 times C2 stabilizer and eight-point fibre only; the sharp factor2 loss is not a universal selector theorem.'],
17:['The old300-column subgroup has index8. The full3990 admissible weight10 inputs give720 nonzero boundaries and an integral right inverse onto the rank300 kernel, killing all three old two-classes. Weight11 remains a resource-bounded unresolved question.'],
18:['The nonunimodular integral presentation retains torsion. The coefficient-graded target class has order2 and satisfies the explicit parity conditions; it is not a primitive marked H1 transfer.'],
19:['The two-atom initialized law is time-dependent, singular to rectangle Lebesgue and not stationary. Local Hamiltonian control interpolation changes the discrete-control category; all-branch forcing remains absent.'],
20:['Full ordered third derivatives use projective external N/D pairs and denominator guards. No original scalar extraction is added. The literal polynomial quotient counterexample rejects the specified exponential extension only.'],
21:['Multiplication by7 on the supplied cyclic Z/n coefficient is separate from the full building-chain coinvariant module. The C((t)) lattice construction retains cocharacter, punctured frame and reference lattice; no C to Q2 field embedding is inferred.'],
22:['For ordered point coordinates(z,y), the retained shear matrix corresponds to(z,y) mapping to(z*y,y). The changed product carrier preserves history as a factor; the original graph-times-torus homomorphism obstruction persists.'],
23:['A planar parameterized singular3-chain has zero associated3-current. Stokes uses a2-form on its2-faces or a1-form on an individual2-face boundary; no dimensionally invalid1-form/3-chain formula survives. Original global forcing, metric and generator map remain open.']}
decisions={}
for i,r in enumerate(rs):
 lane={'integral-history':'integral','root':'prismatic'}.get(r['integration_lane'],r['integration_lane']);q=reviews[lane][r['id']]
 quals=seq(q.get('qualification',q.get('mandatory_qualification')));assert quals
 guards=q.get('reviewed_current_guards',q.get('currentguards',intguards.get(i)))
 assert guards,(i,q)
 a=dict(decision='admit-scoped-with-guards',authority=q['authority'],qualifications=quals,callable_services=service_map.get(i,[]),automatic_promotions=0,
 statement=q['reviewed_statement'],remaining_operand=q['retained_residual'],reviewed_current_guards=guards,
 guard_supersession=dict(reason='Root reviewed current receiver against the independent proof; predecessor/candidate strings are preserved as historical evidence and are not conjoined as current results.',source=pin(D+'review-'+lane+'/review-v1.json'),explicit_source_overrides=q.get('historical_guards_superseded',[])),supplemental_evidence=[])
 if i==36:
  a['parents']=r['parents']+['compiler-cm-primitive-field-extension'];a['watched_facets']=r['watched_facets']+['369-frontier-CM11-full-Hodge-torus-divisors']
  a['statement']+=' For every n>=1 the new-divisor quotient over F_(3^n) has dimension4 when5 does not divide n and20 when5 divides n, from four regular C5 representations.'
 if i in [19,23,31]:
  a['supplemental_evidence'] += [pin(D+'integral-history/source-exact-reads-v1.json.gz'),pin(D+'integral-history/source376-anchors-v1.json')]
 decisions[r['id']]=a
# All direct source repairs are searchable under their related scoped mathematical records.
source_rows=[]
for lane,fn,key in [('geometry','source-review-v1.json','actions'),('integral','source-action-review-v1.json','rows'),('analytic','source-action-review-v1.json','actions')]:
 p=D+'review-'+lane+'/'+fn
 for n,q in enumerate(read(p)[key]):source_rows.append(dict(lane=lane,row=q,review=pin(p),json_pointer='/'+key+'/'+str(n)))
source_map={'geometry':{0:3,1:7,2:7,3:6,4:4,5:5,6:20,7:20,8:8,9:9,10:5,11:4},'integral':{8:18,12:21,13:35,15:15,16:19,17:19,18:14,19:16,20:35,21:36,22:31,23:17,24:20,25:13,26:22,27:20,30:15,32:17,33:19,34:17,43:22,44:19},'analytic':{3:20,4:25,5:25,6:32,7:28,14:23,28:30,29:29,38:28,39:33,40:28,45:26}}
for x in source_rows:
 q=x['row'];n=q.get('inventory_ordinal',q.get('ordinal'));i=source_map[x['lane']][n]
 a=decisions[rs[i]['id']];a.setdefault('source_action_results',[]).append(x);a['supplemental_evidence'].append(x['review'])
# Independent review supplements remain bounded, but are first-class searchable relations.
extra={
5:'On the actual F4 Hermitian cubic,27 isotropic lines have rank7 unimodular intersection lattice; seven actual lines give an integral basis. The full Laurent marked character pairing has determinant1 and inverse-parameter transpose symmetry; neither is a general period-lattice identification.',
20:'Direct positive-characteristic recursion Y+Y^3=X is checked through order7 over F4/F9 with unit derivative; the F4 critical point rejects nonzero linear input. Over F4 and F16, K1 modulo3 has order3 with Frobenius action2, while relative differentials over F2 vanish.',
13:'A changed two-triangle signed-circuit receiver has six signed circuits, including two outer four-cycles missed by triangle-only enumeration.',
22:'The literal star-clique Tietze example is Z times F2 with retained central b and nonabelian history[a,c]. Actual affine quarter-translation loops give central Z/1 and Z/2 receivers with explicit extension congruence; half-translations are separately changed receivers.',
19:'The distinct2609.10592v2 tag source has a161-node pure log/power DAG with all subterm domains checked at the smallest valid encoding4 and both floor-seam sides. The4/6 output collision requires the deleted history bit.',
25:'Original-channel entropy/BKM defects use faithful dominated noncommuting states; the M3 tensor M3 E81 projection has rank9 and centered rank72, with all81 matrix units and zero modes retained.',
29:'A192-atom positive approximation to the original u2 Thorin measure retains explicit near/far Laplace error bounds. Fusion and permutation hold; fixed-support log-Laplace is affine in weights and does not provide the source MSDE Hessian.',
28:'Actual Heisenberg curvature gives Ric=(-k^2/2,-k^2/2,k^2/2), squared derivative norms k^6 and3k^8/2, a2/Vol=7k^4/480 and only the stated derivative portions of a3/a4. The full higher heat polynomials and global package remain missing. The original physical-clock toral gap is strictly convex; source Robin concavity needs a parameter map.',
23:'For the actual first376 branch with changed weight1+x, weighted divergence is v_x/(1+x); exact bulk/boundary transposition rejects omission of this term. This supplies no original RDIC smooth weight for the atomic law.',
26:'N2 scalar averaging fails deck commutation by-1/9; alignedN3 commutes. N=3k is an available partition constraint, while matrix twirling, full Clifford return and heat modulus remain separate.'}
for i,s in extra.items():
 decisions[rs[i]['id']]['statement']+=' '+s
 decisions[rs[i]['id']]['qualifications'].append('The attached source-action repairs are individually bounded written/computational clauses; no original literal source action or broad parent is closed.')
qp=D+'review-analytic/binding-source-qualifications-v1.json';qs=read(qp)['qualifications'];assert len(qs)==165
overrides=[dict(lanes=['analytic'],binding_pairs=[[q['commitment_id'],q['facet_id']]],qualifications=[q['mandatory_qualification'],q['reviewed_source_scope'],q['new_source_application']],evidence=[pin(qp)],additive_only=True,source_action_ordinal=q['retained_source_action_ordinal'])for q in qs]
for q in read(D+'review-geometry/root-coverage-overrides-v1.json')['rows']:
 overrides.append(dict(facet_ids=[q['facet_id']],qualifications=[q['reviewed_application']],reviewed_receiver_application=q['reviewed_application'],remaining_operand=q['remaining_operand'],evidence=q['evidence']))
sp=D+'review-analytic/special-facet-qualifications-v1.json'
for q in read(sp)['qualifications']:
 overrides.append(dict(facet_ids=[q['facet_id']],qualifications=[q['mandatory_qualification']],reviewed_receiver_application=q['actual_receiver_application'],remaining_operand=q['retained_residual'],evidence=[pin(sp),q['proof']['manifest']]))
pq='The actual reduced solid Roos receiver and full G_Q3 descent are accepted written operands, with uniform compact-family annihilation, solid derived tensor and retained normalizer/cyclotomic twist. Ainf to W(Cflat) is injective on finite-free entries, not faithfully flat. Full Witt/analytic realization, original coefficient/variance maps and CM11 H1 bridges remain open.'
pp=[pin(D+'review-prismatic/review-v1.json'),pin(D+'review-prismatic/fullmathreview.md')]
overrides.append(dict(facet_ids=sorted({f for r in rs[34:]for f in r['watched_facets']}),qualifications=[pq],evidence=pp,additive_only=True))
freeze(O+'service-review-decision-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,service_ids=[s for ss in service_map.values()for s in ss],independent_reviews=[pin(p)for p in seals],authority='Bounded supplied-receiver checked instances; written geometry, law provenance and global native composition remain distinct. Stein is an independently guarded two-rule local compositional pilot.',activation_requires_fresh_runtime=True))
freeze(O+'scoped-math-admission-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_decisions=decisions,independent_seals=[pin(p)for p in seals],integral_coverage_review=pin(D+'review-integral/coverage-family-qualifications-v1.json.gz'),coverage_overrides=overrides,source_action_reviews=[pin(D+p)for p in ['review-geometry/source-review-v1.json','review-analytic/source-action-review-v1.json','review-integral/source-action-review-v1.json','review-prismatic/review-v1.json','continuity-integration/source-action-coverage-draft-v1.json']],new_whole_binding_closures=0,full_parent_closed=False))
t=(R/O/'mathematical-adjudication-draft-v1.md').read_text();t=t[t.index('The strongest integral'):]
t=t.replace('Its implication needs independent reconstruction.','The independent source/Lefschetz reconstruction proves this conditional implication, without supplying the missing object.')
t=t.replace('Independent source-law, dependency and public runtime\nreview are prerequisites','Independent source-law and dependency review are complete; public runtime\nreview remains a prerequisite')
t=t.replace('The source-action audit must additionally check\nsigned circuit addresses, legal tree moves, affine loop translations and\nthe separate logarithmic tag compiler. A generic history-product citation\ndoes not execute those four distinct literal requests.','Independent direct source-action repairs now give six signed circuits, a\nliteral star-clique Tietze trace, quarter-translation loop quotients and a\n161-node logarithmic tag DAG. All four original general actions remain pending.')
intro='# Theory385 root mathematical adjudication\n\nRoot admits37 scoped records after personally reading all four independent mathematical proofs and the primary constructions. Eighteen separately callable contracts require fresh public runtime validation. All63 parents,557 facets,2298 operative bindings,46 literal source actions and5307 historical contexts remain operative;86 completed whole inputs are conserved. Binding counts are not independent experimental counts. No new Lean proof, global native rule or broad parent closure is claimed; automatic_promotions=0.\n\n'
corrections='''\nThe current publication supersedes stale candidate guard descriptions explicitly,\nwhile preserving them in historical_candidate_guards. The same-chamber nodal\ncorrection is mandatory: phi=(1/4,-1/4) and its swap both select(0,0); only\nthe vector changes. The full valued framing retains its reference lattice.\nThe signed transpose CLI computes scalar7 on Z/n, not a complete coinvariant\nmodule. The mapping-torus point shear is(z,y)->(z*y,y). The full Galois\ndescent uses injectivity after coefficient extension, never faithful flatness.\n\nThe independent source repairs are incorporated into searchable statements,\nsource_action_results and evidence. The actual F4 cubic's27 lines generate\nits rank7 Picard lattice; positive-characteristic recursion and the F4/F16\nMilnor/deRham separator get distinct tests. Full real third jets and Gamma\nnormalization questions consume their actual peer producers. Every Stein\nflat-test binding now consumes the bounded damped analytic law argument,\nnot a generic trajectory-policy template. All165 original-clock and entropy\nsource qualifications remain additive to the literal family residuals.\n\nThe CM11 specialization calculation strengthens to all finite extension\ndegrees: the quotient of special divisor classes by the liftable fixed\ncharacteristic-zero space has four regular C5 summands, hence fixed rank4\nor20 according as5 does not or does divide the extension degree. This does\nnot give equations for any new divisor. The pure K3 cap obstruction retains\nits Todd-normalized source factorization, and no controlled perfect complex\nor rational surface-period-to-cycle construction has been obtained.\n'''
freeze(O+'mathematical-adjudication-v1.md',intro+t+corrections)
print(json.dumps(dict(status='ROOT-DECISIONS-FROZEN',records=37,services=18,additive_source_bindings=len(qs),review_seals=4)))
