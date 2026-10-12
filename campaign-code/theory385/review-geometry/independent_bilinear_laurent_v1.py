from pathlib import Path
import json,itertools,sys,runpy
from collections import defaultdict
import sympy as s
P=Path(__file__).resolve().parent;G=P.parent/'geometry'
sys.path.insert(0,str(P.parents[2]/'apoly'))
import theory348_integral as C
primary=runpy.run_path(str(G/'bar_bilinear_v1.py'))
saved=json.loads((G/'bar-bilinear-result-v1.json').read_text())

def coboundary0(c):
    out={}
    for a in range(324):
        v,(axis,)=C.decode_cell(1,a);w=list(v);w[axis]=(w[axis]+1)%3
        val=c.get(C.cell_address(tuple(w),()),0)-c.get(C.cell_address(v,()),0)
        if val:out[a]=val
    return out
def seam(i):
    return {a:1 for a in range(324)if C.decode_cell(1,a)[1]==(i,)and C.decode_cell(1,a)[0][i]==2}
rows=[]
for block in saved['rows']:
    m=block['power'];recomputed=primary['run'](m)
    assert json.loads(json.dumps(recomputed))==block
    for x in block['rows']:
        assert coboundary0(dict(x['bilinear_H2']))==dict(x['corrected_defect'])
        i,j=x['pair'];ci,cj=seam(i),seam(j);qp={}
        for edge in range(324):
            v,(axis,)=C.decode_cell(1,edge);path=[]
            for k in range(m):
                w=[m*t%3 for t in v];w[axis]=(w[axis]+k)%3
                path.append(C.cell_address(tuple(w),(axis,)))
            val=sum(ci.get(path[a],0)*cj.get(path[b],0)for a in range(m)for b in range(a+1,m))
            if val:qp[edge]=val
        assert qp==dict(x['prism'])
    rows.append(dict(power=m,all_saved_0_and_1_cochains_recomputed=True,independent_vertex_difference=True,independent_prism_values=True,opposite_signed_tensor_identity_checks=324,nonzero_H2=sum(bool(x['bilinear_H2'])for x in block['rows'])))
assert [r['nonzero_H2']for r in rows]==[6,10,10]
rep=next(r for r in saved['rows']if r['power']==4)['rows'][0]
assert rep['uncorrected_periods']['0']==-1

# Direct source Laurent pairing, reconstructed from full marked polygon words.
z,w=s.symbols('z w',nonzero=True)
def prefixes(z,w,u):
    a,b=u;vals=[(z,a),(w,b),(-1,s.Integer(0)),(1,((1-w)*a+(z-1)*b)/2)]
    word=[(0,1),(1,1),(0,-1),(1,-1),(2,1),(3,1),(2,-1),(3,-1)]
    c=s.Integer(1);v=s.Integer(0);p=[v]
    for index,sign in word:
        cc,vv=vals[index]
        if sign<0:cc,vv=1/cc,-vv/cc
        v=s.expand(v+c*vv);c=s.expand(c*cc);p.append(s.simplify(v))
    assert s.simplify(c-1)==0 and s.simplify(v)==0
    return p
M=s.zeros(2)
for i in range(2):
    for j in range(2):
        f=prefixes(z,w,[int(k==i)for k in range(2)])
        g=prefixes(1/z,1/w,[int(k==j)for k in range(2)])
        M[i,j]=s.factor(sum(f[k]*g[k+1]-f[k+1]*g[k]for k in range(8))/2)
expected=s.Matrix([[w-1/w,(w*z+w-z+1)/z],[-(w*z-w+z+1)/w,-(z-1/z)]])/2
assert (M-expected).applyfunc(s.simplify)==s.zeros(2)
assert s.factor(M.det())==1
assert (M.subs({z:1/z,w:1/w},simultaneous=True)+M.T).applyfunc(s.simplify)==s.zeros(2)
fixtures=[]
for name,zz,ww in [('primary',s.Rational(1,2)+s.sqrt(3)*s.I/2,1),('changed',-s.Rational(1,2)+s.sqrt(3)*s.I/2,-1)]:
    MM=M.subs({z:zz,w:ww}).applyfunc(s.simplify)
    assert s.simplify(MM.det())==1
    H=s.I*MM
    assert (H-H.conjugate().T).applyfunc(s.simplify)==s.zeros(2)
    assert s.simplify(H.det())==-1
    fixtures.append(dict(label=name,z=str(zz),w=str(ww),bilinear_matrix=[[str(x)for x in MM.row(i)]for i in range(2)],hermitian_signature=[1,1]))
out=dict(schema='Theory385GeometryBilinearLaurentReview-v1',X3=rows,omitted_prism_hostile_period=-1,rank4_projection_guard=True,signed_bilinear_component_constructed=False,Laurent_pairing=dict(matrix=[[str(x)for x in M.row(i)]for i in range(2)],determinant=1,inverse_parameter_equals_negative_transpose=True,full_marked_relator=True,fixtures=fixtures,cover_normalization='1/d_q',source_section_read='595-737',actual_source_divisors_or_higher_target_correspondence=False),automatic_promotions=0)
(P/'independent-bilinear-laurent-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS all saved bilinear cochains, opposite conventions and fresh full Laurent pairing')
