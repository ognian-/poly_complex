from pathlib import Path
import importlib.util,json,gzip,runpy,math
P=Path(__file__).parent
spec=importlib.util.spec_from_file_location('bar','campaign-code/theory385/geometry/bar_bilinear_v1.py');b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b);C=b.C
# New power5 original ordinary bilinear operands are needed for prospective ternary comparison.
m=5;r=b.run(m);j3=C.top_dual()[("torus",(0,1,3))];p3=b.pull(3,j3,m);K3={a:-v for a,v in C.dual_contraction(3,p3).items()};expected=C.add((p3,-1),(j3,m**3));assert C.delta(2,K3)==expected
# Freeze actual addressed operands, rather than identifying this with a signed barword.
addressed=[]
for k,axes in [(2,(0,1)),(3,(0,1,3))]:
 addr=C.cell_address((2,2,1,0),axes)
 addressed.append({'degree':k,'axes':axes,'address':addr,'value':K3.get(addr,0)if k==2 else expected.get(addr,0)})
H2=next(x for x in r['rows']if x['pair']==[0,0])
S=runpy.run_path('campaign-code/theory386/integral-history/sevenary_sparse_v1.py');ns={'math':math};ss=Path('campaign-code/theory386/integral-history/sevenary_descent_v1.py').read_text();ns.update(S);exec(ss[ss.index('def project'):ss.index('c=((2,2,2,0)')],ns)
chars=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1)];cell=((2,2,1,0),(0,1,3));z=ns['project'](S['F'](3,cell,m),chars);rhs=ns['project'](S['defect'](3,cell,m),chars);lhs=ns['localbd'](z,chars);src={}
for face,v in S['bd'](cell).items():
 for cs,w in ns['project'](S['F'](3,face,m),chars).items():S['acc'](src,cs,v*w);S['acc'](lhs,cs,-v*w)
assert lhs==rhs
out={'schema':'theory388-original-bar-operand-probe-v1','automatic_promotions':0,'power':m,'ordinary_source_primitive_word':[0,1,3],'ordinary_K3_candidate':sorted(K3.items()),'ordinary_K3_equation':'dK3=-f_m^*j013+125j013','ordinary_H2_00':H2,'addressed_cells':addressed,'signed_geometric_F3':S['encode'](z),'signed_geometric_F3d':S['encode'](src),'signed_geometric_lower_terms':S['encode'](rhs),'signed_geometric_identity_checked':True,'omitting_F3d_first_nonzero_residual':S['encode'](src)[:1],'ordinary_to_signed_source_character_guard':'ordinary K3candidate has trivial coefficient; source signed productcharacter is(-1,-1,1,-1) foroddm5. No coefficientintertwiner identifies these local systems.','original_signed_bar_K3_complete':False,'exact_missing':'Original coefficient-indexed barlength3 differential, primitiveprojection and signedK3 together with the signedH2 comparison; the explicitordinary K3andH2 and geometricF3are separate operands.','registered_producer':'retained-splitting-parallel-transfer'}
(P/'bar-operand-probe-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('PASS actual changed ordinary K3/H2 and signedF3 source term; literalbar comparison guarded',addressed)
