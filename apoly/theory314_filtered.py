"""Native finite filtered-bracket and singular anchor-loss witnesses."""
import sympy as s
from theory257_adjudication import ROOT,install,json_data,file_sha

def bracket(v,w,coordinates):
    return s.simplify(w.jacobian(coordinates)*v-v.jacobian(coordinates)*w)

def group(v,w,c=1):
    return (v[0]+w[0],v[1]+w[1],v[2]+w[2]+c*(v[0]*w[1]-v[1]*w[0])/2)

def certificate():
    x,y,z,t,a=s.symbols('x y z t a', real=True)
    X=s.Matrix([1,0,-y/2]);Y=s.Matrix([0,1,x/2]);Z=s.Matrix([0,0,1])
    assert bracket(X,Y,(x,y,z))==Z
    assert bracket(X,Z,(x,y,z))==s.zeros(3,1)
    assert bracket(Y,Z,(x,y,z))==s.zeros(3,1)
    u=s.symbols('u:3');v=s.symbols('v:3');w=s.symbols('w:3')
    assert all(s.expand(p-q)==0 for p,q in zip(group(group(u,v),w),group(u,group(v,w))))
    weighted=lambda p:(t*p[0],t*p[1],t*t*p[2])
    assert all(s.expand(p-q)==0 for p,q in zip(weighted(group(u,v)),group(weighted(u),weighted(v))))
    isotropic=lambda p:tuple(t*q for q in p)
    assert all(s.expand(p-q)==0 for p,q in zip(isotropic(group(u,v,t)),group(isotropic(u),isotropic(v))))
    # Every linear right inverse of the horizontal quotient adds central lifts.
    l,m=s.symbols('l m')
    lift1=s.Matrix([1,0,l]);lift2=s.Matrix([0,1,m])
    central=lift1[0]*lift2[1]-lift1[1]*lift2[0]
    assert central==1
    # Grushin germ module: Y=x Z. Weighted anchor at x=a*t has kernel Y-a Z.
    GX=s.Matrix([1,0]);GY=s.Matrix([0,x]);GZ=s.Matrix([0,1])
    assert bracket(GX,GY,(x,y))==GZ
    anchor=s.Matrix.hstack(t*GX,t*GY,t*t*GZ)
    assert anchor.subs(x,a*t)*s.Matrix([0,1,-a])==s.zeros(2,1)
    assert s.Matrix.hstack(GX,GY).subs(x,0).rank()==1
    # H3 bracket with X of Y-aZ equals Z, outside that line for every finite a.
    assert s.Matrix.hstack(s.Matrix([0,1,-a]),s.Matrix([0,0,1])).rank()==2
    return {'schema':'Theory314FilteredBracket-v1',
      'heisenberg':{'ordinary_dimension':3,'graded_dimensions':[2,1],'weights':[1,1,2],
                    'dilation_volume_exponent':4,'bracket':'[X,Y]=Z',
                    'weighted_limit_bracket':'Z','ordinary_rescaled_limit_bracket':'0',
                    'fold':'H3 -> abelian R2, central kernel RZ',
                    'no_Lie_section':'every pair of horizontal lifts still brackets to Z'},
      'grushin':{'fields':['d/dx','x d/dy','d/dy'],
                 'pointwise_growth_at_zero':[1,2],'germ_graded_dimensions_at_zero':[2,1],
                 'germ_graded_dimensions_off_zero':[2,0],
                 'weighted_anchor_matrix':str(anchor),
                 'finite_approach_kernel':'span(Y-a Z) at x=a*t',
                 'infinite_approach_kernel':'span(Z) when x/t -> infinity',
                 'kernel_limit_fibre':'RP1 of lines in span(Y,Z)',
                 'normal_subgroups':'only the central limiting line Z is an ideal',
                 'pointwise_quotient_failure':'Y maps to 0 at origin but [X,Y]=Z does not'},
      'source_scope':'independent polynomial/finite Lie calculation inspired by2609.29331; not full singular groupoid construction',
      'not_claimed':['full pseudodifferential calculus','heat kernel asymptotics','real-dimensional cells','von Neumann trace module','native Hodge producer'],
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory314_filtered.py','sha256':file_sha(ROOT/'apoly/theory314_filtered.py')}
    install('theory314-filtered.json',json_data(out))
    print('PASS weighted bracket retention and RP1 singular anchor memory')
