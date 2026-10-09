"""Actual principal-part restrictions of abstract comparison shears.

The unrestricted arbitrary-T and infinite noncanonicity arguments are written
in theory339-uniform.md, not inferred from finite principal parts.
"""
from copy import deepcopy
import theory329_completion as guard
import theory330_completion as arithmetic

BASELINE='0bf3b5e4c062cf6dea2a504aee0be67dadee5f11'
MODES=('any-parameter','shear-action','discrete-control')

def fixture(mode='shear-action'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal comparison-shear mode')
    return dict(schema='Theory339OrdinaryComparisonShearInput-v1',baseline=BASELINE,mode=mode,
      input_sort='OrdinaryComparisonShearInput',category='ordinary-abstract-A-section-quotients',
      topology='same-global-discrete-and-coordinate-subspace-targets;arbitrary-topological-T',
      choice='Baer-Zorn-retraction-p;restriction-p-j_alt=Id-only;no-global-map-executed',
      canonical_scope='no-section-fixed-by-all-ordinary-extension-shears-on-omega+1',
      realization='named-embedded-D-principal-parts;infinite-class-proof-separate',
      ell=3,shear_a=[[0,1],[1,1]],shear_b=[[0,2]],
      k=[dict(copy_index=0,terms=[[-1,1]])],
      v=[dict(copy_index=0,terms=[[-2,1]])],probe_points=[0,1,3])

def polynomial(rows,ell):
    if type(rows) is not list or len(rows)>8:raise ValueError('bounded literal shear polynomial')
    result={}
    for pair in rows:
        if type(pair) is not list or len(pair)!=2:raise ValueError('literal polynomial pair')
        e=guard.integer(pair[0],0,7);c=guard.integer(pair[1],0,ell-1)
        if e in result:raise ValueError('duplicate shear exponent')
        result[e]=c
    return result

def multiply(a,v,ell):
    out=[]
    for row in v:
        terms={}
        for n,c in a.items():
            for e,d in row['terms']:
                if e+n<0:terms[e+n]=(terms.get(e+n,0)+c*d)%ell
        terms=[[e,c] for e,c in sorted(terms.items()) if c]
        if terms:out.append(dict(copy_index=row['copy_index'],terms=terms))
    return out

def add(v,w,ell):return arithmetic._add(v,w,ell)
def shear(k,v,a,ell):return add(k,multiply(a,v,ell),ell),deepcopy(v)

def receive_packet(p):
    if type(p) is not dict:raise ValueError('literal ordinary shear input')
    expected=fixture(p.get('mode'));variable={'ell','shear_a','shear_b','k','v','probe_points'}
    if set(p)!=set(expected) or any(type(p[k]) is not type(v) or p[k]!=v for k,v in expected.items() if k not in variable):
        raise ValueError('ordinary/category/topology/choice/infinite-proof guards')
    ell=guard.prime(p['ell']);a=polynomial(p['shear_a'],ell);b=polynomial(p['shear_b'],ell)
    k=arithmetic._rows(p['k'],ell,negative=True);v=arithmetic._rows(p['v'],ell,negative=True)
    if type(p['probe_points']) is not list or len(p['probe_points'])>8:raise ValueError('bounded literal probes')
    probes=[guard.integer(n,0,31) for n in p['probe_points']]
    if len(set(probes))!=len(probes):raise ValueError('distinct probes')
    moved= multiply(a,v,ell);ka,va=shear(k,v,a,ell)
    back=shear(ka,va,{e:(-c)%ell for e,c in a.items()},ell)
    ab={e:(a.get(e,0)+b.get(e,0))%ell for e in a.keys()|b.keys()}
    composed=shear(*shear(k,v,b,ell),a,ell);summed=shear(k,v,ab,ell)
    if back!=(k,v) or composed!=summed:raise ArithmeticError('actual principal-part shear law')
    return dict(accepted=True,analysis=dict(input=deepcopy(p),result=dict(
      output_sort='NativeOrdinaryComparisonShear',k=k,v=v,shear_image=ka,
      section_change_on_named_embedded_D=moved,inverse_recovers=[k,v],
      composed_shear=list(composed),sum_shear=list(summed),
      selected_D2_shear_matrix=[[1,0,a.get(0,0),a.get(1,0)],
        [0,1,0,a.get(0,0)],[0,0,1,0],[0,0,0,1]],
      D2_A_linear_Hom_cardinality=ell**2,D2_k_linear_Hom_cardinality=ell**4,
      finite_Hom_scope='one fixed inner copy D2=x^-2 A/A;not whole Hu or infinite Hom',
      probes=[dict(n=n,alternating_row=v if n%2 else [],escape_row_at_point_n=v) for n in probes],
      ordinary_split_for_any_topological_T='written direct-kernel-divisibility + DVR/Baer proof',
      discrete_T_comparison_is_identity=True,
      compact_global_support_classification_reused_for_noncompact=False,
      actual_omega_plus_one_Hom_nonzero='j_esc*p;h*j_alt=j_esc;written infinite proof',
      all_extension_automorphism_invariant_section=False,
      chosen_global_p_or_section_executed=False,
      selected_vector_moves=bool(moved),
      arbitrary_compact_onto_continuous_solid_or_unbounded_claim=False,
      finite_checks_prove_infinite_class_nonzero=False)),automatic_promotions=0)

execute=analyze=receive_packet
def certificate():
    return dict(schema='Theory339OrdinaryComparisonShearEvidence-v1',
      cases={m:receive_packet(fixture(m)) for m in MODES},
      authority='exact named principal-part restrictions + separately written abstract/infinite proofs',automatic_promotions=0)
