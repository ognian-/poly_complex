"""Prospectively frozen painted-prism bundles for the unchanged generic search."""
from __future__ import annotations

from cross_domain_correspondence_common import DomainBundle
from generative_correspondence_kernel import ConstructorSpec
from generative_observer_collisions import ObserverSpec


def recipes(variants):
    return tuple((chart, variant, split)
                 for split, charts in (("train", (0, 1)), ("holdout", (2, 3)))
                 for chart in charts for variant in variants)


def symmetry_bundle():
    variants = ("ordinary", "translation", "reflection-open", "reflection-assumed")
    rows = {
        "ordinary": ("none", "not-applicable", "native-positive-regularity"),
        "translation": ("S1-free", "not-applicable", "conjugacy-regularity"),
        "reflection-open": ("Z2-fixed", "signed-cokernel-open", "native-residual"),
        "reflection-assumed": ("Z2-fixed", "signed-cokernel-declared-zero", "unsupported-assumption"),
    }
    def accepts(p): return isinstance(p[0], int) and 0 <= p[0] < 4 and p[1] in variants and p[2] in ("train", "holdout")
    def builder(p):
        chart, variant, split = p; group, block, authority = rows[variant]
        return {"chart": chart, "variant": variant, "split": split, "Fredholm_index": -1,
                "positive_scale_regular": True, "group_action": group,
                "fixed_locus_block": block, "regularity_authority": authority}
    spec = ConstructorSpec("painted-symmetry-regularity", "PaintedSymmetryState", ("chart", "variant", "split"), 2, "constructor-only", builder, accepts)
    applicable = lambda o: o.kind == spec.output_kind
    coarse = ObserverSpec("positive-Fredholm-shadow", spec.output_kind, "IndexShadow", 1,
                          ("symmetry", "isotropy", "signed-cokernel", "authority"), "observation-only", applicable,
                          lambda o: (o.payload["chart"], o.payload["Fredholm_index"], o.payload["positive_scale_regular"]))
    fine = (
        ObserverSpec("symmetry-action-type", spec.output_kind, "GroupActionType", 1, ("fixed-block", "authority"), "observation-only", applicable, lambda o: o.payload["group_action"]),
        ObserverSpec("signed-fixed-cokernel-status", spec.output_kind, "FredholmBlockStatus", 2, ("cokernel-vector",), "observation-only", applicable, lambda o: o.payload["fixed_locus_block"]),
        ObserverSpec("regularity-authority", spec.output_kind, "AuthorityClass", 3, ("proof-body",), "observation-only", applicable, lambda o: o.payload["regularity_authority"]),
    )
    return DomainBundle("painted-symmetry", spec, recipes(variants), coarse, fine,
                        ("symmetry-action-type", "signed-fixed-cokernel-status", "regularity-authority"))


def torsor_bundle():
    variants = ("S0", "S0-plus-E11", "sparse-gauge", "unnamed-mod2")
    rows = {
        "S0": ("Z", (0, 0, 0, 0), "intrinsic-mixed-candidate"),
        "S0-plus-E11": ("Z", (1, 0, 0, 0), "equivariant-section-family"),
        "sparse-gauge": ("Z", ("sparse-minus-S0",), "non-equivariant-raw-gauge"),
        "unnamed-mod2": ("F2", ("unknown",), "fixed-positive-geometric-existence"),
    }
    def accepts(p): return isinstance(p[0], int) and 0 <= p[0] < 4 and p[1] in variants and p[2] in ("train", "holdout")
    def builder(p):
        chart, variant, split = p; ring, gauge, authority = rows[variant]
        return {"chart": chart, "variant": variant, "split": split,
                "Hochschild_boundary": "same-zero-cubic-q3-panel", "coefficient_ring": ring,
                "kernel_gauge": gauge, "selection_authority": authority}
    spec = ConstructorSpec("painted-F2-torsor-state", "PaintedF2State", ("chart", "variant", "split"), 2, "constructor-only", builder, accepts)
    applicable = lambda o: o.kind == spec.output_kind
    coarse = ObserverSpec("Hochschild-boundary-shadow", spec.output_kind, "Q3Boundary", 1,
                          ("coefficient-ring", "kernel-gauge", "selection-authority"), "observation-only", applicable,
                          lambda o: (o.payload["chart"], o.payload["Hochschild_boundary"]))
    fine = (
        ObserverSpec("torsor-coefficient-ring", spec.output_kind, "CoefficientRing", 1, ("integral-lift", "gauge"), "observation-only", applicable, lambda o: o.payload["coefficient_ring"]),
        ObserverSpec("torsor-kernel-gauge", spec.output_kind, "GaugeCoordinate", 2, ("geometric-history",), "observation-only", applicable, lambda o: o.payload["kernel_gauge"]),
        ObserverSpec("torsor-selection-authority", spec.output_kind, "AuthorityClass", 3, ("direct-counts",), "observation-only", applicable, lambda o: o.payload["selection_authority"]),
    )
    return DomainBundle("painted-torsor", spec, recipes(variants), coarse, fine,
                        ("torsor-coefficient-ring", "torsor-kernel-gauge", "torsor-selection-authority"))


def Fredholm_bundle():
    variants = ("fixed-norm", "rescaled-scalar", "full-parametrix", "near-kernel")
    rows = {
        "fixed-norm": ("fixed-Sobolev", "blows-like-1/epsilon", "proved-no-go"),
        "rescaled-scalar": ("epsilon-rescaled", "uniform-216/7-scalar", "proved-model"),
        "full-parametrix": ("epsilon-rescaled", "uniform-full-declared", "open-PA-LIN"),
        "near-kernel": ("epsilon-rescaled", "normalized-near-kernel", "falsifying-witness"),
    }
    def accepts(p): return isinstance(p[0], int) and 0 <= p[0] < 4 and p[1] in variants and p[2] in ("train", "holdout")
    def builder(p):
        chart, variant, split = p; norm, inverse, authority = rows[variant]
        return {"chart": chart, "variant": variant, "split": split, "Fredholm_index": -1,
                "Hessian_gap": "7/108", "norm_model": norm,
                "inverse_status": inverse, "estimate_authority": authority}
    spec = ConstructorSpec("painted-Fredholm-metric-state", "PaintedFredholmState", ("chart", "variant", "split"), 2, "constructor-only", builder, accepts)
    applicable = lambda o: o.kind == spec.output_kind
    coarse = ObserverSpec("Fredholm-index-gap-shadow", spec.output_kind, "FredholmShadow", 1,
                          ("Banach-metric", "inverse-norm", "proof-authority"), "observation-only", applicable,
                          lambda o: (o.payload["chart"], o.payload["Fredholm_index"], o.payload["Hessian_gap"]))
    fine = (
        ObserverSpec("adiabatic-norm-model", spec.output_kind, "NormType", 1, ("inverse-status", "authority"), "observation-only", applicable, lambda o: o.payload["norm_model"]),
        ObserverSpec("right-inverse-status", spec.output_kind, "EstimateStatus", 2, ("operator-sequence",), "observation-only", applicable, lambda o: o.payload["inverse_status"]),
        ObserverSpec("estimate-authority", spec.output_kind, "AuthorityClass", 3, ("analytic-proof",), "observation-only", applicable, lambda o: o.payload["estimate_authority"]),
    )
    return DomainBundle("painted-Fredholm", spec, recipes(variants), coarse, fine,
                        ("adiabatic-norm-model", "right-inverse-status", "estimate-authority"))


def sign_bundle():
    variants = ("orientable-only", "coherent-plus", "coherent-minus", "vertex-defect")
    rows = {
        "orientable-only": ("unchecked", "unset", "determinant-bundle-only"),
        "coherent-plus": ("all-six-compatible", "+", "anchored-target"),
        "coherent-minus": ("all-six-compatible", "-", "opposite-global-choice"),
        "vertex-defect": ("one-square-minus", "+", "analytic-falsifier"),
    }
    def accepts(p): return isinstance(p[0], int) and 0 <= p[0] < 4 and p[1] in variants and p[2] in ("train", "holdout")
    def builder(p):
        chart, variant, split = p; coherence, anchor, authority = rows[variant]
        return {"chart": chart, "variant": variant, "split": split,
                "translation_monodromy": "trivial", "hexagon_incidence": "same",
                "vertex_coherence": coherence, "anchor_sign": anchor, "sign_authority": authority}
    spec = ConstructorSpec("painted-sign-state", "PaintedSignState", ("chart", "variant", "split"), 2, "constructor-only", builder, accepts)
    applicable = lambda o: o.kind == spec.output_kind
    coarse = ObserverSpec("orientable-hexagon-shadow", spec.output_kind, "OrientedCarrierShadow", 1,
                          ("vertex-coherence", "global-sign", "authority"), "observation-only", applicable,
                          lambda o: (o.payload["chart"], o.payload["translation_monodromy"], o.payload["hexagon_incidence"]))
    fine = (
        ObserverSpec("determinant-vertex-coherence", spec.output_kind, "CoherenceStatus", 1, ("anchor", "proof"), "observation-only", applicable, lambda o: o.payload["vertex_coherence"]),
        ObserverSpec("orientation-anchor-sign", spec.output_kind, "Sign", 2, ("spin-lift", "domain-factor"), "observation-only", applicable, lambda o: o.payload["anchor_sign"]),
        ObserverSpec("sign-authority", spec.output_kind, "AuthorityClass", 3, ("gluing-map",), "observation-only", applicable, lambda o: o.payload["sign_authority"]),
    )
    return DomainBundle("painted-sign", spec, recipes(variants), coarse, fine,
                        ("determinant-vertex-coherence", "orientation-anchor-sign", "sign-authority"))


def fill_bundle():
    variants = ("algebraic-Z", "analytic-F2", "integral-hypothesis", "fixed-source-overreach")
    rows = {
        "algebraic-Z": ("Z", "formal-port-complex", "proved-algebraic"),
        "analytic-F2": ("F2", "fixed-positive", "proved-scoped-analytic"),
        "integral-hypothesis": ("Z", "adiabatic-equivariant", "hypothetical-PaintedPrismFiller"),
        "fixed-source-overreach": ("Z", "fixed-positive", "fixed-tuple-misused-as-family"),
    }
    def accepts(p): return isinstance(p[0], int) and 0 <= p[0] < 4 and p[1] in variants and p[2] in ("train", "holdout")
    def builder(p):
        chart, variant, split = p; ring, scope, authority = rows[variant]
        return {"chart": chart, "variant": variant, "split": split,
                "six_facet_equation": "q3_source-q3_target-deltaF2=0",
                "coefficient_ring": ring, "parameter_scope": scope, "fill_authority": authority}
    spec = ConstructorSpec("painted-fill-authority-state", "PaintedFillState", ("chart", "variant", "split"), 2, "constructor-only", builder, accepts)
    applicable = lambda o: o.kind == spec.output_kind
    coarse = ObserverSpec("six-facet-equation-shadow", spec.output_kind, "FacetEquation", 1,
                          ("ring", "parameter-scope", "analytic-authority"), "observation-only", applicable,
                          lambda o: (o.payload["chart"], o.payload["six_facet_equation"]))
    fine = (
        ObserverSpec("fill-coefficient-ring", spec.output_kind, "CoefficientRing", 1, ("integral-signs", "scope"), "observation-only", applicable, lambda o: o.payload["coefficient_ring"]),
        ObserverSpec("fill-parameter-scope", spec.output_kind, "ParameterScope", 2, ("analytic-proof",), "observation-only", applicable, lambda o: o.payload["parameter_scope"]),
        ObserverSpec("fill-authority-plane", spec.output_kind, "AuthorityClass", 3, ("proof-body",), "observation-only", applicable, lambda o: o.payload["fill_authority"]),
    )
    return DomainBundle("painted-fill", spec, recipes(variants), coarse, fine,
                        ("fill-coefficient-ring", "fill-parameter-scope", "fill-authority-plane"))


def domain_bundles():
    return symmetry_bundle(), torsor_bundle(), Fredholm_bundle(), sign_bundle(), fill_bundle()
