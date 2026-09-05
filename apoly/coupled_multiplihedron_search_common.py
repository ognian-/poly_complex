"""Prospectively frozen coupled/J2/J3 bundles for the unchanged search kernel."""
from __future__ import annotations

from fractions import Fraction as Q

from cross_domain_correspondence_common import DomainBundle
from generative_correspondence_kernel import ConstructorSpec
from generative_observer_collisions import ObserverSpec


def coupled_bundle():
    def accepts(parameters):
        numerator,denominator,sign,split=parameters
        return isinstance(numerator,int) and isinstance(denominator,int) and 0<numerator<denominator and sign in (-1,1) and split in ("train","holdout")
    def builder(parameters):
        numerator,denominator,sign,split=parameters;s=Q(sign*numerator,denominator)
        return {"s":(s.numerator,s.denominator),"split":split,"action":(("M",2),("X",0),("Y",0),("m",-2)),
                "intrinsic_metric_signature":((s*s).numerator,(s*s).denominator),"marked_mixed_Hessian":(s.numerator,s.denominator),
                "reflection_orientation":1 if sign>0 else -1}
    spec=ConstructorSpec("coupled-chamber-member","CoupledMorseChart",("numerator","denominator","sign","split"),2,"constructor-only",builder,accepts)
    recipes=tuple((n,d,sign,split) for split,values in (("train",((1,4),(1,2))),("holdout",((1,3),(2,3)))) for n,d in values for sign in (-1,1))
    applicable=lambda obj:obj.kind=="CoupledMorseChart"
    coarse=ObserverSpec("critical-action-packet",spec.output_kind,"ActionPacket",1,("coupling-magnitude","coupling-sign","marked-frame"),"observation-only",applicable,lambda o:o.payload["action"])
    fine=(
        ObserverSpec("intrinsic-graph-metric-signature",spec.output_kind,"MetricScalar",1,("coupling-sign","marked-frame"),"observation-only",applicable,lambda o:o.payload["intrinsic_metric_signature"]),
        ObserverSpec("marked-mixed-Hessian",spec.output_kind,"MarkedTwoJet",2,(),"observation-only",applicable,lambda o:o.payload["marked_mixed_Hessian"]),
        ObserverSpec("reflection-orientation",spec.output_kind,"OrientationSign",3,("coupling-magnitude",),"observation-only",applicable,lambda o:o.payload["reflection_orientation"]),
    )
    return DomainBundle("coupled-chamber",spec,recipes,coarse,fine,("intrinsic-graph-metric-signature","marked-mixed-Hessian","reflection-orientation"))


def J2_bundle():
    charts=((1,0,0,1),(1,1,0,1),(0,1,1,0),(1,0,1,-1))
    variants=("full","delete-below","delete-above","erase-orientation")
    full=(("paint-below",-1),("paint-above",1),("output-break",0),("left-input-break",0),("right-input-break",0))
    def accepts(parameters):
        chart,variant,split=parameters
        return isinstance(chart,int) and 0<=chart<len(charts) and variant in variants and split in ("train","holdout")
    def builder(parameters):
        chart,variant,split=parameters;incidence=list(full)
        if variant=="delete-below":incidence=[x for x in incidence if x[0]!="paint-below"]
        elif variant=="delete-above":incidence=[x for x in incidence if x[0]!="paint-above"]
        elif variant=="erase-orientation":incidence=[(name,abs(coef)) for name,coef in incidence]
        return {"chart":charts[chart],"variant":variant,"split":split,"product_mismatch":(0,0,0,0),
                "face_count":len(incidence),"oriented_incidence":tuple(incidence)}
    spec=ConstructorSpec("J2-incidence-variant","PaintedCompatibilityCarrier",("chart","variant","split"),3,"constructor-only",builder,accepts)
    recipes=tuple((chart,variant,split) for split,indices in (("train",(0,1)),("holdout",(2,3))) for chart in indices for variant in variants)
    applicable=lambda obj:obj.kind=="PaintedCompatibilityCarrier"
    coarse=ObserverSpec("J2-product-mismatch",spec.output_kind,"DerivedMismatch",1,("face-incidence","orientation","zero-breaking-species"),"observation-only",applicable,lambda o:(o.payload["chart"],o.payload["product_mismatch"]))
    fine=(
        ObserverSpec("J2-face-count",spec.output_kind,"NaturalNumber",1,("face-identity","orientation"),"observation-only",applicable,lambda o:o.payload["face_count"]),
        ObserverSpec("J2-oriented-incidence",spec.output_kind,"OrientedChain",2,(),"observation-only",applicable,lambda o:o.payload["oriented_incidence"]),
    )
    return DomainBundle("J2-damage",spec,recipes,coarse,fine,("J2-face-count","J2-oriented-incidence"))


def J3_bundle():
    facets=("F1-q3","F2-q2-left","F2-q2-right","q3-F1-cube","q2-F1-F2","q2-F2-F1")
    variants=("full-geometric","delete-source","delete-target","strict-shadow")
    def accepts(parameters):
        chart,variant,split=parameters
        return isinstance(chart,int) and 0<=chart<4 and variant in variants and split in ("train","holdout")
    def builder(parameters):
        chart,variant,split=parameters;support=list(facets);authority="geometric-coefficients-open"
        if variant=="delete-source":support.remove("F1-q3")
        elif variant=="delete-target":support.remove("q3-F1-cube")
        elif variant=="strict-shadow":authority="strict-formal-model-only"
        return {"chart":chart,"variant":variant,"split":split,"strict_boundary_shadow":"six-zero-facets",
                "edge_count":len(support),"facet_support":tuple(support),"coefficient_authority":authority}
    spec=ConstructorSpec("J3-hexagon-variant","J3CompatibilityCarrier",("chart","variant","split"),3,"constructor-only",builder,accepts)
    recipes=tuple((chart,variant,split) for split,indices in (("train",(0,1)),("holdout",(2,3))) for chart in indices for variant in variants)
    applicable=lambda obj:obj.kind=="J3CompatibilityCarrier"
    coarse=ObserverSpec("J3-strict-zero-shadow",spec.output_kind,"StrictBoundaryShadow",1,("facet-incidence","coefficient-authority","orientation"),"observation-only",applicable,lambda o:(o.payload["chart"],o.payload["strict_boundary_shadow"]))
    fine=(
        ObserverSpec("J3-edge-count",spec.output_kind,"NaturalNumber",1,("facet-identity","coefficient-authority"),"observation-only",applicable,lambda o:o.payload["edge_count"]),
        ObserverSpec("J3-facet-support",spec.output_kind,"FacetSupport",2,("coefficient-authority",),"observation-only",applicable,lambda o:o.payload["facet_support"]),
        ObserverSpec("J3-coefficient-authority",spec.output_kind,"AuthorityClass",2,("individual-coefficients",),"observation-only",applicable,lambda o:o.payload["coefficient_authority"]),
    )
    return DomainBundle("J3-probe",spec,recipes,coarse,fine,("J3-edge-count","J3-facet-support","J3-coefficient-authority"))


def domain_bundles():return (coupled_bundle(),J2_bundle(),J3_bundle())
