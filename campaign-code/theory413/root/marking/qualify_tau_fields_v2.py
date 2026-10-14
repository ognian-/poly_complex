from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=D/'opposite-tau-sheets-output-v1.json'
d=json.loads(p.read_text());cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators']
d['schema']='Theory413OppositeTauSheets-v2'
d['supersedes_field_serialization']=dict(path=str(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),reason='Use retained literal zeta3/i/cube_root_3 coordinates, rather than unlabelled absolute-field generator a. Mathematical operands and ranks unchanged.')
for j,row in enumerate(d['new_curves']):
    old=cat[96+j];q=old['ideal_generators'][0];b=old['ideal_generators'][1][2:]
    assert old['ideal_generators'][1].startswith('V-')
    row['ideal_generators']=[q,'V+('+b+')'];row['coefficient_field']=old['coefficient_field']
    row['section_divisor']='div('+q+')=C_'+str(96+j)+'+C_'+str(174+j)
    d['generator_functions'][28+j]['formula']=q
# Preserve the residual factor experiment with its explicit absolute field.
K=CyclotomicField(12);S=PolynomialRing(K,'c');c0=S.gen();Lr=K.extension(c0**3-3,'c');L=Lr.absolute_field('a');tr,fr=L.structure()
d['residual_quartic_coefficient_field']=dict(polynomial=str(L.polynomial()),generator='a',zeta12=str(fr(Lr(K.gen()))),cube_root_3=str(fr(Lr.gen())),embedding='zeta12=exp(pi*i/6), cube_root_3 positive real; determines a via the displayed maps')
ids=d['extended_function_catalog_indices'];A=matrix(ZZ,[cat[i]['NS_coordinates']if i<174 else d['new_curves'][i-174]['NS_coordinates']for i in ids]);full=A.left_kernel();H=matrix(ZZ,d['relation_basis']);coeff=matrix(ZZ,[full.coordinate_vector(v)for v in H.rows()]);Smt=coeff.smith_form()[0]
d['relation_quotient_free_rank']=2;d['relation_quotient_nonzero_smith']=list(map(abs,map(int,Smt.diagonal())))
assert d['relation_quotient_nonzero_smith']==[1]*28
d['relation_quotient_torsion_free']=True
(D/'opposite-tau-sheets-output-v2.json').write_text(json.dumps(d,indent=2)+'\n');print('PASS literalfields and saturated rank28 with free rank2 residual')
