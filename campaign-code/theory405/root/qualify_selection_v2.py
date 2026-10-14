#!/usr/bin/env python3
"""Append current receiver qualifications; preserve the complete v1 input."""
import hashlib,json,copy
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen output differs: '+p
 else:f.write_bytes(b)
p=D+'root/selected-records-input-v1.json';j=json.loads((R/p).read_text());changes=[]
old_receiver='Full rational Hodge and projective equation-output domain40; original rational Pham adapter and integral saturation remain separate.'
new_receiver='The named geometric marking has rational Hodge and projective equation-output domain40. The actual original C4x16 and restricted original64 transverse tensor adapter are completed inputs; named divisor/full compact134 comparison and compact integral gluing remain separate.'
current='The original C4x16, algebraic kernel12, projector and restricted original64 ideal adapter are reviewed completed inputs. Ordered named divisor columns, full compact134 extension, applicable gluing, family and genuinely distinct historical orientation remain; no duplicate independent geometry credit.'
special='The recursive proper-cycle84 portfolio is constructed. Expanded saturated84 ideals, special coefficient-cover sections, multiplicities, original marking and relative monodromy remain; the generic complete basis cannot be reused without specialization.'
replacements={
 'Root-produced advisory result, no independent geometry credit. The late exact4x16 period/norm candidate is pending fresh period-basis review; ordered named-conic columns, historical orientation and applicable integral gluing remain.':current,
 'Co-consumed root result, not independently reintegrated target periods. The rational4x16 Betti matrix and algebraic kernel, original compact directions and integral gluing remain missing.':current,
 'Named geometric rational marking only; no original Betti adapter, old unspecified sign coercion, approximate period recognition, integral generation or general Hodge theorem.':'The full40 backend uses the named geometric marking; the reviewed wrapper now accepts restricted original64 tensors. Full original134 input, old unspecified sign coercion, approximate period recognition, integral generation and a general Hodge theorem are not supplied.',
 'Use the reviewer-corrected full40 service with an explicit graph coefficient binding; retain both named Poincare sign conventions and reject the old unspecified marking. The original Pham adapter and general inverse construction remain pending.':'Use the reviewed graph-binding-corrected full40 backend and the exact original64 wrapper on their declared markings. Named divisor/full compact134 extension, a genuinely unspecified historical convention and a general inverse construction remain pending.',
 'The old unspecified sign is not silently chosen. The original Pham marking, primitive invariant lattice, two-primary gluing and minimal coefficient compositum remain separate.':'The old unspecified anti-Poincare sign is not silently chosen. Original primitive kernel/projector and correspondence image lattices are completed; ordered divisor comparison, compact gluing and minimal coefficient compositum remain.',
 'K3 pencil theorem and primitive E8(-2) prerequisites are root-reviewed. No section, explicit rational pencil function, Jacobian comparison, nonisotrivial cubic model or source elliptic-period execution is supplied.':'The primitive E8(-2) lattice and rational conic pencil function are completed. A section or compared Jacobian, nonisotrivial cubic model and source elliptic-period execution on this pencil remain.',
 'The effective84 portfolio, original marking, relative monodromy and specialization comparison remain missing. Smooth specialisation is not a licence to reuse the generic complete basis.':special,
 'Actual vanishing on Jacobian two-torsion is required to divide the map through[2]. No integral Hom saturation, quaternionic basis, selected isogeny or CRT2/5 and delta7 conclusion follows.':'Actual two-torsion vanishing proves M/2 and the corrected coset test proves two-saturation in its indicated rational plane. Full integral Hom, a quaternionic basis, selected isogeny, CRT2/5 and delta7 remain.',
 'The actual signed graph differential identity fixes its own normalization. One nonzero ordered original image or a declared historical orientation is still required; no arbitrary sign is introduced.':'The actual signed graph identity and reconstructed C fix the stated transverse convention. C kills anti8, so its nonzero transverse image does not determine the older unspecified anti-Poincare convention; a named anti-divisor comparison or declared historical orientation remains.'}
generic={'Written receiver-local arguments and exact computations are advisory until root adjudication; no native composition or full parent closure.','Accept scoped written result with specified exact independent subset; root adjudication required.'}
for r in j['records']:
 before={k:copy.deepcopy(r[k])for k in ['actual_receiver','guards','remaining_operand','next_exact_test']}
 r['actual_receiver']=r['actual_receiver'].replace(old_receiver,new_receiver)
 r['guards']=list(dict.fromkeys(replacements.get(g,g)for g in r['guards']if g not in generic))
 if r['ordinal'] in [43,47,69]:
  r['actual_receiver']=r['actual_receiver'].replace('generated Rosati lattice [[36,-6],[-6,60]]. A possible integral half-map is not assumed to exist.','generated Rosati sublattice [[36,-6],[-6,60]], now extended by the actual M/2 to the two-saturated rational plane with Gram [[9,-3],[-3,60]].')
  r['actual_receiver']=r['actual_receiver'].replace('Actual finite ordinary W3 subgroup','Actual finite ordinary W4 shifted subgroup and its W3 Frobenius target')
 if r['ordinal']==83:
  r['actual_receiver']='Actual Eplus(non-CM) and Eomega(CM3) at the fixed rho18 fibre, with explicitly chosen primitive elliptic Betti cycles and algebraic de Rham bases. Their distinct period matrices, cup forms and determinant-one basis comparisons feed the original C4x16; no isogeny or equality of the two period lattices is asserted.'
 if r['ordinal']==88:
  r['remaining_operand']='Determine the historical unspecified anti-Poincare convention by an actual named anti-divisor-to-original comparison or a declared historical orientation. The known nonzero transverse C image cannot decide this because C annihilates anti8. Retain ordered conic/divisor columns and full compact gluing.'
  r['next_exact_test']='Compute one named anti-divisor column or its original oriented intersection chain and compare the historical Poincare declaration. Consume the completed original C and kernel as inputs; do not use their sign-invariant Gram constraints to infer the missing convention.'
 after={k:r[k]for k in before}
 if before!=after:
  r['prior_current_language']=dict(manifest=pin(p),json_pointer=f"/records/{r['ordinal']-1}",authority='Historical v1 selection; current fields here supersede only these explicitly qualified phrases.')
  r['evidence'].append(pin(D+'root/qualify_selection_v2.py'))
  changes.append(dict(ordinal=r['ordinal'],before=before,after=after))
j['previous_revision']=pin(p);j['schema']='Theory405RootSelectedRecords-v2';j['qualification']='Current completed producers, exact receivers and anti-sign residuals. Prior candidates and v1 remain frozen evidence.'
freeze(D+'root/current-receiver-qualifications-v1.json',dict(schema='Theory405CurrentReceiverQualifications-v1',root_adjudicated=True,automatic_promotions=0,records=changes))
freeze(D+'root/selected-records-input-v2.json',j)
print('Frozen qualified selection v2; records with current-language changes:',len(changes))
