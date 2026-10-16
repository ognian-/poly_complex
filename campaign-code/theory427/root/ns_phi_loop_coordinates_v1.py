"""Actual images of six C49 loops under phi, in the existing integral98.

Source continuation/intersection mechanism is applied to new geometric curves.
No coordinate is inferred from the desired Gram matrix or period values.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import ast
import json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
source = ROOT / 'campaign-code/theory425/root/ns_old_loop_coordinates_v1.py'
nodes = []
for node in ast.parse(source.read_text()).body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'allrows' for t in node.targets):
        break
    nodes.append(node)
ns = {'__file__': str(source)}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), 'exec'), ns)
names = ['C','R','A','I','base','bs','refs','labels','run_piece','overlap',
         'rad','p_root','shifted','H','J','d2','zeta']
globals().update({n: ns[n] for n in names})
old = json.loads((ROOT/'campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json').read_text())
oldC = matrix(ZZ, old['coordinates'])
allrows = []
components = []
for name, oldcenter, radius, deck in [('A',A(0),QQ(2),(1,1,0)),
                                     ('B',2*I,QQ(5)/4,(1,2,1))]:
    oldv = C(oldcenter+radius)
    if name == 'A':
        oldw = 3*oldv*(1+1/oldv**2).sqrt()*(1+oldv**2/9).sqrt()
    else:
        z=C(radius)
        oldw=C.gen()*R(15).sqrt()*z*(1+1/z**2).sqrt()*(1+z/(3*C.gen())).sqrt()*(1+z/(5*C.gen())).sqrt()
    oldstate = [oldw]+[p_root(x,n) for x,n in zip(rad(oldv,oldw),[2,3,3])]
    init = [-oldstate[0], C.gen()*oldstate[1], oldstate[2], oldstate[3]]
    center, direction = -oldcenter, -radius
    newv = C(center+direction)
    for root,n,value in zip(init[1:],[2,3,3],rad(newv,init[0])):
        assert (root**n-value).contains_zero()
    pair=matrix(ZZ,3,324)
    records=[]
    q=polygen(AA)
    for bi,bpoint in enumerate(bs):
        delta=bpoint-base
        offset=base-center
        eq=(delta*delta.conjugate()).real()*q*q+2*(offset*delta.conjugate()).real()*q+(offset*offset.conjugate()).real()-radius**2
        for u,m in eq.roots():
            if not 0<u<1:
                continue
            assert m==1
            point=base+A(u)*delta
            tangent=I*(point-center)
            det=(tangent.real()*delta.imag()-tangent.imag()*delta.real()).real()
            assert det!=0
            sign=1 if det>0 else -1
            # Start at phi of the retained original basepoint, not at the
            # positive-radius point of the transformed projected circle.
            theta=C((point-center)/direction).argument()
            if theta.upper()<0:
                theta+=2*R.pi()
            assert theta.lower()>0 and theta.upper()<(2*R.pi()).lower()
            circle=lambda t:C(center)+C(direction)*(C.gen()*theta*t).exp()
            atloop=run_piece(init,circle,QQ(0),QQ(1))
            line=lambda t:C(base)+(C(point)-C(base))*t
            atstem=[run_piece(ref,line,QQ(0),QQ(1)) for ref in refs]
            rec=dict(branch_index=bi,segment_parameter=str(u),point_box=str(C(point)),orientation=sign,sheets=[])
            for pshift in range(3):
                for turn in range(6):
                    wanted=shifted(atloop,((turn*deck[0])%2,(turn*deck[1])%3,(turn*deck[2]+pshift)%3))
                    matches=[]
                    for index,(wi,hh,ss,pp) in enumerate(labels):
                        candidate=shifted(atstem[wi],(hh,ss,pp))
                        if all(overlap(x,y) for x,y in zip(wanted,candidate)):
                            matches.append(index)
                    assert len(matches)==1,(name,bi,pshift,turn,matches)
                    sheet=matches[0]
                    pair[pshift,bi*36+sheet]+=sign
                    rec['sheets'].append(dict(component=pshift,turn=turn,sheet=sheet))
            records.append(rec)
            print('phi'+name,bi,'crossing',len(records),flush=True)
    assert pair*d2==0
    pairing=pair*H.transpose()
    coords=pairing*J.inverse()
    assert all(c in ZZ for c in coords.list())
    coords=matrix(ZZ,coords)
    assert coords*J==pairing
    allrows.extend(coords.rows())
    components.append(dict(loop='phi'+name,center=str(center),signed_initial_radius=str(direction),
                           initial_sheet='phi of retained425 principal roots: (-w,i*h,s,p)',
                           crossings=records,edge_pairings=[list(map(int,row))for row in pair],
                           coordinates=[list(map(int,row))for row in coords]))
M=matrix(ZZ,allrows)
assert M*J*M.transpose()==oldC*J*oldC.transpose()
assert sum(M.rows()[:3])==sum(oldC.rows()[:3])
assert sum(M.rows()[3:])==sum(oldC.rows()[3:])
expanded=oldC.stack(M)
smith=expanded.smith_form(transformation=False)
out=dict(schema='Theory427ActualPhiLoopCoordinates-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',
         ordered_generators=['phiA0','phiA1','phiA2','phiB0','phiB1','phiB2'],
         coordinates=[list(map(int,row))for row in M],components=components,
         expanded_order=['A0','A1','A2','B0','B1','B2','phiA0','phiA1','phiA2','phiB0','phiB1','phiB2'],
         expanded_rank=int(expanded.rank()),
         expanded_smith=[int(abs(x))for x in smith.diagonal()if x],
         expanded_gram=[list(map(int,row))for row in expanded*J*expanded.transpose()],
         integral_relations=[list(map(int,row))for row in expanded.left_kernel().basis_matrix()],
         full_deck_invariant_sums_fixed=True,intersection_pairing_preserved_on_actual_images=True,
         certified_segments=len(ns['ns']['STEPS']),precision_bits=192,
         implementation_input=dict(path=str(source.relative_to(ROOT)),bytes=source.stat().st_size,sha256=sha256(source.read_bytes()).hexdigest()),
         guards=['Actual transformed six loops; no full98 phi matrix claimed.',
                 'Smith factors concern the generated expanded cycle lattice inside geometric98.',
                 'Original Work2/poly/object/18/84/134 cochain, metric and cup comparisons remain separate.'],
         root_adjudicated=False,automatic_promotions=0)
(D/'ns-phi-loop-coordinates-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','expanded_rank','expanded_smith','integral_relations','certified_segments']}),flush=True)
