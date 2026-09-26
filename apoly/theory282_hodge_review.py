"""Independent angular-wedge enumeration and symbolic orientation check."""
import json
import sympy as s
from theory257_adjudication import ROOT,install,json_data,file_sha

def wedge(a,b,t):
    length=(b-a)%256;pos=(t-a)%256
    assert length not in (0,128) and pos not in (0,length)
    if length<128:return int(0<pos<length)
    return -int(0<(t-b)%256<256-length)

def count(j,k):
    A=T=0
    for hh in (0,1):
        for bb in (0,1):
            for dd in (0,1):
                for qq in (0,1):
                    A+=(-1)**(hh+bb+dd+qq)*wedge(64*(j+qq),163+64*(bb+dd-hh+k),16)
        for ell in range(8):
            for bb in (0,1):
                tangent=wedge(17+64*bb,144+32*(ell+hh),128)
                for dd in (0,1):
                    for qq in (0,1):
                        normal=wedge(-14+64*dd,80+32*(hh-ell+2*(j+qq))-64*k,0)
                        T+=(-1)**(hh+bb+dd+qq)*tangent*normal
    return A,T,A+T

def run():
    rows=[{'k':k,'j':j,'values':count(j,k)} for k in range(4) for j in range(4)]
    author=json.loads((ROOT/'theory282-hodge.json').read_text())
    for r,a in zip(rows,author['branch_cases']):assert list(r['values'])==[a['a1_total'],a['full_eight_sheet_a_plus_i_total'],a['total']]
    A,B,D,Q,ar,ai,br,bi,sb,sd,cb,cd=s.symbols('A B D Q ar ai br bi sb sd cb cd')
    f=s.Matrix([ar*Q**2-br*B*D,ai*Q**2-bi*B*D,sb*B**8-sd*D**8,A-cb*B**8+cd*D**8])
    det=s.factor(f.jacobian([A,B,D,Q]).det())
    expected=-16*Q*(B**8*sb+D**8*sd)*(ar*bi-ai*br)
    assert s.expand(det-expected)==0
    assert [count(j,0)[2] for j in range(4)]==[-1,-1,1,1]
    paths=['theory282-hodge.md','theory282-hodge.json','theory282-hodge-design.json',
      'theory282-hodge-review.md','apoly/theory282_hodge_review.py','theory281-hodge.md',
      'theory281-hodge-clarification.md','theory280-hodge.md','theory280-hodge-clarification.md']
    install('theory282-hodge-review.json',json_data({'schema':'Theory282IndependentHodgeReview-v1',
      'verdict':'accept scoped oriented intersection and affine Chow nonvanishing',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'independent_cases':rows,'symbolic_jacobian':str(det),'author_imports':False,
      'topology_authority':'independent written review, not finite-code proof','automatic_promotions':0}))
    print({'independent_branch_cases':len(rows),'symbolic_orientation':True,'pair':[-1,-1]})
if __name__=='__main__':run()
