"""Full supplied Work2 cochains and literal integral Heisenberg receivers."""
import importlib.util
import json
from fractions import Fraction as Q
from theory257_adjudication import ROOT
import theory359_work2 as work2

DIRECTORY=ROOT/'campaign-code/theory361/work2-frontier'
WORK2_INPUT='ActualChangedWork2Input361'
WORK2_OUTPUT='ActualChangedWork2Construction361'
HEIS_INPUT='ActualIntegralHeisenbergInput361'
HEIS_OUTPUT='ActualIntegralHeisenbergConstruction361'


def load_driver(filename):
    spec=importlib.util.spec_from_file_location('theory361_'+filename[:-3],DIRECTORY/filename)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def work2_fixture(index=0):
    packet=json.loads((DIRECTORY/f'advisory-input-{index}.json').read_text())
    packet.pop('schema')
    packet.update(input_sort=WORK2_INPUT,source_card_cast=False)
    return packet


def canonical(raw):
    if type(raw) is not str or len(raw)>128:
        raise ValueError('literal canonical rational coefficient')
    value=Q(raw)
    if str(value)!=raw or max(abs(value.numerator),value.denominator)>10**15:
        raise ValueError('bounded canonical coefficient')
    return value


def decoded(degree,rows,integral=False):
    size=486 if degree==2 else 324
    if type(rows) is not list or len(rows)>size:
        raise ValueError('full finite native address budget')
    for row in rows:
        if type(row) is not list or len(row)!=2 or type(row[0]) is not int or not 0<=row[0]<size:
            raise ValueError('literal addressed native coefficients')
        canonical(row[1])
    return work2.decode_derived(degree,rows,integral=integral)


def changed_work2(packet):
    if type(packet) is not dict or packet.get('input_sort')!=WORK2_INPUT:
        raise ValueError('actual full cochain receiver required')
    if type(packet.get('automatic_promotions')) is not int or packet['automatic_promotions']!=0 or packet.get('source_card_cast') is not False:
        raise ValueError('strict authority guard')
    family=packet.get('family')
    expected=work2_fixture(5 if family=='balanced-opposite-sign-common-sink' else 0)
    if set(packet)!=set(expected):
        raise ValueError('full supplied f/h0/J0 and phase fields required')
    f=decoded(3,packet['f']);h0=decoded(2,packet['h0']);j0=decoded(3,packet['J0'],True)
    driver=load_driver('work2_exact.py')
    if family=='uniform-unbalanced-and-opposite-sign':
        out=driver.uniform_cone(canonical(packet['A']),canonical(packet['B']),f,h0,j0)
    elif family=='balanced-opposite-sign-common-sink':
        left=decoded(3,packet['left']);right=decoded(3,packet['right'])
        out=driver.mixed_cone(left,right,f,h0,j0)
    else:
        raise ValueError('only reviewed changed phase cones')
    return dict(out,accepted=True,input_sort=WORK2_INPUT,output_sort=WORK2_OUTPUT,
                source_card_cast=False,original_advisory_authority=out['authority'],
                authority='exact full324/486/85 supplied correction plus written globalmodular cone proof; independent root admission required',
                no_period_class_inferred=True,native_benchmark_output=False)


def heis_fixture():
    return dict(input_sort=HEIS_INPUT,automatic_promotions=0,
                group='Heis(Z): xy=yxz, zcentral',coefficients='Z',
                source_series='actual lowercentral H1=G,H2=<z>,Hn=1 for n>=3',
                g=[2,-1,3],h=[-1,2,-4],word=[1,2,-1,-2],
                truncation_weight=4,padic_precision=8,
                native_source='actual F14 firsttwo chords->x,y,remaining12->1',
                prism_map_claim=False,source_card_cast=False)


def heisenberg(packet):
    fixed=heis_fixture()
    if type(packet) is not dict or set(packet)!=set(fixed):
        raise ValueError('literal actual Heisenberg input fields')
    for key in ('input_sort','automatic_promotions','group','coefficients','source_series',
                'native_source','prism_map_claim','source_card_cast'):
        if type(packet[key]) is not type(fixed[key]) or packet[key]!=fixed[key]:
            raise ValueError('actual coefficient/carrier/series/authority guard: '+key)
    elements=[]
    for key in ('g','h'):
        v=packet[key]
        if type(v) is not list or len(v)!=3 or any(type(x) is not int or abs(x)>10**6 for x in v):
            raise ValueError('three bounded actual group matrix coordinates')
        elements.append(tuple(v))
    word=packet['word']
    if type(word) is not list or len(word)>64 or any(type(x) is not int or x not in (-3,-2,-1,1,2,3) for x in word):
        raise ValueError('bounded actual x/y/z group word')
    weight,precision=packet['truncation_weight'],packet['padic_precision']
    if type(weight) is not int or not 2<=weight<=4 or type(precision) is not int or not 1<=precision<=16:
        raise ValueError('finite PBW2..4 and2adic1..16 resources')
    driver=load_driver('heisenberg_probe.py')
    g,h=elements;gh=driver.mul(g,h)
    assert driver.mul(g,driver.inv(g))==(0,0,0)
    generators={1:(1,0,0),2:(0,1,0),3:(0,0,1)}
    endpoint=(0,0,0)
    for symbol in word:
        step=generators[abs(symbol)]
        endpoint=driver.mul(endpoint,step if symbol>0 else driver.inv(step))
    pg=driver.trunc_group({g:1},weight);ph=driver.trunc_group({h:1},weight)
    product=driver.pprod(pg,ph,weight)
    assert product==driver.trunc_group({gh:1},weight)
    modulus=2**precision
    chi=lambda v:pow(3,v[0],modulus)*pow(5,v[1],modulus)%modulus
    assert chi(gh)==chi(g)*chi(h)%modulus
    q=lambda v:v[0]*v[1]+2*v[2]
    defect=q(h)-q(gh)+q(g)
    assert defect==-3*g[0]*h[1]-h[0]*g[1]
    bs=driver.basis(weight)
    ranks=[sum(i+j+2*k==n for i,j,k in bs) for n in range(weight+1)]
    assert ranks==[(n+2)**2//4 for n in range(weight+1)]
    return dict(accepted=True,input_sort=HEIS_INPUT,output_sort=HEIS_OUTPUT,
                automatic_promotions=0,actual_group='integral3x3unipotent Heisenberg',
                g=list(g),h=list(h),actual_product=list(gh),actual_inverse_g=list(driver.inv(g)),
                word=word,actual_word_endpoint=list(endpoint),
                exact_original_commutator_endpoint=[0,0,1],
                old_Z4_commutator_disk_transportable=False,
                original_H_series='G,<z>,1,...',weighted_A='Delta^n for alln',
                integral_PBW_basis=[list(m) for m in bs],truncation_weight=weight,
                input_truncated_PBW=[driver.enc(pg),driver.enc(ph)],
                exact_product_truncated_PBW=driver.enc(product),tested_graded_ranks=ranks,
                all_degree_rank_formula='floor((n+2)^2/4)',
                all_degree_authority='written mutuallyinverse Ore/group ringquotient proof, not boundedtable extrapolation',
                phi2='primitiveZin degree2Z^4; centraltransgression+z, kernelphi2=0',
                coupled_q='a*b+2*c',completed_bar_Stokes_defect=defect,
                horizontal_projection_loses_central_phi2=True,
                actual_point_ring_map=dict(formula='(a,b,c)->3^a5^b inZ2units',
                     finite_modulus=modulus,character_values=[chi(g),chi(h),chi(gh)],
                     filtered_all_degrees='Delta^n→2^nZ2, X^n survives; centralZ dies',
                     delta_or_prism_map=False,higher_chain_map=False),
                native_nilmanifold='Heis(Z)\\Heis(R), literalmappingtorus shear(b,c)->(b,c+b)',
                nilmanifold_pi2=0,integral_homology_ranks=[1,2,2,1],
                authority='exact supplied actual group/PBW/pointmodulus arithmetic; written geometry and all-degreeproofs separate',
                guards=['torsionfreeactual group, not finiteD8rationalaverage',
                        'normalizedbar factor setorientation+',
                        'ordinarydegreezeroNygaard map killscentralproducer',
                        'nilmanifold is separatefrom original basedgraph and its infinitecover'],
                residuals=['fullinfiniteSchreier basis/deckmodule',
                           'higherbar orFrobenius-semilinear prismatic comparison',
                           'originalcompletecubical polynomialreceiver andstandingbuilding maps'],
                native_benchmark_output=False)
