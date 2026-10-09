"""Root source selection and constructive proposals; advisory until review."""
import datetime, gzip, hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
 p=O/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
sources=[
 ('moment','../poly-assist/sources/arxiv/2609.12033/source/main.tex',[(216,224),(429,454)]),
 ('finite-index','../openai/math/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/build/sections/00-models.tex',[(1,94)]),
 ('finite-Nygaard','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex',[(170,290),(346,373),(535,568)]),
 ('cube-kernel','../openai/math/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/build/sections/01-model-information.tex',[(1,140)]),
 ('graded-field','../openai/math/lean/docs/009.md',[(1,20)]),
]
records=[]
for name,path,spans in sources:
 lines=(R/path).read_text().splitlines(keepends=True)
 rows=[]
 for start,end in spans:
  n=f'{name}-{start}-{end}.txt';b=''.join(lines[start-1:end]).encode();assert not (O/n).exists();(O/n).write_bytes(b)
  rows.append(dict(start_line=start,end_line=min(end,len(lines)),snapshot=pin(str((O/n).relative_to(R)))))
 records.append(dict(source_id=name,full_source=pin(path),selected_spans=rows,authority='Primary-source selected mechanism/foundation; no whole-paper theorem import'))
parents=['categorical-moment-floer-adapter','discrete-lie-boundary-building','prismatic-filtered-native-receiver','t356-source-inseparable','t356-source-cube-prior','search-prospective-cross-lineage']
probes=[]
for p in parents:
 path=f'campaign-code/theory366/discovery-prep/runs/prospective-v1/queries/parent/{p}.json.gz'
 q=json.loads(gzip.decompress((R/path).read_bytes()))
 assert q['status']=='PASS' and q['frozen_proposal']['query']==q['actual_query']['question']
 probes.append(dict(parent=p,actual_source=pin(path),branch=q['branch'],all_arms_preserved=True,exact_full_context=q['full_context'],retrieval_is_not_promotion=True))
write('source-selection-v1.json',dict(schema='Theory366RootOrthogonalSourceSelection-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),sources=records,external_foundations=pin('campaign-code/theory366/orthogonal/external-primary-sources-v1.json'),actual_parent_probes=probes,blind=pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),constructors_executed=False,automatic_promotions=0))
write('constructor-proposals-v1.json',dict(schema='Theory366RootReceiverProposals-v1',source_selection=pin('campaign-code/theory366/orthogonal/source-selection-v1.json'),proposals=[
 dict(id='moment-product',question='Does a global Hamiltonian suspension coordinate change straighten the actual periodic moment Lagrangian and its two-component involution?',test='Compute symplectic pullback, inverse, relative sphere quotient, area/Maslov, and component/Novikov/spin guards before any Floer import.',nonclaim='No native quilt/response or standing categorical benchmark from topology alone.'),
 dict(id='wrap2-mod3',question='Does the actual wrap2 tensor complex modulo3 identify with the anti-invariant local-system summand on the index2 first-circle cover?',test='Construct actual addressed matrices, pull/transfer/gauge, subgroup cocycle, tensor cohomology and original truncated top.',nonclaim='Integral2 nonunit, Z4 non-ICC/non-propertyT; no building or arithmetic exhaustion theorem.'),
 dict(id='positive-dimensional-Nygaard',question='Can actual P1 over O_C at the first Nygaard cut realize a finite positive-dimensional receiver with no off-degree cancellation?',test='Use the actual sheaf Nygaard construction and Witt-vector exact sequences, retain scalar/Frobenius conventions; test a finite derived torsion hostile separately.',nonclaim='Higher-cut global splitting, infinite tower and solid limit bridge remain separate.'),
 dict(id='Fermat-cube',question='Can a literal branch of the original affine Fermat threefold carry a cube prior, exact metric volume and Gaussian Borel observation/selection kernel?',test='Use the principal analytic cubic branch on a six-real-dimensional cube, compute Hermitian and real Jacobians, normalize radial spherical observer, prove rank and quantify all bounded Borel tests.',nonclaim='Local chart is not a global original-clock law, source high-dimensional memory theorem or entire Fermat-volume state.'),
],authority='Root-selected research proposals after fresh primary reads and actual full parent Source branches; root review remains required',automatic_promotions=0))
print('Frozen six actual parent branches, primary spans and four receiver-local proposals')
