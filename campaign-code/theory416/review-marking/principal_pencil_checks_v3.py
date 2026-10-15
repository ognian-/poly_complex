"""Independent compilation, arbitrary-input service, and genus-one lattice audit."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import importlib.util,json,random,subprocess,time
D=Path(__file__).parent;R=D.parent/'root'/'marking';started=time.monotonic()
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
p=load('principal114_review',R/'catalog_principal114_v1.py')
g=load('genus_one_review',R/'genus_one_pencil_v1.py')
data=read(R/'principal114-compilation-v1.json');dep=read(R/'principal114-dependencies-v1.json')
old=read('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json')
span=read(R/'pair-relation-span-v4.json');pencils=read(R/'genus-one-pencil-output-v2.json')
glue=read('campaign-code/theory415/root/marking/ns-gluing-probe-v1.json')
for obj in [data,pencils]:
    for ref in obj['pins']:assert pin(ref['path'])==ref
assert pin(R/'catalog_principal114_v1.py')['sha256']==dep['implementation']['sha256']
assert pin(R/'principal114-compilation-v1.json')['sha256']==dep['data']['sha256']==p.DATA_SHA256
C=matrix(ZZ,data['NS_class_matrix']);G=matrix(ZZ,glue['NS_Gram']);H=matrix(ZZ,data['relation_basis'])
E=matrix(ZZ,data['old_relation_function_exponents']);V=matrix(ZZ,data['old_function_divisors']);N=matrix(ZZ,data['new_function_divisors'])
assert H[:90]==matrix(ZZ,old['relation_basis'])==E*V
assert H[90:]==N==matrix(ZZ,[x['vector'] for x in span['selected']])
assert len(set(tuple(v) for v in C))==192
assert H*C==0 and H.rank()==114 and H.row_module()==H.row_module().saturation()
assert matrix(QQ,data['pivot_matrix_inverse'])*H.matrix_from_columns(data['pivot_columns'])==1
assert E*vector(ZZ,data['old_homogeneous_weights'])==0
ids=old['subcatalog_indices'];embedding=matrix(ZZ,len(ids),192)
for i,j in enumerate(ids):embedding[i,j]=1
assert H.row_module()==(C.matrix_from_rows(ids).left_kernel().basis_matrix()*embedding).row_module()

checks=[]
def preq(v):return dict(schema=p.SCHEMA,receiver=p.RECEIVER,divisor_coefficients=list(map(int,v)))
def greq(v):return dict(schema=g.SCHEMA,receiver=g.RECEIVER,relation_coefficients=list(map(int,v)))
def verify_function(v,response):
    assert response['status']=='CONSTRUCTED'
    coefficients=vector(ZZ,response['relation_coordinates']);assert coefficients*H==v
    recipe=response['function'];reconstructed=vector(ZZ,192)
    for term in recipe['old_section_factors']:
        assert term['recipe']==data['old_generator_functions'][term['index']]
        reconstructed+=term['exponent']*V[term['index']]
    for term in recipe['cofactor_function_factors']:
        assert term['exact_recipe']['json_pointer']=='/certificates/'+str(term['index'])
        reconstructed+=term['exponent']*N[term['index']]
    assert reconstructed==v
    assert recipe['numerator_degree_before_cancellation']==recipe['denominator_degree_before_cancellation']
    assert response['relation'] is True and response['automatic_promotions']==0

rng=random.Random(416901)
for j in range(6):
    coefficients=vector(ZZ,[rng.randint(-3,3) if (i+j)%3 else 0 for i in range(114)])
    v=coefficients*H;out=p.construct(preq(v));verify_function(v,out)
    assert out['relation_coordinates']==list(coefficients)
    checks.append(dict(case='new_dense_signed_combination_'+str(j),status=out['status'],nonzero_basis_coordinates=sum(x!=0 for x in coefficients)))
zero=vector(ZZ,192);verify_function(zero,p.construct(preq(zero)))
nonrelation=vector(ZZ,192);nonrelation[0]=1
assert p.construct(preq(nonrelation))['status']=='CHECKED-NONRELATION'
outside=next(v for v in C.left_kernel().basis() if v not in H.row_module())
assert p.construct(preq(outside))['status']=='UNCONSTRUCTED-RELATION'
assert g.construct(greq(outside))['status']=='UNCONSTRUCTED-RELATION'
checks.extend([dict(case='zero_function',status='CONSTRUCTED'),dict(case='actual_nonrelation',status='CHECKED-NONRELATION'),dict(case='outside114_actual_relation',status='UNCONSTRUCTED-RELATION')])

def reject(name,fn):
    try:fn()
    except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError) as error:
        checks.append(dict(case=name,status='GUARD-REJECTED',reason=str(error)));return
    raise AssertionError(('accepted hostile',name))
for value in [True,1.0,'1',100001]:
    req=preq(zero);req['divisor_coefficients'][0]=value
    reject('bad_integer_'+repr(value),lambda req=req:p.construct(req))
req=preq(zero);req['extra']=0;reject('extra_field',lambda:p.construct(req))
saved=p.DATA_SHA256;p.DATA_SHA256='0'*64
reject('changed_compilation_digest',lambda:p.construct(preq(zero)));p.DATA_SHA256=saved
ref=dict(data['cofactor_recipe_source']);ref['sha256']='0'*64
reject('changed_cofactor_dependency_digest',lambda:p.verify_pin(ref))
reject('outside_repository_dependency',lambda:p.verify_pin(dict(path='../outside.json',bytes=0,sha256='0'*64)))

# Independent exact geometry inputs for every selected pencil; no re-running
# the cofactor constructions or their certified determinants.
valid=[];classes=set()
for expected,selected in zip(pencils['results'],span['selected']):
    F=sum((C[i] for i in selected['positive']),vector(ZZ,18))
    Fminus=sum((C[i] for i in selected['negative']),vector(ZZ,18))
    assert F==Fminus
    square=F*G*F
    if square:
        assert square==4 and expected['status']=='NOT_GENUS_ONE_FIBER';continue
    assert gcd(F)==1 and gcd(F*G)==2
    assert all(C[i]*G*C[j]==0 for i in selected['positive'] for j in selected['negative'])
    degrees=[v*G*F for v in C];assert min(degrees)>=0
    assert degrees[expected['named_bisection']]==2
    Q=matrix(ZZ,expected['frame_Gram']);assert Q.det()==576 and Q.nrows()==16
    assert all(((-1)**j)*Q[:j,:j].det()>0 for j in range(1,17))
    for component in expected['vertical_components']:
        indices=component['indices'];M=C.matrix_from_rows(indices)
        assert M*G*M.T==matrix(ZZ,component['Gram'])
        assert all(degrees[i]==0 for i in indices)
        if component.get('complete_fiber'):
            assert vector(ZZ,component['positive_multiplicities'])*M==F
    valid.append(expected['relation_number']);classes.add(tuple(F))
assert len(valid)==20 and len(classes)==14

# Changed functions for the same fibration, not stored selected cofactor rows.
new_pencils=[([54,72],[69,80]),([49,65],[54,72])]
for plus,minus in new_pencils:
    v=vector(ZZ,192)
    for i in plus:v[i]+=1
    for i in minus:v[i]-=1
    assert list(v) not in data['new_function_divisors']
    response=g.construct(greq(v));assert response['status']=='CONSTRUCTED'
    F=vector(ZZ,response['fiber_class']);assert gcd(F)==1 and F*G*F==0
    assert response['index']==2 and response['no_section'] is True and response['frame_determinant']==576
    B=matrix(ZZ,response['frame_integral_basis']);assert B*G*F==0
    K=matrix(ZZ,[list(G*F)]).right_kernel()
    assert matrix(ZZ,[list(F)]+list(B.rows())).row_module()==K
    assert B*G*B.T==matrix(ZZ,response['frame_Gram'])
    checks.append(dict(case='new_actual_fiber_pair',positive=plus,negative=minus,status=response['status'],index=2))
v=vector(ZZ,span['selected'][4]['vector'])
reject('doubled_fiber',lambda:g.construct(greq(2*v)))
reject('square_four_relation',lambda:g.construct(greq(span['selected'][0]['vector'])))
reject('constant_is_not_pencil',lambda:g.construct(greq(zero)))
reject('nonrelation_is_not_pencil',lambda:g.construct(greq(nonrelation)))

# New bounded residual consequence, using the actual ample class.
h=vector(ZZ,read('campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json')['hyperplane_NS_coordinates'])
F=vector(ZZ,pencils['results'][4]['fiber_class']);residual=F-C[116]
assert F*G*h==4 and C[116]*G*h==2 and residual*G*h==2
assert C[116]*G*F==0 and residual*G*residual==-2 and residual*G*C[116]==2

# Exact native source pin and independently read window.
question=read(R/'genus-one-pencil-source-question-v1.json');source=question['source'];body=Path(source['path']).read_bytes()
assert len(body)==source['bytes'] and sha256(body).hexdigest()==source['sha256']
lines=body.decode('utf-8').splitlines();lo,hi=source['read_lines'];window='\n'.join(lines[lo-1:hi]).encode('utf-8')
assert sha256(window).hexdigest()==source['span_sha256']
out=dict(schema='Theory416PrincipalPencilIndependentReview-v3',status='PASS_EXACT_COMPILATION_CHANGED_INPUTS_AND_PENCIL_MATHEMATICS',automatic_promotions=0,
  pins=[pin(x) for x in [R/'catalog_principal114_v1.py',R/'principal114-compilation-v1.json',R/'principal114-dependencies-v1.json',R/'genus_one_pencil_v1.py',R/'genus-one-pencil-output-v2.json',R/'genus-one-pencil-derivations-v1.md',R/'genus-one-pencil-source-question-v1.json',source['path'],Path(__file__)]],
  compilation=dict(rank=114,entire132_integral_kernel=True,exact_recipe_reconstruction=True),checks=checks,
  pencils=dict(valid_cases=20,distinct_positive_fiber_classes=14,index=2,frame_rank=16,frame_determinant=576,all_frames_negative_definite=True),
  case4_residual=dict(catalog_component=116,multiplicity=1,effective_residual_class=list(map(int,residual)),residual_H_degree=2,residual_square=-2,intersection_with_C116=2,guard='Effectivity and multiplicity use the written genus-one fiber/ample-degree proof; residual irreducibility and equations uncomputed.'),
  source=dict(body_pin_valid=True,window_pin_valid=True,window_normalization='UTF8 LF-joined lines, no trailing newline',section_dependent_U_or_Mordell_Weil_claims_imported=False),
  limits=['Inherits the full rho18 geometric NS identification and proved divisor DAGs.','Index2 and no section apply to the named primitive genus-one pencils, not all fibrations on S.','The implementation is separately callable and bounded; no native grammar composition or complete singular-fiber/Jacobian equations.'],
  elapsed_seconds=time.monotonic()-started)
(D/'principal-pencil-checks-v3.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS principal114 compilation,',len(checks),'changed/hostile calls, all20 pencils and14classes, frame576 and residual116')
