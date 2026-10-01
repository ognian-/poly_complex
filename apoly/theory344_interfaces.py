"""Explicit current signed, module, actual metric and finite Hodge ports."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory344_services import overlap,uniform,pole,cross,DEPENDENCY_PATH,DEPENDENCY_SHA
from dataclasses import replace
from theory295_native import wrap
from theory344_inherited_guard import forcing
SPECS=(
    ('signed-native-attachment','Theory344SignedNativeAttachmentInput-v1','Theory344SignedNativeAttachment',overlap),
    ('noninvertible-module-diagram','NoninvertibleModuleDiagramInput','NativeNoninvertibleModuleDiagram',uniform),
    ('actual-metric-current-heat','ActualMetricHeatTransportInput','NativeMetricCurrentAndSchurTransport',pole),
    ('filled-finite-Hodge-diagnostic','ActualFiniteCongruenceHodgeInput','NativeFiniteHodgeAndFoldDiagnostic',cross),
)
RULES,INTERFACES,RAW_TYPES=declarations(344,SPECS)
def pins():return extra_pins(344,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):
    result=extended_engine(344,given,pins,include_new)
    name='forcing-covariance'
    result._rules[name]=replace(result._rules[name],fn=wrap(forcing),contract_id='T344-inherited4D-chart-boundary-v1')
    result._rules_digest=result._contract_digest()
    result._verify()
    return result
