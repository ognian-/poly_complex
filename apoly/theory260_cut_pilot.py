"""Exact branching-cut and finality/representability separators.

Finite table construction only; no assertion of general cut mutation or an
enriched model-category comparison follows from these witnesses.
"""
from theory260_equipment import FiniteCategory,FiniteFunctor,FiniteProfunctor,representability,finality,conjoint
from theory260_planner import clean

def poset(objects,relations):
    objects=tuple(objects);es=tuple(sorted(relations))
    return FiniteCategory(objects,es,{e:e[0] for e in es},{e:e[1] for e in es},
      {x:(x,x) for x in objects},{(g,f):(f[0],g[1]) for g in es for f in es if f[1]==g[0]})

def discrete_row(count):
    # B is discrete, so B^op=B. The row is a coproduct of its count distinct
    # point representables, not one count-element fibre at a single point.
    a=poset([0],[(0,0)]);b=poset(range(count),[(i,i) for i in range(count)])
    return FiniteProfunctor(a,b,{(0,i):(0,) for i in range(count)},
      {((0,0),i,0):0 for i in range(count)},
      {(0,(i,i),0):0 for i in range(count)})

def run():
    unary=representability(discrete_row(1));branching=representability(discrete_row(2))
    assert unary['status']=='represented' and branching['status']=='not_representable'
    v=poset(range(3),[(0,0),(1,1),(2,2),(0,1),(0,2)])
    pt=poset([0],[(0,0)])
    f=FiniteFunctor(v,pt,{0:0,1:0,2:0},{e:(0,0) for e in v.arrows})
    result=finality(f);rep=representability(conjoint(f))
    assert result['ordinary_final'] is True and rep['status']=='not_representable'
    return {'schema':'Theory260BranchingCutPilot-v1','unary_row':clean(unary),
      'branching_row':clean(branching),'V_to_point_finality':clean(result),
      'V_to_point_conjoint':clean(rep),
      'manual_homotopy_certificate':{'initial_object':0,
        'natural_transformation_constant_initial_to_identity':[[x,[0,x]] for x in range(3)],
        'proof':'Unique arrows from the initial object give a natural transformation const(0) => id, hence a nerve contraction.',
        'authority':'main finite categorical argument; beyond the checker terminal-object-only sufficient test'},
      'scope':'The branching incidence row is a coproduct of representables; finality does not imply an adjoint.',
      'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('adjudication/theory260/branching-cut-pilot-v1.json',json_data(run()))
