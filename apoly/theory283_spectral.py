"""Exact noncommuting word companions; no infinite spectral execution."""
from fractions import Fraction
import sympy as sp
from theory282_spectral import add,scale,reduce_word
from theory257_adjudication import ROOT,install,json_data,file_sha

def mul(a,b):
    r={}
    for w,c in a.items():
        for v,d in b.items():
            q=reduce_word(w+v);r[q]=r.get(q,0)+c*d
    return {w:c for w,c in r.items() if c}
def mm(a,b):return [[add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]
def delta(c,m,sign=1):
    S={(i,):1 for i in [1,-1,2,-2]};L=add({():4},scale(S,-1));A=mul(L,L)
    U={(1,)*m:sign};Ui={(-1,)*m:sign}
    return [[A,scale(mul(L,U),c)],[scale(mul(Ui,L),c),add(A,{():c*c})]],L,U,Ui
def t_formula(m):return 668 if m==0 else 534 if m==1 else 530
def formula(c,m,p):
    return [Fraction(1),Fraction(40+c*c,2),Fraction(1336+80*c*c+c**4,2),
      Fraction(52816+4008*c*c+3*c*c*t_formula(m)+120*c**4+c**6,2)][p]
def build():
    rows=[]
    for c in [1,2]:
        for m in range(4):
            D,L,U,Ui=delta(c,m);A=mul(L,L)
            corr=mul(mul(mul(A,Ui),A),U).get((),0);assert corr==t_formula(m)
            P=[[{():1},{}],[{},{():1}]]
            for p in range(4):
                entries=[[P[i][j].get((),0) for j in range(2)] for i in range(2)]
                val=Fraction(entries[0][0]+entries[1][1],2);assert val==formula(c,m,p)
                rows.append({'c':c,'m':m,'p':p,'moment':str(val),'framed_moment':entries,'correlation':corr})
                if p<3:P=mm(P,D)
            signed,_,_,_=delta(c,m,-1)
            for i in range(2):
                for j in range(2):assert signed[i][j]==scale(D[i][j],1 if i==j else -1)
            assert D[0][1].get((),0)==c*([4,-1,0,0][m])
    L=sp.diag(1,2,3);U=sp.Matrix([[0,1,0],[0,0,1],[1,0,0]]);I=sp.eye(3);Z=sp.zeros(3)
    B=L.row_join(2*U).col_join(Z.row_join(L));D=B.T*B
    assert D.det()==L.det()**4 and U*L!=L*U
    z=sp.I
    R=(z*sp.eye(6)-D).inv()
    schur=(z*I-L**2-4*L*U*(z*I-L**2-4*I).inv()*U.T*L).inv()
    assert sp.simplify(R[:3,:3]-schur)==Z
    wrong=(z*I-L**2-4*L*(z*I-L**2-4*I).inv()*L).inv()
    assert R[:3,:3]!=wrong
    install('theory283-spectral.json',json_data({'schema':'Theory283Spectral-v1',
      'proof':{'path':'theory283-spectral.md','sha256':file_sha(ROOT/'theory283-spectral.md')},
      'design':{'path':'theory283-spectral-design.json','sha256':file_sha(ROOT/'theory283-spectral-design.json')},
      'moments':rows,'finite_noncommuting_schur':True,'frame_sign_checks':8,
      'infinite_determinant':'729/64','analytic_authority':'written proof and scoped source; not computed by finite checks',
      'automatic_promotions':0}))
    print({'exact_moments':len(rows),'finite_schur':True,'sign_controls':8},flush=True)
if __name__=='__main__':build()
