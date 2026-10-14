from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
rd=lambda p:json.loads(Path(p).read_text());M=lambda x:matrix(QQ,x)
glue=rd(D/'integral-gluing-output-v1.json');orb=rd(D/'mixed-orbit-output-v2.json');mixed=rd(D/'mixed-conic-actual-output-v1.json');inv=rd(D/'mixed-conic-inverse-output-v1.json');old=rd('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json');cat=rd('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves']
N=M(glue['primitive_NS_original22']);K=M(old['K16_basis_original20']);h=vector(QQ,[0]*20+[1,1]);E=identity_matrix(QQ,22);gens=[]
def add(name,v,ideal,field):
    nc=N.solve_left(vector(QQ,v));assert all(x in ZZ for x in nc)
    gens.append(dict(id=name,NS_coordinates=list(map(str,nc)),original22=list(map(str,v)),ideal_generators=ideal,coefficient_field=field,multiplicity=1))
for c in cat:
    v=vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h
    add('anti-conic-'+str(c['index']),v,c['ideal_generators'],c['field'])
for j,v in enumerate(M(glue['tauplus_conic_original22']).rows()):
    fam,k=divmod(j,3);c='(-1)*zeta3^%d'%k if fam==0 else'(-cube_root_3/3)*zeta3^%d'%k
    alpha='i/(%s)'%c if fam==0 else'i/(3*(%s))'%c
    add('tauplus-conic-'+str(j),v,['(%s)*u^2-t*z'%c,'V-(%s)*u*(t^2%s2*z^2)'%(alpha,'-'if fam==0 else'+')],dict(symbols=['i','zeta3','cube_root_3'],relations=['i^2+1','zeta3^2+zeta3+1','cube_root_3^3-3'],embedding='i positive imaginary; zeta3=exp(2pi*i/3); cube_root_3 positive real'))
ls=list(M(glue['branch_lines_original22']).rows())+[E[20]]
for j,v in enumerate(ls):
    eq='t-(%d)*z'%[-2,-1,0,1,2][j]if j<5 else'z'
    for sign,w in [(1,v),(-1,h-v)]:add('branch-%d-sheet%d'%(j,sign),w,[eq,'V-%d*i*u^3'%sign],dict(symbols=['i'],relations=['i^2+1'],embedding='positive imaginary'))
for j,o in enumerate(orb['orbit']):
    a=o['g'];b=o['sigma'];source=next(c for c in cat if c['field']['g_root_index']==o['root_index']and c['field']['g_polynomial']==cat[0]['field']['g_polynomial'])
    # Literal polynomial substitutions; no implied field or class identification.
    substitutions={'t':'((-1)^%d*t)'%a,'u':'(i^(-%d)*zeta3^(-%d)*u)'%(a,b),'z':'z','V':'(i^%d*V)'%a}
    import re
    ideal=[re.sub(r'\b(t|u|z|V)\b',lambda m:substitutions[m[1]],s)for s in mixed['ideal_generators']]
    field=dict(symbols=['k','i','zeta3'],absolute_polynomial=mixed['field_polynomial'],z12_in_k=inv['base_generator_in_absolute'],g_in_k=inv['g_in_absolute'],relations=['i=z12(k)^3','zeta3=z12(k)^4'],embedding=dict(z12='exp(pi*i/6)',g_root_index=o['root_index'],g_isolating_rectangle=source['field']['g_isolating_rectangle'],g_root_order=source['field']['g_root_order']))
    add('mixed-conic-%d'%j,o['original22'],ideal,field)
A=matrix(ZZ,[g['NS_coordinates']for g in gens]);H,T=A.hermite_form(transformation=True,include_zero_rows=False)
assert H.nrows()==18 and T*A==H and abs(H.det())==4
out=dict(schema='Theory408ActualIntegralDivisorCycleCatalog-v1',status='PASS',automatic_promotions=0,source_marking='Theory408-primitive-NS18-in-actual-compact22-v1',primitive_NS_original22=glue['primitive_NS_original22'],primitive_NS_Gram=glue['primitive_NS_Gram'],positive_metric=rd(D/'polarized-product-output-v1.json')['NS_positive_metric'],generators=gens,integral_cycle_lattice_basis_NS=[[str(v)for v in row]for row in H.rows()],input_to_lattice_basis=[[str(v)for v in row]for row in H.inverse().rows()],basis_to_actual_generators=[[str(v)for v in row]for row in T.rows()],known_cycle_index=4,quotient='C2 x C2',full_primitive_NS_generated=False)
(D/'integral-cycle-catalog-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(gens),'actual generators, integral lattice index4')
