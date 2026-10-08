"""Freeze finite actual boundary cycle/lattice/period proofs and source guards."""
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as F
import hashlib,json,sys,unittest
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'tests'))
from sage.all import ZZ,QQ,PolynomialRing,NumberField,matrix
import theory358_periods as p
D=Path(__file__).resolve().parent

def write(name,value):
    path=D/name;path.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n');return path
def pin(path):
    path=Path(path)
    return {'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
def mat(A):return [[int(v) for v in row] for row in A.rows()]
def label(x):return [x[0],list(x[1]) if isinstance(x[1],tuple) else x[1]]

def run():
    labels=p.native.top_labels();keys=[(I,k) for I in p.TRIPLES for k in range(3)]
    cycles=[p.native_torus(I,k) for I,k in keys]
    coordinates=[p.native.top_coordinates(c) for c in cycles]
    M=matrix(ZZ,84,30,lambda i,j:coordinates[j].get(labels[i],0))
    S,U,V=M.smith_form();assert U*M*V==S and abs(U.det())==abs(V.det())==1
    assert M.rank()==24 and [S[i,i] for i in range(24)]==[1]*24
    pairs=list(combinations(range(5),2))
    R=matrix(ZZ,30,10,lambda row,col:(-1)**keys[row][0].index(next(r for r in keys[row][0] if r not in pairs[col])) if set(pairs[col]).issubset(keys[row][0]) else 0)
    assert M*R==0
    SR=R.smith_form()[0];assert R.rank()==6 and [SR[i,i] for i in range(6)]==[1]*6
    cycles_path=write('marked-thirty-tori.json',{'schema':'Theory358MarkedActualBoundaryTori-v1',
       'actual_cycle_formula':'Zj=1; Zi=radius*exp(2pi*i*ti); Zell=eta_sheet*(1+sum Zi^3)^(1/3); zi=Zi/Z0',
       'radius_window':'0<3radius^3<1','coefficient':'Z','orientation':'increasing projective coordinate triple; positive circles',
       'cycles':[{'stratum':list(I),'sheet':k,'native_cells':{str(a):v for a,v in c.items()},
                  'native_top_coordinates':[{'label':label(l),'coefficient':v} for l,v in z.items()]} for (I,k),c,z in zip(keys,cycles,coordinates)],
       'native_label_order':[label(x) for x in labels],'native_coordinate_matrix':mat(M),
       'rank':24,'smith_nonzero_diagonal':[1]*24,'smith_left':mat(U),'smith_right':mat(V),
       'smith_equation_exact':True,'smith_transform_determinants':[int(U.det()),int(V.det())],
       'incidence_pair_order':[list(x) for x in pairs],'incidence_relation_matrix':mat(R),
       'incidence_rank':6,'incidence_smith_nonzero_diagonal':[1]*6,
       'actual_integral_MHS_split':False,'all84_cycles_supplied':False,'C4_added':0,'automatic_promotions':0})
    ring=PolynomialRing(ZZ,'e');e=ring.gen();K=NumberField(e**2-e+1,'eta');eta=K.gen()
    forms=[(I,0) for I in p.TRIPLES if 0 not in I]+[(I,a) for I in p.TRIPLES for a in (1,2)]
    coefficients=[[p.normalized_period(J,a,I,k) for I,k in keys] for J,a in forms]
    B=matrix(K,24,30,lambda i,j:coefficients[i][j][0]+coefficients[i][j][1]*eta)
    assert B.rank()==24
    characters=[]
    for I,a in forms[4:]:
        j,ell=p.stratum_guard(I,0)
        characters.append([(a*(int(r==ell)-int(r==j)))%3 for r in range(1,5)])
    assert len({tuple(c) for c in characters})==20
    period_path=write('actual-period-matrix.json',{'schema':'Theory358ActualTorusPeriodMatrix-v1',
       'normalization':'divide by(2pi*i)^3','eta_minpoly':'eta^2-eta+1','eta_branch':'exp(pi*i/3)',
       'forms':[{'stratum':list(I),'power':a,'formula':'(Zell/Zj)^a wedge dlog(Zi/Zj) increasingI'} for I,a in forms],
       'cycle_order':[{'stratum':list(I),'sheet':k} for I,k in keys],
       'matrix_eta_basis_coefficients':coefficients,'exact_cyclotomic_rank':24,
       'nontrivial_characters':characters,'support_one_character_count':8,
       'support_two_sum_zero_character_count':12,'trivial_logarithmic_rank':4,
       'all84_period_basis':False,'formal_analytic_proof':False,'automatic_promotions':0})
    # Split norms+differences expose3-primary integral choices independently.
    Q=matrix(ZZ,30,30)
    for i in range(10):
        for k in range(3):Q[3*i+k,3*i]=1
        Q[3*i,3*i+1]=-1;Q[3*i+1,3*i+1]=1
        Q[3*i,3*i+2]=-1;Q[3*i+2,3*i+2]=1
    SQ=(M*Q).smith_form()[0]
    split_factors=[int(SQ[i,i]) for i in range(24)]
    split_path=write('integral-splitting-control.json',{'schema':'Theory358TorusNormDifferenceControl-v1',
       'coordinate12_subfamily_split_index':81,'full24_lattice_norm_difference_smith_factors':split_factors,
       'full24_norm_difference_index':int(product_value(split_factors)),
       'integral_character_split':False,'automatic_promotions':0})
    source_readings=[
       {'path':'1005.1733-logical.txt','ranges':[[38,128]],'mechanism':'affine Milnor integralPham module rank16; projective primitive rank10 quotient; X removes four additional divisors'},
       {'path':'1803.08068-logical.txt','ranges':[[409,444],[462,535]],'mechanism':'literal coordinate-zero Pham simplex, positivity/admissibleindex guards, DirichletGamma period and residue normalization'},
       {'path':'Dwork-Loeser2.pdf','pdf_pages_zero_based':[9,10,11],'mechanism':'generic coefficient exponentialmodule/gamma/congruence period-series machinery; notXchainregularization; OCR guard limits exactformula adoption'}]
    for row in source_readings:
        row['physical_pin']=pin(D/row['path'])
        if 'ranges' in row:
            lines=(D/row['path']).read_text().splitlines(keepends=True)
            row['selected_span_sha256']=hashlib.sha256(''.join(''.join(lines[a-1:b]) for a,b in row['ranges']).encode()).hexdigest()
    allchars=[]
    for a in product(range(3),repeat=4):
        if a==(0,0,0,0):continue
        support=sum(bool(v) for v in a);r=support+int(sum(a)%3!=0)
        allchars.append({'character':list(a),'nonzero_four_coordinate':support==4,
            'infinity_resonant':sum(a)%3==0,'predicted_rational_weight':8-r,
            'actual_torus_period_producer':a in map(tuple,characters),
            'generic_Dirichlet_chamber_convergent':support==4,
            'literal_Pham_chain_is_X_chain':False})
    dirichlet=[{'exponents':list(a),'sum_over3':str(sum(map(F,a),F(0))/3),
        'open_chamber_integral':f'-eta^{sum(a)}/27 * product_i Gamma(a_i/3)/Gamma({sum(a)}/3)',
        'monodromy_difference_scalar':f'product_i(1-zeta3^a_i)',
        'actual_closed_X_cycle_supplied':False,'compact_primitive_character':sum(a)%3!=0}
        for a in product((1,2),repeat=4)]
    advisory_path=write('period-source-advisory.json',{'schema':'Theory358PeriodSourceAdvisory-v1',
       'selected_source_readings':source_readings,'all80_nontrivial_characters':allchars,
       'all16_positive_Dirichlet_targets':dirichlet,
       'generic16_compact_count':10,'generic16_infinity_resonant_count':6,
       'coordinate_resonant_nontrivial_count':64,'concrete_topweight_nontrivial_count':20,
       'remaining_actual_lowerweight_cycle_count':60,
       'remaining':{'weight3':10,'weight4':30,'weight5':20},
       'new_source_automatic_promotions':0,'regularized_full84_Pochhammer_claim':False})
    packet_path=write('native-period-input.json',p.fixture())
    result_path=write('native-period-result.json',p.receive_packet(p.fixture()))
    suite=unittest.defaultTestLoader.loadTestsFromName('test_theory358_periods')
    result=unittest.TextTestRunner(verbosity=1).run(suite);assert result.wasSuccessful()
    outputs=[cycles_path,period_path,split_path,advisory_path,packet_path,result_path]
    paths=[D/'boundary-tori-before-constructor.json',ROOT/'campaign-code/theory358/questions/pochhammer-periods-before-source.json',
       D/'current-query-results.json',D/'query_periods.py',D/'actual-boundary-tori-proof.md',Path(__file__).resolve(),
       ROOT/'apoly/theory358_periods.py',ROOT/'tests/test_theory358_periods.py',ROOT/'apoly/theory348_integral.py',
       ROOT/'apoly/theory358_phase.py',ROOT/'apoly/theory357_poly_work2.py',D/'primary-download-pins.json']+outputs
    write('periods-freeze.json',{'schema':'Theory358ActualBoundaryPeriodsFreeze-v1',
       'pins':[pin(x) for x in paths],'baseline':'16952bedd1a1fac8336b15a09edff81786710b05',
       'literal_actual_tori':30,'native_rank':24,'native_smith_unit_factors':24,
       'period_rank':24,'all81_deck_element_checks':2430,'tests_run':result.testsRun,
       'tests_passed':True,'unchanged_full84_parent':True,'integral_MHS_extensions_missing':True,
       'sourcePochhammer_nativecast':False,'automatic_promotions':0})
    print(json.dumps({'tori':30,'native_rank':24,'period_rank':24,'tests':result.testsRun,
       'full_norm_difference_index':int(product_value(split_factors)),
       'freeze':'campaign-code/theory358/periods/periods-freeze.json'}))

def product_value(values):
    value=1
    for x in values:value*=x
    return value

if __name__=='__main__':run()
