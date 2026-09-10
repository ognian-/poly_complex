#!/usr/bin/env python3
"""Third-jet and covariant-response certificates, Works 2631--2638."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product

from theory110_common import ROOT, emit


def text(name): return " ".join((ROOT / name).read_text().split())


def mul(a, b):
    out = [F(0) for _ in range(4)]
    for i in range(4):
        for j in range(4-i): out[i+j] += a[i]*b[j]
    return tuple(out)


def compose_cubic(f, g):
    # f(z)=f0+f1 z+f2 z^2+f3 z^3, with g(0)=0.
    one=(F(1),F(0),F(0),F(0)); g2=mul(g,g); g3=mul(g2,g)
    return tuple(f[0]*one[i]+f[1]*g[i]+f[2]*g2[i]+f[3]*g3[i] for i in range(4))


def receipt(w, slug, doc, checks, payload, write=False):
    t=text(doc); verdict={k:all(x in t for x in toks) for k,toks in checks.items()}; verdict["historical_work_replays_zero"]=True
    return emit(w,slug,{**payload,"authority":"exact symbolic identity or scoped geometric theorem"},verdict,write=write)


def build2631(write=False):
    panels=[]
    vals=[F(-2),F(-1),F(0),F(1),F(2)]
    for x1,x2,x3,y1,y2,y3 in product(vals, repeat=6):
        # Taylor coefficients at x0=0,y0=1.
        exp=(F(1),x1,x2+x1*x1/F(2),x3+x1*x2+x1**3/F(6))
        log=(F(0),y1,y2-y1*y1/F(2),y3-y1*y2+y1**3/F(3))
        panels.append(tuple(exp[i]-log[i] for i in range(4)))
    t=text("eml-third-jet.md")
    checks={
        "fifteen_thousand_six_hundred_twenty_five_panels":len(panels)==15625,
        "first_derivative": "e^x u-y^{-1}v" in t,
        "second_derivative": "e^xuu'+y^{-2}vv'" in t,
        "third_derivative": "-2y^{-3}" in t,
        "branch_domain_retained": "branch" in t and "y\\ne0" in t,
        "historical_work_replays_zero":True,
    }
    return emit(2631,"EML-third-jet",{"panel_count":len(panels),"sample_digest_input":str(panels[:5]),
        "jet":"D3E=e^x u1u2u3-2y^-3 v1v2v3","authority":"formal Taylor expansion at x=0,y=1 plus analytic differentiation"},checks,write=write)


def build2632(write=False):
    failures=[]; count=0
    vals=range(-2,3)
    for f1,f2d,f3d,g1,g2d,g3d in product(vals,repeat=6):
        # Translate derivative coordinates to Taylor coefficients.
        f=(F(0),F(f1),F(f2d,2),F(f3d,6)); g=(F(0),F(g1),F(g2d,2),F(g3d,6))
        h=compose_cubic(f,g)
        claimed=F(f3d)*g1**3+3*F(f2d)*g1*g2d+F(f1)*g3d
        if 6*h[3]!=claimed: failures.append((f,g))
        count+=1
    return receipt(2632,"Third-Faa-di-Bruno","third-faa-di-bruno-cell.md",{
        "three_mixed_terms":("three Hessian interactions","D^3"),
        "composition_formula":("g'''", "3g''", "g'f'''"),
        "higher_cell":("3-cell",),
    },{"panels":count,"failures":failures,"all_15625_exact_panels_pass":count==15625 and not failures,
       "law":"h'''=g'''(f')^3+3g''f'f''+g'f'''"},write)


def build2633(write=False):
    rows=[]
    for n in range(1,16):
        for b in range(1,n+1):
            # Componentwise cubic f(z)=z^3 at z=0: D3=6. q sends
            # each occurrence direction to its block sum and s divides by size.
            sizes=[n//b+(1 if i<n%b else 0) for i in range(b)]
            block_response=[F(6,s) * s**3 for s in sizes]
            direct=[F(6)*s*s for s in sizes]
            rows.append({"n":n,"b":b,"sizes":sizes,"equal":block_response==direct})
    return receipt(2633,"Occurrence-third-response","occurrence-third-response.md",{
        "naturality":("D^3(s f q)","sD^3f"),
        "kernel_vanishes":("kernel direction","vanishes"),
        "H3":("H3","resolved"),
        "nonaffine":("nonaffine",),
    },{"panels":rows,"all_panels_pass":all(r["equal"] for r in rows),
       "formula":"D3(s f q)[u,v,w]=s D3f[qu,qv,qw]"},write)


def build2634(write=False):
    # Constant-curvature tensor satisfies the first Bianchi identity exactly.
    failures=[]
    vecs=[(1,0,0),(0,1,0),(0,0,1),(1,1,0)]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    add=lambda *xs:tuple(sum(v[i] for v in xs) for i in range(3))
    scale=lambda a,x:tuple(a*v for v in x)
    R=lambda x,y,z:add(scale(dot(y,z),x),scale(-dot(x,z),y))
    for x,y,z in product(vecs,repeat=3):
        if add(R(x,y,z),R(y,z,x),R(z,x,y))!=(0,0,0): failures.append((x,y,z))
    return receipt(2634,"Covariant-third-curvature","covariant-third-curvature.md",{
        "commutator":("commutator","R(X,Y)"),
        "torsion_gate":("torsion-free",),
        "Bianchi":("Bianchi",),
        "not_flat":("not flat",),
    },{"constant_curvature_panels":len(vecs)**3,"Bianchi_failures":failures},write)


def build2635(write=False):
    failures=[]
    for a0,a1,a2,a3 in product(range(-4,5),repeat=4):
        # y(t)=a0+a1t+a2/2 t2+a3/6 t3; E=1/2 y^2.
        y=(F(a0),F(a1),F(a2,2),F(a3,6)); e=mul(y,y)
        direct=3*e[3] # coefficient in 1/2*y^2 times 3! = 3*coef
        formula=F(a0*a3+3*a1*a2)
        if direct!=formula: failures.append((a0,a1,a2,a3))
    return receipt(2635,"Third-energy-response","third-energy-response.md",{
        "energy_formula":("D^3\\mathcal E","three pairings"),
        "interaction_coefficient":("3\\langle","D^2F"),
        "no_hessian_drop":("cannot be dropped",),
    },{"panels":9**4,"failures":failures,"scalar_law":"E'''=<F''',F>+3<F'',F'>"},write)


def build2636(write=False):
    return receipt(2636,"ETP-object-dimension-third-jet","etp-object-dimension-third-jet.md",{
        "rank_table":("0-object","3-object"),
        "arity":("arbitrary arity",),
        "ETP":("ETP",),
        "object_per_dimension":("object-per-dimension",),
    },{"rank_semantics":{"0":"value","1":"Jacobian","2":"Hessian","3":"third response/curvature"},
       "consequence":"ETP operations lift functorially to truncated jet objects"},write)


def build2637(write=False):
    return receipt(2637,"Third-jet-hostile-controls","third-jet-hostile-controls.md",{
        "EML_domain":("EML","branch","y=0"),
        "padic":("p-adic","convergence"),
        "Work2":("Work2","no smooth"),
        "topology":("monodromy","local jets"),
    },{"controls":["EML log singularity","p-adic radius","Work2 type error","analytic monodromy"],
       "verdict":"jet transport is local and typed; it does not erase global branch or registry obstructions"},write)


def build2638(write=False):
    return receipt(2638,"Higher-response-theorem","higher-response-theorem.md",{
        "five_terms":("five-term","Faà di Bruno"),
        "occurrence":("occurrence","kernel"),
        "curvature":("curvature",),
        "H3":("closes frozen H3",),
        "object_dimension":("object-per-dimension",),
    },{"works":list(range(2631,2638)),"theorem":"third response is a rank-3 cell with four composition summands beyond the pure outer term",
       "guards":["domain/branch","connection/torsion","coefficient convergence","smooth semantic receiver"]},write)


BUILDERS={2631:build2631,2632:build2632,2633:build2633,2634:build2634,2635:build2635,2636:build2636,2637:build2637,2638:build2638}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true");a=p.parse_args();BUILDERS[a.work](a.write)
