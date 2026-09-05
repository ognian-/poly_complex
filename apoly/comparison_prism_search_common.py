"""Prospectively frozen cubic/secondary/prism bundles for the generic kernel."""
from __future__ import annotations

from cross_domain_correspondence_common import DomainBundle
from generative_correspondence_kernel import ConstructorSpec
from generative_observer_collisions import ObserverSpec


def cubic_bundle():
    variants = ("geometric-zero", "strict-zero", "boundary-a", "boundary-b")
    panels = {
        "geometric-zero": (0, 0, 0, 0, 0, 0, 0, 0),
        "strict-zero": (0, 0, 0, 0, 0, 0, 0, 0),
        "boundary-a": (0, 1, 0, 0, -1, 0, 0, 0),
        "boundary-b": (0, 0, 1, 0, -1, 0, 0, 0),
    }

    def accepts(parameters):
        chart, variant, split = parameters
        return isinstance(chart, int) and 0 <= chart < 4 and variant in variants and split in ("train", "holdout")

    def builder(parameters):
        chart, variant, split = parameters
        authority = "strict-target" if variant == "strict-zero" else "geometric-aggregate"
        return {
            "chart": chart,
            "variant": variant,
            "split": split,
            "cubic": (0, 0, 0, 0),
            "q3_panel": panels[variant],
            "coefficient_authority": authority,
        }

    spec = ConstructorSpec(
        "zero-cubic-q3-variant", "ZeroCubicQ3Panel", ("chart", "variant", "split"),
        2, "constructor-only", builder, accepts,
    )
    recipes = tuple(
        (chart, variant, split)
        for split, charts in (("train", (0, 1)), ("holdout", (2, 3)))
        for chart in charts for variant in variants
    )
    applicable = lambda obj: obj.kind == "ZeroCubicQ3Panel"
    coarse = ObserverSpec(
        "binary-cubic-obstruction", spec.output_kind, "BinaryCubic", 1,
        ("ordered-q3-coefficients", "coefficient-authority", "primitive-gauge"),
        "observation-only", applicable, lambda obj: (obj.payload["chart"], obj.payload["cubic"]),
    )
    fine = (
        ObserverSpec(
            "coefficient-authority", spec.output_kind, "AuthorityClass", 1,
            ("ordered-q3-coefficients",), "observation-only", applicable,
            lambda obj: obj.payload["coefficient_authority"],
        ),
        ObserverSpec(
            "ordered-q3-panel", spec.output_kind, "IntegerVector", 2,
            ("direct-tree-history", "preferred-F2-gauge"), "observation-only", applicable,
            lambda obj: obj.payload["q3_panel"],
        ),
    )
    return DomainBundle(
        "zero-cubic-q3", spec, recipes, coarse, fine,
        ("coefficient-authority", "ordered-q3-panel"),
    )


def secondary_bundle():
    variants = ("constant", "translation-x", "translation-y", "endpoint-shadow")
    ports = {
        "constant": ("0", "0", "0"),
        "translation-x": ("1", "0", "beta"),
        "translation-y": ("0", "1", "-alpha"),
        "endpoint-shadow": ("0", "0", "0"),
    }
    ranks = {"constant": 0, "translation-x": 2, "translation-y": 2, "endpoint-shadow": 0}

    def accepts(parameters):
        chart, variant, split = parameters
        return isinstance(chart, int) and 0 <= chart < 4 and variant in variants and split in ("train", "holdout")

    def builder(parameters):
        chart, variant, split = parameters
        authority = "endpoint-only" if variant == "endpoint-shadow" else "geometric-Cartan"
        return {
            "chart": chart,
            "variant": variant,
            "split": split,
            "endpoint_map": "I4",
            "secondary_rank": ranks[variant],
            "Cartan_ports": ports[variant],
            "secondary_authority": authority,
        }

    spec = ConstructorSpec(
        "identity-endpoint-secondary-variant", "SecondaryTransport", ("chart", "variant", "split"),
        2, "constructor-only", builder, accepts,
    )
    recipes = tuple(
        (chart, variant, split)
        for split, charts in (("train", (0, 1)), ("holdout", (2, 3)))
        for chart in charts for variant in variants
    )
    applicable = lambda obj: obj.kind == "SecondaryTransport"
    coarse = ObserverSpec(
        "endpoint-unary-map", spec.output_kind, "LinearMap", 1,
        ("parameter-loop", "secondary-holonomy", "homotopy-authority"),
        "observation-only", applicable, lambda obj: (obj.payload["chart"], obj.payload["endpoint_map"]),
    )
    fine = (
        ObserverSpec(
            "secondary-rank", spec.output_kind, "NaturalNumber", 1,
            ("port-identity", "authority"), "observation-only", applicable,
            lambda obj: obj.payload["secondary_rank"],
        ),
        ObserverSpec(
            "secondary-Cartan-ports", spec.output_kind, "GradedPortMap", 2,
            ("chain-history",), "observation-only", applicable,
            lambda obj: obj.payload["Cartan_ports"],
        ),
        ObserverSpec(
            "secondary-authority", spec.output_kind, "AuthorityClass", 2,
            ("port-values",), "observation-only", applicable,
            lambda obj: obj.payload["secondary_authority"],
        ),
    )
    return DomainBundle(
        "identity-secondary", spec, recipes, coarse, fine,
        ("secondary-rank", "secondary-Cartan-ports", "secondary-authority"),
    )


def prism_bundle():
    variants = ("carrier-only", "current", "fixed-shadow", "painted-hypothesis")
    filled = {"carrier-only": 0, "current": 1, "fixed-shadow": 5, "painted-hypothesis": 5}
    authority = {
        "carrier-only": "finite-carrier",
        "current": "audited-current",
        "fixed-shadow": "fixed-tuple-overreach",
        "painted-hypothesis": "hypothetical-painted-proof",
    }

    def accepts(parameters):
        chart, variant, split = parameters
        return isinstance(chart, int) and 0 <= chart < 4 and variant in variants and split in ("train", "holdout")

    def builder(parameters):
        chart, variant, split = parameters
        return {
            "chart": chart,
            "variant": variant,
            "split": split,
            "oriented_boundary": "T1-T0-S_DM-S_MF+S_DF",
            "vertices": 6,
            "edges": 9,
            "faces": 5,
            "filled_faces": filled[variant],
            "authority_plane": authority[variant],
        }

    spec = ConstructorSpec(
        "comparison-prism-authority-variant", "ComparisonPrismState", ("chart", "variant", "split"),
        2, "constructor-only", builder, accepts,
    )
    recipes = tuple(
        (chart, variant, split)
        for split, charts in (("train", (0, 1)), ("holdout", (2, 3)))
        for chart in charts for variant in variants
    )
    applicable = lambda obj: obj.kind == "ComparisonPrismState"
    coarse = ObserverSpec(
        "finite-prism-incidence", spec.output_kind, "OrientedCellCarrier", 1,
        ("fill-status", "analytic-authority", "residual"), "observation-only", applicable,
        lambda obj: (obj.payload["chart"], obj.payload["vertices"], obj.payload["edges"], obj.payload["faces"], obj.payload["oriented_boundary"]),
    )
    fine = (
        ObserverSpec(
            "filled-face-count", spec.output_kind, "NaturalNumber", 1,
            ("face-identity", "analytic-authority"), "observation-only", applicable,
            lambda obj: obj.payload["filled_faces"],
        ),
        ObserverSpec(
            "prism-authority-plane", spec.output_kind, "AuthorityClass", 3,
            ("analytic-proof-body",), "observation-only", applicable,
            lambda obj: obj.payload["authority_plane"],
        ),
    )
    return DomainBundle(
        "comparison-prism-authority", spec, recipes, coarse, fine,
        ("filled-face-count", "prism-authority-plane"),
    )


def domain_bundles():
    return cubic_bundle(), secondary_bundle(), prism_bundle()
