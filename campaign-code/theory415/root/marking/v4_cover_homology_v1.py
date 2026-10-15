"""Integral push/transfer for the actual Ciani V4 cover's ordered meridians.

The choice of meridians is retained; no identification with old compiler marks.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent

def rows(M): return [[int(x) for x in r] for r in M.rows()]

def cover(n, inertia):
    assert n in (2,4) and len(inertia)==6
    assert all(0<=h<n for h in inertia)
    total=0
    for h in inertia: total ^= h
    assert total==0
    edges=[(g,k) for g in range(n) for k in range(6)]
    faces=[]
    for k,h in enumerate(inertia):
        seen=set()
        for g in range(n):
            if g in seen: continue
            orbit=sorted({g,g^h});seen.update(orbit)
            faces.append(('branch',k,tuple(orbit)))
    faces += [('global',-1,(g,)) for g in range(n)]
    d1=matrix(ZZ,n,len(edges));d2=matrix(ZZ,len(edges),len(faces))
    for e,(g,k) in enumerate(edges):
        d1[g,e]-=1;d1[g^inertia[k],e]+=1
    for f,(kind,k,orb) in enumerate(faces):
        if kind=='branch':
            for g in orb:d2[edges.index((g,k)),f]+=1
        else:
            g=orb[0]
            for k,h in enumerate(inertia):
                d2[edges.index((g,k)),f]-=1;g^=h
            assert g==orb[0]
    assert d1*d2==0
    Z=d1.right_kernel_matrix()
    boundaries=Z.transpose().solve_right(d2)
    assert all(x in ZZ for x in boundaries.list())
    S,U,V=matrix(ZZ,boundaries).smith_form()
    rank=S.rank();assert all(abs(S[i,i])==1 for i in range(rank))
    cycles=Z.transpose()*U.inverse()[:,rank:]
    projection=U[rank:,:]
    assert Z.transpose()*boundaries==d2
    return dict(n=n,inertia=inertia,edges=edges,faces=faces,d1=d1,d2=d2,
                Z=Z,cycles=cycles,projection=projection,
                betti=list(map(int,[n-d1.rank(),cycles.ncols(),len(faces)-rank])))

def induced(src,tgt,F):
    z=tgt['Z'].transpose().solve_right(F*src['cycles'])
    assert all(x in ZZ for x in z.list())
    H=tgt['projection']*z
    assert all(x in ZZ for x in H.list())
    return matrix(ZZ,H)

def quotient_maps(C,Q,quot):
    push0=matrix(ZZ,Q['n'],C['n'])
    for g in range(C['n']):push0[quot(g),g]=1
    push1=matrix(ZZ,len(Q['edges']),len(C['edges']))
    for j,(g,k) in enumerate(C['edges']):push1[Q['edges'].index((quot(g),k)),j]=1
    push2=matrix(ZZ,len(Q['faces']),len(C['faces']))
    for j,(kind,k,orb) in enumerate(C['faces']):
        target=(kind,k,tuple(sorted({quot(g) for g in orb})))
        push2[Q['faces'].index(target),j]=len(orb)//len(target[2])
    transfer0=push0.transpose();transfer1=push1.transpose()
    transfer2=matrix(ZZ,len(C['faces']),len(Q['faces']))
    for i in range(push2.nrows()):
        for j in range(push2.ncols()):
            if push2[i,j]: transfer2[j,i]=1
    assert Q['d1']*push1==push0*C['d1']
    assert Q['d2']*push2==push1*C['d2']
    assert C['d1']*transfer1==transfer0*Q['d1']
    assert C['d2']*transfer2==transfer1*Q['d2']
    push=induced(C,Q,push1);transfer=induced(Q,C,transfer1)
    assert push*transfer==2*identity_matrix(ZZ,2)
    return dict(push=push,transfer=transfer,push0=push0,push1=push1,push2=push2,
                transfer0=transfer0,transfer1=transfer1,transfer2=transfer2)

def run(inertia):
    C=cover(4,inertia);assert C['betti']==[1,6,1]
    quotient=[]
    for mask in (1,2,3):
        q=lambda g: int((g&mask).bit_count()%2)
        Q=cover(2,[q(h) for h in inertia]);assert Q['betti']==[1,2,1]
        m=quotient_maps(C,Q,q)
        quotient.append(dict(mask=mask,quotient=Q,maps=m))
    Phi=block_matrix([[r['maps']['transfer'] for r in quotient]])
    Psi=block_matrix([[r['maps']['push']] for r in quotient])
    assert Psi*Phi==2*identity_matrix(ZZ,6)
    assert Phi*Psi==2*identity_matrix(ZZ,6)
    assert abs(Phi.det())==8
    invs=[int(abs(x))for x in Phi.elementary_divisors()]
    assert invs==[1,1,1,2,2,2]
    kernel=matrix(GF(2),Phi).right_kernel_matrix().transpose()
    J=block_diagonal_matrix([matrix(GF(2),[[0,1],[1,0]])]*3)
    assert kernel.ncols()==3 and kernel.transpose()*J*kernel==0
    return dict(inertia=inertia,C_betti=C['betti'],C_d1=rows(C['d1']),C_d2=rows(C['d2']),
        C_H1_cycle_basis=rows(C['cycles']),
        quotients=[dict(mask=r['mask'],inertia=r['quotient']['inertia'],
            betti=r['quotient']['betti'],d1=rows(r['quotient']['d1']),d2=rows(r['quotient']['d2']),
            H1_cycle_basis=rows(r['quotient']['cycles']),
            chain_and_H1_maps={k:rows(v)for k,v in r['maps'].items()},
            pullback_kernel_order=1,Prym_dimension=2,Prym_polarization_type=[1,2],
            source_guard='Connected ramified double cover; branch inertia generates C2, so the source monodromy character quotient is zero.')for r in quotient],
        sum_pullback_H1=rows(Phi),joint_norm_H1=rows(Psi),
        isogeny_degree=8,Smith_invariants=invs,two_torsion_kernel_basis=rows(kernel),
        mod2_product_Weil_form=rows(J),kernel_maximal_isotropic=True,
        polarization='Pullback of canonical Jac(C) polarization is twice the product principal polarization; branch-specific Pryms have type(1,2).',
        marking_guard='Integral bases are defined by these retained lifted meridians and Smith choices; no old Pham, Work2 or compiler marking is identified.')

def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())

if __name__=='__main__':
    cases=[run([1,1,2,2,3,3]),run([1,2,3,1,2,3])]
    out=dict(schema='Theory415CianiV4IntegralJacobianMaps-v1',status='PASS',automatic_promotions=0,
        implementation=pin(__file__),source_plan=pin(D/'source-prym-valuation-probe-freeze-v1.json'),
        authority='Exact integral cover chains plus separate receiver-local geometric identification and polarization proof; not formal Lean.',
        cases=cases,scope='Actual smooth Ciani quartics with the named three nontrivial sign involutions and six distinct branch points in three inertia pairs.',
        nonclaims=['No geometric result for singular or disconnected inputs.','No original compiler H1 identification.','Branch labels/paths and coefficient place are retained choices.'])
    (D/'v4-cover-homology-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',cases=len(cases),degree=8,kernel='(Z/2)^3',Prym_type=[1,2])))
