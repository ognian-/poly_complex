from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory422');H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
qual=[]
def q(id,ns,s,g,ps):qual.append(dict(id=id,consumer_test_ordinals=ns,statement=s,guards=g,evidence=list(map(pin,ps))))
q('t422-original49-complete-forms-period-residual',[1,3,16,17,18,23,24,29,35,38,39,43,53,54,61,65,68,70,76,78,80,82,83,84,85,88,89],
 'Current root review admits all49 compact-regular original C49 forms and four actual quotients of genera13,13,17,9. The new elliptic factor is not C-isogenous to the two named old K3-source factors. The remaining comparison needs actual98 closed geometric cycles, periods and integral cup/polarization maps; the24 odd forms are completed inputs.',
 ['The rational Prym decomposition is up to isogeny; integral gluing and polarization are not computed.','Certified24 odd open-path integrals are not98 closed marked periods.','Nonisogeny to two elliptic factors is not a universal higher-tensor obstruction.'],[H/'ns-elliptic-rr-output-v2.json',H/'ns-field-quotients-output-v1.json',D/'review-root-math/advisory-packet-v1.json'])
q('t422-octic-smooth-family-neron-and-first-boundary',[19,23,24,29,32,52,76,77,78,79,82,84,85,88,89],
 'Current root review admits the smooth selected octic family inverse and finite recipe bounds using octic-family-derivation-v2.md with Neron extension. At the first singular fiber the two quartic source components meet at four length4 intersections and the fourfold has four local Milnor numbers2401. Singular-cycle ideals, limiting/global marking and full24 integral comparison remain open.',
 ['Historical proofv1 alone did not establish relative map extension; operative proofv2 supplies it.','The displayed2^19D coefficient bound is not an integral saturation index.','No sum of local Milnor ranks is promoted to independent global cycles.','No unrestricted Chow equality, ambient rationality or general Hodge inverse follows.'],[H/'octic-family-derivation-v2.md',H/'octic-boundary-output-v1.json',D/'review-root-math/advisory-packet-v1.json'])
q('t422-central-quotient-polarization-relative-product',[1,2,3,17,18,23,24,29,35,38,46,53,54,60,61,70,76,78,80,82,83,84,85,88,89],
 'The central quotient is explicitly GxF via the degree8 graph-kernel map, with transported positive type(1,9) form. Its nonzero cross block is nonproduct relative to this displayed factorization; absolute indecomposability is not asserted.',
 ['The algebraic divisor/projective realization and original E^2/Work2 marking are still required.'],[D/'integral-history/central-graph-quotient-v1.json',D/'integral-history/central-polarization-transport-v1.json'])
q('t422-geometric-semisimple-Frobenius-current-v5',[15,22,31,42,43,48,51],
 'The nonzero integral O-linear residue24 F/V map uses the actual geometric Frobenius semisimplicity and operative A5-transport-output-v5.json, whose minimal polynomial is the product of distinct factors. The earlier squareclass v4 is not operative. The Rosati obstruction applies to the specified O actions, and C11 slope parity obstructs that action at every residue extension.',
 ['A matching characteristic polynomial on an arbitrary integral crystal does not imply scalar F24.','Nonpolarized crystalline transport is not a polarized, algebraic, filtered or original95 map.'],[D/'geometry/A5-transport-output-v5.json',D/'geometry/semisimplicity-source-adoption-v1.json',D/'review-geometry/advisory-packet-v1.json'])
q('t422-moment-exact-service-supersession',[21,33,57],
 'The arity-four symbolic identities over Q(g) are independently verified. Public rational specialization must use the appended exact-integer-parity service, because the historical v1 float sign fails at g=5/3. This correction leaves the exact l4 table and the g=0 obstruction unchanged.',
 ['Written mathematics is admitted separately from service registration.','Arity5, integral/divided structure and original Floer comparison remain open.'],[D/'review-geometry/service-defect-and-repair-v1.json',D/'review-geometry/independent-service-output-v2.json'])
q('t422-building-Q2-boundary-receiver',[7,25,28,46,58,59,62,66,67,71,73,74],
 'The actual boundary representation is L2(P2(Q2),mu), so |2|_2=1/2 and the forward diagonal orbit tends to x0=0 off the exceptional point. The scalar quotient intertwiner obstruction uses this p-adic receiver and its stated unitary/local guards.',
 ['A real projective orbit is a changed receiver.','Nonlocal, nonlinear and changed-category maps remain open.'],[D/'integral-history/building-boundary-output-v1.json'] if(D/'integral-history/building-boundary-output-v1.json').exists()else[D/'integral-history/advisory-v1.json'])
q('t422-signed-upper-not-lower-strand',[2,3,5,6,36,37,39,40,44,55,56,60,61,63,72,75],
 'The exact signed22 contractions prove H5=H6=0 for the specified upper strand. The attempted full lower constructor timed out; d4/H4 and geometric attaching comparisons remain unresolved.',
 ['A timed-out bounded computation is not a vanishing theorem or global no-path result.'],[D/'integral-history/signed22-upper-v1.json'])
rows=[]
for lane,v in [('geometry',1),('analytic',1),('integral-history',1),('root',2)]:
 p=D/lane/f'proposed-records-v{v}.json'
 for i,r in enumerate(json.loads(p.read_text())['records']):
  changes={}
  for f in ['statement','remaining_operand','next_exact_test','actual_receiver']:
   s=r[f]
   if lane=='analytic':
    s=s.replace('pendingindependentreview; theseare nowprovidedcandidateoperands, notmissingexistence','independently reviewed and root-admitted on the declared receiver; these are completed operands')
    s=s.replace('all49formcandidates','all49 independently reviewed forms')
   if s!=r[f]:changes[f]=s
  if changes:rows.append(dict(ordinal=r['ordinal'],original_candidate=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True),overrides=changes,reason='Current completed-operand precedence after independent receiver review; original sealed words preserved.'))
save('current-record-overrides-v1.json',dict(schema='Theory422CurrentRecordOverrides-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_sealed_evidence_preserved=True,rows=rows))
save('receiver-qualifications-v1.json',dict(schema='Theory422RootReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_sealed_evidence_preserved=True,qualifications=qual))
print(json.dumps(dict(overrides=len(rows),qualifications=len(qual))))
