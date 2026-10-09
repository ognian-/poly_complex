"""Ten native supplied constructors and two genuinely composed interfaces."""
import theory314_interfaces as old
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory315_services import hodge,geometry,hom,transfer,metric_family,metric_minimum,rdic,rdic_residual,filtered,finite

SPECS=(
 ('supplied-isogeny-cycle','SuppliedIsogenyCycleInput','NativeCertificateParametricNonTateCycleRecipe',hodge),
 ('coherent-relative-thom','NativeRelativeChainInput','NativeCoherentRelativeThomComplex',geometry),
 ('varying-linear-Hom','VaryingLinearHomInput','NativeVaryingLinearHomAnalysis',hom),
 ('filtered-path-operation','FilteredPathInput','NativeFilteredPathOperation',transfer),
 ('primitive-integral-family','PrimitiveIntegralPortInput','NativePrimitiveIntegralFamily',metric_family),
 ('primitive-integral-minimum','NativePrimitiveIntegralFamily','NativePrimitiveIntegralMinimum',metric_minimum),
 ('octonionic-trace-module','OctonionicTraceInput','NativeOctonionicTraceModule',rdic),
 ('octonionic-multiplication-residual','NativeOctonionicTraceModule','NativeOctonionicMultiplicationResidual',rdic_residual),
 ('Grushin-spectral-mode','GrushinSpectralInput','NativeGrushinSpectralMode',filtered),
 ('bounded-isogeny-completeness','BoundedIsogenySystemInput','NativeBoundedIsogenyCompleteness',finite))
RULES=tuple(Rule(n,(ins,),out,wrap(fn),'T315-'+n+'-v1') for n,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)+(
 InterfaceSpec('primitive-port-to-minimum',('PrimitiveIntegralPortInput',),'NativePrimitiveIntegralMinimum',
  (step('primitive-integral-minimum',step('primitive-integral-family',slot(0))),)),
 InterfaceSpec('octonionic-trace-to-residual',('OctonionicTraceInput',),'NativeOctonionicMultiplicationResidual',
  (step('octonionic-multiplication-residual',step('octonionic-trace-module',slot(0))),)))

def pins():
    return {**old.pins(),**dependency_pins(['apoly/theory315_services.py','apoly/theory315_interfaces.py']),
      'theory315-runtime-dependencies.json':file_sha(ROOT/'theory315-runtime-dependencies.json')}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES
        raw|={s for _,s,_,_ in SPECS if s not in ('NativePrimitiveIntegralFamily','NativeOctonionicTraceModule')}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())
