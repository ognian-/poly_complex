import json,pathlib,hashlib
P=pathlib.Path(__file__).parent
old=json.load(open('campaign-code/theory403/geometry/equation-portfolio-v1.json'));conics=json.load(open(P/'conic-output-v2.json'));assert conics['status']=='PASS'
out=dict(old);out['schema']='Theory404ProjectiveEquationPortfolio-v1';out['coefficient_field']='Retain Q(cube_root_3,i,omega) and each exact ordered section coefficient field embedded in the fixed algebraic closure specified by the eight Hensel branch labels. No minimal common compositum asserted.'
out['anti_divisors']=[]
for r in conics['sections']:
 out['anti_divisors'].append({'id':'D'+str(10+r['index']),'coefficient_field':r['coefficient_field'],'class':'[R_i]-[D0]-[D1]','R_equations_on_S':r['equations_on_S'],'positive_diagonal_Poincare_convention':True,'multiplicity':1,'projective_dimension':1})
out['D10_to_D17_status']='Explicit signed conic-minus-hyperplane ideals; all eight proved with exact positive diagonal Poincare convention. Opposite convention reverses all eight coordinates.'
out['constructor_domain_dimension']=40;out['complete_Hodge_class_dimension']=40;out['original_marking_adapter']=False
out['coefficient_names_warning']='The local section-field c and graph cube_root_3 are different algebraic elements; coefficient fields are attached to each ideal. Never identify them by variable name.'
(P/'equation-portfolio-v1.json').write_text(json.dumps(out,indent=2)+'\n')
