"""Integrate the actual six old closed lifts into the reviewed integral98 basis.

All sheet matches use isolated complex intervals; circle/star intersections and
their signs are exact algebraic numbers. No period or Gram-rank inference.
"""
from sage.all import *
import ast, json, pathlib, hashlib

D=pathlib.Path(__file__).resolve().parent
old=D.parents[1]/'theory424'/'root'
src=old/'ns_sphere_monodromy_v4.py'
tree=ast.parse(src.read_text()); keep=[]
for node in tree.body:
    if isinstance(node,ast.For) and isinstance(node.target,ast.Tuple): break
    keep.append(node)
ns={'__file__':str(src)}
exec(compile(ast.Module(body=keep,type_ignores=[]),str(src),'exec'),ns)
C,R,A,I,base,bs,refs,labels=[ns[x] for x in ['C','R','A','I','base','bs','refs','labels']]
run_piece=ns['run_piece']; overlap=ns['overlap']; rad=ns['rad']; roots_interval=ns['roots_interval']
zeta=ns['zeta']
data=json.load(open(old/'ns-ribbon-homology-output-v2.json'))
H=matrix(ZZ,98,324,{(i,j):v for i,j,v in data['integral_basis_sparse']})
J=matrix(ZZ,data['basis_intersection'])
d2=matrix(ZZ,324,36,{(i,j):v for i,j,v in data['d2_sparse']})

def p_root(z,n):
    # Principal root fixes the displayed starting lift. The three p translates
    # enumerate all components regardless of this retained starting choice.
    return (z.log()/n).exp()

def shifted(state,shift):
    return [state[0],(-1)**shift[0]*state[1],zeta**shift[1]*state[2],zeta**shift[2]*state[3]]

allrows=[]; allcross=[]
for name,center,radius,deck in [('A',A(0),QQ(2),(1,1,0)),('B',2*I,QQ(5)/4,(1,2,1))]:
    v0=C(center+radius)
    if name=='A':
        w0=3*v0*(1+1/v0**2).sqrt()*(1+v0**2/9).sqrt()
    else:
        z=C(radius); w0=C.gen()*R(15).sqrt()*z*(1+1/z**2).sqrt()*(1+z/(3*C.gen())).sqrt()*(1+z/(5*C.gen())).sqrt()
    init=[w0]+[p_root(x,n) for x,n in zip(rad(v0,w0),[2,3,3])]
    pair=matrix(ZZ,3,324); records=[]
    q=polygen(AA)
    for bi,b in enumerate(bs):
        delta=b-base; a=base-center
        eq=(delta*delta.conjugate()).real()*q*q+2*(a*delta.conjugate()).real()*q+(a*a.conjugate()).real()-radius**2
        for u,m in eq.roots():
            if not 0<u<1:continue
            assert m==1
            point=base+A(u)*delta
            tang=I*(point-center)
            determinant=(tang.real()*delta.imag()-tang.imag()*delta.real()).real()
            assert determinant!=0; sign=1 if determinant>0 else -1
            theta=C((point-center)/radius).argument()
            if theta.upper()<0:theta+=2*R.pi()
            assert theta.lower()>0 and theta.upper()<(2*R.pi()).lower()
            circle=lambda t:C(center)+C(radius)*(C.gen()*theta*t).exp()
            atloop=run_piece(init,circle,QQ(0),QQ(1))
            line=lambda t:C(base)+(C(point)-C(base))*t
            atstem=[run_piece(ref,line,QQ(0),QQ(1)) for ref in refs]
            rec=dict(branch_index=bi,segment_parameter=str(u),point_box=str(C(point)),orientation=sign,sheets=[])
            for pshift in range(3):
                for turn in range(6):
                    wanted=shifted(atloop,((turn*deck[0])%2,(turn*deck[1])%3,(turn*deck[2]+pshift)%3))
                    matches=[]
                    for j,(wi,hh,ss,pp) in enumerate(labels):
                        candidate=shifted(atstem[wi],(hh,ss,pp))
                        if all(overlap(x,y) for x,y in zip(wanted,candidate)): matches.append(j)
                    assert len(matches)==1,(name,bi,pshift,turn,matches)
                    j=matches[0];pair[pshift,bi*36+j]+=sign
                    rec['sheets'].append(dict(component=pshift,turn=turn,sheet=j))
            records.append(rec)
            print(name,bi,'crossing',len(records),flush=True)
    assert pair*d2==0,'closed geometric loop must annihilate all face boundaries'
    pairing=pair*H.transpose();coords=pairing*J.inverse()
    assert all(x in ZZ for x in coords.list()); coords=matrix(ZZ,coords)
    assert coords*J==pairing
    allrows.extend(coords.rows()); allcross.append(dict(loop=name,starting_root_choice='principal h,s,p at theta=0',crossings=records,edge_pairings=[list(map(int,row)) for row in pair],coordinates=[list(map(int,row)) for row in coords]))
M=matrix(ZZ,allrows);gram=M*J*M.transpose()
expected=block_matrix(ZZ,[[zero_matrix(ZZ,3),matrix(ZZ,3,3,[-2]*9)],[matrix(ZZ,3,3,[2]*9),zero_matrix(ZZ,3)]])
assert gram==expected,(gram,expected)
sn=M.smith_form(transformation=False)
out=dict(schema='Theory425ActualOldLoopCoordinates-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,precision_bits=192,
    basis='Reviewed Theory424 integral geometric98 with positive complex orientation',components=allcross,coordinates=[list(map(int,row))for row in M],
    gram=[list(map(int,row))for row in gram],homology_rank=int(M.rank()),nonzero_smith_factors=[int(abs(x))for x in sn.diagonal()if x],
    integral_relations=[list(map(int,row))for row in M.left_kernel().basis_matrix()],certified_segments=len(ns['STEPS']),
    guards=['Literal A and B loops and retained starting radical choices; component permutations versus historical common-intersection cosets are immaterial to all-2 cross Gram.',
            'No original18/84/134, Work2/K3 cochain map or full49x98 period comparison follows.'])
(D/'ns-old-loop-coordinates-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','homology_rank','nonzero_smith_factors','integral_relations','certified_segments']}),flush=True)
