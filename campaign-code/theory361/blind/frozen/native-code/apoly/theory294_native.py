"""One-pass inherited contracts, with bounded inverse/period/fold/fifth services.

Declarations are collected without constructing and discarding 18 engines.
No verdict, registry or source hash is cached across instances.
"""
import importlib
import ast
import re
from hashlib import sha256
from dataclasses import replace
import sympy as s
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory267_search import prev as p266, RAW as RAW267, RULES as R267, INTERFACES as I267, safe_transfer
import theory268_search, theory269_search, theory270_search
import theory277_native, theory278_native, theory279_native, theory280_native
import theory281_native, theory282_native, theory283_native, theory284_native
import theory285_native, theory286_native, theory287_native, theory288_native
import theory289_native, theory290_native, theory291_native, theory292_native, theory293_native
from theory293_native import pins as parent_pins, wrap
from theory294_mellin import period_service, product_heat as product_heat_raw
from theory294_hodge import calibrated_class_inverse
from theory294_circulation import fold_spectral, _serial
from theory294_coherence import service as comparison_five_raw
from theory290_coherence import rational
from theory257_adjudication import ROOT, file_sha


def bounded_rational(value):
    if type(value)is int:
        if abs(value)>1000000:raise ValueError('integer input magnitude bound10^6')
    elif type(value)is str:
        if len(value)>24 or re.fullmatch(r'[+-]?[0-9]+(?:/[0-9]+)?',value) is None:
            raise ValueError('bounded literal rational syntax; no exponents or expressions')
    else:raise ValueError('exact integer or rational string required')
    return rational(value)


def comparison_five(value):
    if type(value)is not dict or type(value.get('inputs'))is not list or len(value['inputs'])>5:
        raise ValueError('bounded arity input required')
    for row in value['inputs']:
        if type(row)is not dict or type(row.get('values'))is not list or len(row['values'])>6:
            raise ValueError('bounded simplex cochain values required')
        for x in row['values']:bounded_rational(x)
    return comparison_five_raw(value)


def product_heat(value):
    if type(value)is not dict:raise ValueError('Gamma-product packet required')
    for key in ('shape_a','shape_b','power_a','power_b'):
        bounded_rational(value.get(key))
    return product_heat_raw(value)


def inverse_cycle(value):
    if type(value)is not dict or set(value)!={'carrier','coefficient','calibration','rows'}:
        raise ValueError('named calibrated 24-row input required')
    if (value['carrier'],value['coefficient'],value['calibration']) != (
        'Fermat-octic-T0-e-Hodge4','Q','Theory293-actual-Betti-residue-comparison'):
        raise ValueError('actual named special-fibre comparison required')
    rows=value['rows']
    if type(rows)is not list or len(rows)!=24:raise ValueError('24 literal rows')
    # Each row is a^2 times a degree<4 rational polynomial in zeta8.
    # This avoids eval/sympify of untrusted mathematical strings.
    from theory293_hodge import a, ZETA
    column=[]
    for row in rows:
        if type(row)is not list or len(row)!=4:raise ValueError('four cyclotomic rational coefficients per row')
        cs=[bounded_rational(x) for x in row]
        if any(abs(x.numerator)>1000000 or x.denominator>1000000 for x in cs):raise ValueError('coefficient bound10^6')
        column.append(a*a*sum(s.Rational(x)*ZETA**j for j,x in enumerate(cs)))
    answer=calibrated_class_inverse(column,comparison_reference=value['calibration'])
    return _serial({'schema':'Theory294CalibratedCycleInverse-v1','input':value,**answer,
        'arbitrary_external_column_calibration_verified':False,'automatic_promotions':0})


def spectral_fold(value):
    if type(value)is not dict or set(value)!={'operator','inclusion','receiver','coefficient'}:
        raise ValueError('explicit rational selfadjoint operator and isometric inclusion required')
    if value['coefficient']!='Q':raise ValueError('exact rational matrices required')
    def matrix(rows):
        if type(rows)is not list or not 1<=len(rows)<=8 or any(type(r)is not list for r in rows):raise ValueError('matrix row bound8')
        if not 1<=len(rows[0])<=8 or any(len(r)!=len(rows[0]) for r in rows):raise ValueError('rectangular matrix required')
        xs=[[bounded_rational(x) for x in r] for r in rows]
        if any(abs(x.numerator)>1000 or x.denominator>1000 for r in xs for x in r):raise ValueError('matrix rational bound1000')
        return s.Matrix(xs)
    answer=fold_spectral(matrix(value['operator']),matrix(value['inclusion']),matrix(value['receiver']))
    return _serial({'schema':'Theory294SpectralFold-v1',**answer,
       'native_filler_inferred':False,'integral_lattice_preserved_inferred':False,'automatic_promotions':0})


RULES=(
 Rule('calibrated-cycle-inverse-exact',('CalibratedCycleInverseInput',),'CalibratedCycleInverseCertificate',wrap(inverse_cycle),'T294-calibrated-inverse-v1'),
 Rule('octic-projective-period-exact',('OcticProjectivePeriodInput',),'OcticProjectivePeriodCertificate',wrap(period_service),'T294-projective-period-v1'),
 Rule('spectral-fold-leakage-exact',('SpectralFoldLeakageInput',),'SpectralFoldLeakageCertificate',wrap(spectral_fold),'T294-spectral-fold-v1'),
 Rule('cochain-comparison-five-exact',('CochainComparisonFiveInput',),'CochainComparisonFiveCertificate',wrap(comparison_five),'T294-comparison-five-v1'),
 Rule('gamma-product-heat-exact',('GammaProductHeatInput',),'GammaProductHeatCertificate',wrap(product_heat),'T294-Gamma-product-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)


def inherited_declarations():
    corrected=tuple(replace(r,fn=safe_transfer,contract_id='T267-canonical-retraction-metadata-v1')
        if r.name=='transfer-coinvariant-detector' else r for r in p266.RULES)
    rules=list(p266.R261+p266.R262+p266.R263+p266.R264+p266.R265+corrected+R267)
    interfaces=list(p266.I261+p266.I262+p266.I263+p266.I264+p266.I265+p266.INTERFACES+I267)
    raw=set(p266.T261+p266.T262+p266.T263+p266.T264+p266.T265+p266.RAW+RAW267)
    for name in ['theory268_search','theory269_search','theory270_search']+['theory%d_native'%n for n in range(277,294)]:
        module=importlib.import_module(name)
        rs=getattr(module,'RULES',(module.RULE,) if hasattr(module,'RULE') else ())
        ins=getattr(module,'INTERFACES',(module.INTERFACE,) if hasattr(module,'INTERFACE') else ())
        rules.extend(rs);interfaces.extend(ins)
        raw.update(getattr(module,'RAW',{r.inputs[0] for r in rs}))
    return tuple(rules),tuple(interfaces),raw


def dependency_pins(starts):
    """Conservative local Python import closure, including package imports.

    Unlike the inherited scanner, recognize apoly.foo and from apoly import foo.
    Hash every visited file on each invocation; no persistent trust cache.
    """
    pending=[ROOT/p for p in starts];seen={}
    while pending:
        path=pending.pop()
        if path in seen:continue
        raw=path.read_bytes();seen[path]=sha256(raw).hexdigest()
        for node in ast.walk(ast.parse(raw)):
            names=[]
            if isinstance(node,ast.Import):names=[a.name for a in node.names]
            elif isinstance(node,ast.ImportFrom):
                if node.module=='apoly':names=['apoly.'+a.name for a in node.names]
                elif node.module:names=[node.module]
            for name in names:
                pieces=name.split('.')
                stem=pieces[1] if pieces[0]=='apoly' and len(pieces)>1 else pieces[0]
                local=ROOT/'apoly'/(stem+'.py')
                if local.is_file():pending.append(local)
    return {str(p.relative_to(ROOT)):h for p,h in seen.items()}


def pins():
    # Inherited scanner is invoked once, not once for each discarded engine.
    result={**parent_pins(),**dependency_pins(['apoly/theory294_native.py','apoly/theory294_live_search_current.py'])}
    for slug in ['native','hodge','circulation','mellin','coherence']:
        path='apoly/theory294_'+slug+'.py';result[path]=file_sha(ROOT/path)
    for slug in ['hodge','circulation','mellin','coherence']:
        path='theory294-'+slug+'.md';result[path]=file_sha(ROOT/path)
    return result


def engine(given, *, include_new=True):
    rules,interfaces,raw=inherited_declarations()
    added=RULES if include_new else ()
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw|{r.inputs[0] for r in added}),
       extra_rules=rules+added,extra_interfaces=interfaces+(INTERFACES if include_new else ()),pins=pins())
