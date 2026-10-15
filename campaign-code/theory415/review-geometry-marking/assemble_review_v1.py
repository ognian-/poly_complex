from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
O=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def verify(r):
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes'] and sha256(b).hexdigest()==r['sha256'],r['path']
seals=['campaign-code/theory415/root/marking/seal-v1.json','campaign-code/theory415/geometry/authored-seal-v1.json']
checked=[]
for p in seals:
 d=read(p)
 for r in d['files']:verify(r);checked.append(r)
source=read('campaign-code/theory415/geometry/source-read-pins-v1.json')
source_rows=[]
for r in source['reads']:
 verify(r['pin']);row=dict(source_id=r['source_id'],pin=r['pin'],bytes_match=True)
 if 'lines'in r:
  a,b=r['lines'];span=''.join(Path(r['pin']['path']).read_text().splitlines(keepends=True)[a-1:b])
  # Verify the precise read-window convention recorded by the producer.
  candidates=[sha256(span.encode()).hexdigest(),sha256('\n'.join(Path(r['pin']['path']).read_text().splitlines()[a-1:b]).encode()).hexdigest()]
  assert r['span_sha256']in candidates,r['source_id'];row['window_hash_match']=True;row['lines']=r['lines']
 source_rows.append(row)
sources=dict(schema='Theory415ReviewerSourceVerification-v1',status='PASS',automatic_promotions=0,
 primary_seals=list(map(pin,seals)),sealed_file_pins_verified=len(checked),source_pins=source_rows,
 independently_read_primary_theorems=[
  dict(url='https://annals.math.princeton.edu/wp-content/uploads/annals-v187-n2-p02-p.pdf',locator='Theorem1.3 and Conjecture1.1 formulation, pages379-380',claim='Andre-Oort for Ag; nonspecial algebraic curve has finitely many CM points.'),
  dict(url='https://www.math.ru.nl/personal/bmoonen/Lecturenotes/MTGps.pdf',locator='Theorem6.8(i), PDFpage17',claim='Connected algebraic monodromy is normal in generic Mumford-Tate derived group for a polarizable integral VHS.'),
  dict(url='https://www.jmilne.org/math/CourseNotes/MF.pdf',locator='Theorem6.1, printedpage88, and cyclic-isogeny moduli interpretation printedpage99',claim='Integral monic symmetric modular equations support the finite-integrality obstruction.'),
  dict(url='https://arxiv.org/pdf/math/0008076',locator='Sections1.4,2.8,2.11',claim='Effective half-twist condition, tensor inclusion and polarization multiplier; auxiliary factor retained.'),
  dict(path='../poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex',locator='Lines2140-2377',claim='Pullback kernel via inertia/monodromy characters and Prym polarization via orthogonal quotient.')],
 mirror_mutated=False,reading_or_review_execution_credit=0)
(O/'source-and-pin-verification-v1.json').write_text(json.dumps(sources,indent=2)+'\n')
conditions={
 'w':['Cross-Ext pair counts are etale-local. Global pair monodromy, ramification modules, overlap maps, d2 and Atiyah comparison remain.', 'Old six stalk lengths are not exhaustive; finite-Eomega regularity is restricted to the old immersion charts. N invariants and chi(F,F)=144 survive.'],
 'mixed':['Polarized image lattice is in the original20 marking; residual graph-K2 equations and their polarization remain.'],
 'cm15':['Rational Clifford/half-twist comparison is not original integral marking or a Kummer-X15 algebraic cycle.', 'Use the source polarization sign convention; no equality with the fixed principal polarization.', 'Auxiliary half-twist CM variety is already in the X15 isogeny class.'],
 'cm19':['Finiteness uses imported Andre-Oort after full product monodromy and non-specialness.', 'No effective exceptional list, height bound or assertion for non-E-stable factors.'],
 'cm11':['Four named seven-primary candidates are not an evaluated original correspondence kernel.', 'Geometric two-primary range is distinct from arithmetic Hochschild-Serre and the55 actual detector components.'],
 'c11':['Linear F3-return complexes only; semilinear extension-field, derived syntomic, AS3 and solid-limit maps remain.'],
 'a5':['Scalar-return identity does not supply a one-step original marked comparison.'],
 'conductor':['Projectivization is of lines; retain detV=P_q and rigidification.', 'Nonseparating pinch does not meet the separate separating-node theorem.'],
 'moment':['Cellular local-system trace calculation supplies no Floer/quilt/Novikov or semiregularity adapter.'],
 'cubic':['First-order normal tangent dimension does not integrate an eight-parameter family or produce an outside-span class.'],
 'octic':['A7 correction is local; multiplicity8 must be retained and all24 global markings remain.'],
 'root-marking':['Full60 principal-function lattice is locally complete, but rank90 of full174 on192 leaves free residual84.', 'Actual Ciani H1 and nonisogeny statements concern fixed named receivers, not original Pham/Work2/compiler markings.', 'NS gluing rules out the identity complement; it does not construct geometric rank8 transport.', 'The separately proposed native-composition experiment is outside this review.']}
records=[]
for lane,path in [('geometry','campaign-code/theory415/geometry/proposed-records-v1.json'),('root-marking','campaign-code/theory415/root/marking/proposed-records-v1.json')]:
 for r in read(path)['records']:
  families=r.get('family_ids',[]) if lane=='geometry'else ['root-marking']
  guards=[]
  for f in families:guards.extend(conditions.get(f,[]))
  if lane=='geometry'and not guards:
   # Cross-line joins retain the source record's literal guards verbatim.
   guards=['Only the exact named receiver and inherited literal predicates; peer mathematics is a consumed operand, not duplicate independent proof.']
  guards.extend(['Retain all primary record guards and open obligations. Root alone adjudicates. No automatic, native or formal promotion.'])
  records.append(dict(id=r['id'],ordinal=r['ordinal'],lane=lane,families=families,
   decision='SUPPORTED-WITH-EXPLICIT-SCOPE',primary_record=dict(manifest=pin(path),json_pointer=f"/records/{read(path)['records'].index(r)}"),
   review_conditions=guards,primary_guards_retained=r.get('guards',[]),full_original_predicate_closed=False,
   broad_parent_closed=False,automatic_promotions=0))
assert len(records)==30 and len({r['id']for r in records})==30
(O/'per-record-review-v1.json').write_text(json.dumps(dict(schema='Theory415GeometryMarkingPerRecordReview-v1',records=records,automatic_promotions=0),indent=2)+'\n')
checks=[read(O/n)for n in ['independent-checks-output-v1.json','secondary-checks-output-v1.json','service-cli-checks-output-v1.json']]
assert all(x['status']=='PASS'for x in checks)
packet=dict(schema='Theory415GeometryMarkingIndependentReview-v1',status='PASS-WITH-EXPLICIT-SCOPE-QUALIFICATIONS',
 created_utc=datetime.now(timezone.utc).isoformat(),role='fresh independent skeptical geometry and root marking reviewer',
 baseline_commit='2b853d8aef25d522f9d224df51fee018d18729b2',ordinals=sorted(r['ordinal']for r in records),
 reviewed_records=30,geometry_records=27,root_marking_records=3,
 original_whole_binding_closures=0,broad_parent_closures=0,
 eligible_local_completion='All integral class relations on the fixed60 labeled divisors have explicit retained-place rational functions. This is not the full192 catalog or original312 product relation problem.',
 required_append_only_qualification=conditions['w'][1],
 full_arguments=pin(O/'review-arguments-v1.md'),per_record=pin(O/'per-record-review-v1.json'),
 exact_checks=[pin(O/n)for n in ['independent-checks-output-v1.json','secondary-checks-output-v1.json','service-cli-checks-output-v1.json']],
 source_and_pin_verification=pin(O/'source-and-pin-verification-v1.json'),
 exact_check_families=24,changed_hostile_CLI_requests=17,
 primary_bytes_mutated=False,atlas_or_grammar_mutated=False,mirror_mutated=False,
 native_composition_reviewed=False,formal_Lean_claimed=False,automatic_promotions=0,
 source_execution_credit=0,root_adjudication_required=True,
 mathematical_corrections_to_new_theorems=[],
 successor=['Global same-W pair correspondence, conductor transitions, ramification modules, local-to-global d2 and Atiyah comparison.',
 'Full192 principal-function residual84 and genuine original marking comparison.',
 'Actual CM11 correspondence evaluation among four named candidates.',
 'Kummer-X15 geometric cycle rather than a circular Hodge-only donor.',
 'Effective location of finite CM19 exceptional fibers.',
 'Residual mixed graph-K2 equations with actual polarization.'])
(O/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
files=[pin(p)for p in sorted(O.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
(O/'seal-v1.json').write_text(json.dumps(dict(schema='Theory415GeometryMarkingReviewSeal-v1',status='PASS',files=files,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=30,files=len(files),primary_pins_verified=len(checked),review_packet=pin(O/'advisory-packet-v1.json'),review_seal=pin(O/'seal-v1.json'))))
