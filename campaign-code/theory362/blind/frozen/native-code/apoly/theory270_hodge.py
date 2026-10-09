"""Finite cycle push/orbit kernel; not a Chow-group or resolution solver."""
from fractions import Fraction
from theory257_adjudication import ROOT,install,json_data,file_sha

def tidy(c):return {k:v for k,v in c.items() if v}
def acted(c):
    out={}
    for (kind,main,point),v in c.items():
        key=(kind,main,(point+2)%4) if kind=='point-main' else (kind,main,point)
        out[key]=out.get(key,0)+v
    return tidy(out)
def odd(c):
    tc=acted(c)
    return tidy({k:(c.get(k,0)-tc.get(k,0))/2 for k in c.keys()|tc.keys()})
def boundary(weights=None):
    weights=[Fraction(1)]*4 if weights is None else list(map(Fraction,weights))
    if len(weights)!=4:raise ValueError('four addressed source tails required')
    c={('main-point',i,j):Fraction(2) for i in range(2) for j in range(4)}
    c.update({('point-main',i,j):2*weights[j] for i in range(2) for j in range(4)})
    return c
def packet():
    c=boundary();missing=boundary([1,1,0,1]);changed=boundary([1,1,2,1])
    return {'schema':'Theory270CoarseBoundary-v1','carrier':'fixed signed octic, named odd reciprocal graph, Q',
      'unsigned_cones':[{'kind':k[0],'main':k[1],'point':k[2],'multiplicity':str(v)}for k,v in sorted(c.items())],
      'cone_count':len(c),'unsigned_multiplicity_sum':int(sum(c.values())),
      'main_tail_projection_degree':2,'each_quotient_graph_pullback_degree':2*4*4*2,
      'bridge_source_multiplicity':2,'bridge_supports_per_graph':16,
      'bridge_generic_pullback_length':4,'bridge_push_dimension':[1,0],
      'odd_residual_terms':len(odd(c)),'missing_tail_odd_terms':len(odd(missing)),
      'changed_tail_odd_terms':len(odd(changed)),
      'coarse_class':'zero by explicit equivariant cycle push',
      'resolved_class':'nonzero exceptional-support class by separate sourced regulator argument',
      'proof':{'path':'theory270-hodge.md','sha256':file_sha(ROOT/'theory270-hodge.md')},
      'authority':'finite cycle arithmetic supports separate geometric proof','automatic_promotions':0}
if __name__=='__main__':install('theory270-hodge-v2.json',json_data(packet()))
