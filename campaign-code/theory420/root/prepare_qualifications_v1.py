"""Append receiver qualifications without changing sealed candidate evidence."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
D=R/'campaign-code/theory420'
def pin(path):
    p=R/path; b=p.read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,obj):
    p=D/'root'/name
    b=(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    assert not p.exists() or p.read_bytes()==b
    p.write_bytes(b)

rows=[
 dict(id='t420-as3-integral-lattice-input',consumer_test_ordinals=[15,22,31,42,43,51,68],
      statement='The named AS3 six-form integral lattice uses Theory417 actual integral Cech gluing and its unit cup determinant, independently reconstructed in Theory420; rational MW/crystalline comparison alone is not an integral-basis argument.',
      guards=['Whole-Z3 norm and cyclotomic freeness are on the actual smooth AS3 curve. Original target coefficient maps and unpolarized target actions remain separate.'],
      evidence=[pin('campaign-code/theory417/integral/as3-integral-gluing-v1.json')]),
 dict(id='t420-cm15-bounded-carrier-qualification',consumer_test_ordinals=[17,68],
      statement='The specified smooth connected double cover of S times P2 has Alb=0 by Kunneth, so every morphism to the actual abelian X15 is constant. No assertion that every carrier in this family is nonproduct, or that its fibers vary in moduli, is admitted; d=1 already requires that distinction.',
      replacements=[dict(old='A genuine nonproduct attemptedcodim2carrier, a smoothdoublecover',new='The specified attempted codimension-two carrier, a smooth double cover')],
      guards=['The Alb=0 proof is valid for the specified family regardless of nonproduct status; other carriers with nonzero Albanese and general correspondences remain pending.'],evidence=[]),
 dict(id='t420-central-exact-field-equations',consumer_test_ordinals=[2,3,16,46,60],
      statement='The exact elliptic quotient is defined over Q(r), r^4-2r^2-1/3=0, at the positive real embedding r^2=1+2sqrt(3)/3, with a=-30r^2+9 and b=-70r^3+42r. The independent review supplies the exact division polynomial. Decimal QQbar strings ending in question marks in the candidate JSON are approximations, not exact portable equations.',
      guards=['Period labels do not yet select the algebraic four-torsion roots; normalized Abel-Jacobi comparison and actual surface quotient equations remain.'],
      evidence=[pin('campaign-code/theory420/review-math-b/central-exact-equations-v1.json')]),
 dict(id='t420-octic-line-index-and-inverse',consumer_test_ordinals=[19,23,24,29,32,52,76,77,78,79,82,84,85,88],
      statement='The operative octic inverse is v0=(epsilon C0-eta C1)/16 and v1=(eta C0+epsilon C1)/16. On the actual surface C maps to zeta8 C pulls L_ab to L_(a+1),b; its cosine index a+b increases by one, preserving D0 to D1 and D1 to minus D0. The remaining two intersection signs are not selected.',
      guards=['Earlier inverse-sign and line-subscript prose are retained only as superseded historical evidence. Four possible matrices are not a selected marking. Original integral and bad-fiber obligations remain.'],
      evidence=[pin('campaign-code/theory420/root/octic-gram-marking-derivation-v2.md'),pin('campaign-code/theory420/root/octic-phase-reduction-output-v2.json')]),
 dict(id='t420-cubic-quadratic-closed-slice',consumer_test_ordinals=[19,23,76,78],
      statement='Independent coefficient reconstruction strengthens the actual closed18-dimensional slice: all its cubic terms vanish. Its ten quadratic equations have a smooth eight-dimensional germ, with the flat Hilbert-Burch family and full normal tangent comparison. All-order integration for this object is a completed operand; every resulting class remains3h^2-[scroll].',
      guards=['The same compound discovery also requires an independently marked outside-span support or object, which remains absent. No local smoothness assertion closes that broader parent.'],
      evidence=[pin('campaign-code/theory420/review-math-a/cubic-reconstruction-output-v1.json')]),
]
save('receiver-qualifications-v1.json',dict(schema='Theory420RootReceiverQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_sealed_evidence_preserved=True,qualifications=rows))
