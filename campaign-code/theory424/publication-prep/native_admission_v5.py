"""Theory424 zero-addition publication adapter retaining all admitted components.

The exact 417 validator remains immutable. A current checked service never
becomes a native rule; new native declarations require a different reviewed
adapter and explicit root admission.
"""
from copy import deepcopy
import native_admission_history_417_v1 as historical
from native_admission_history_417_v1 import exact
from publication_io_v1 import read,pin,require
INHERITED_KEYS=historical.INHERITED_KEYS+(historical.CONFIG_KEY,)
ENTRYPOINT=historical.ENTRYPOINT
POLICY=historical.POLICY

def validate_native(contract,read_fn=read,pin_fn=pin):
    counts=contract['new_native_rules'],contract['new_native_interfaces']
    require(all(type(n)is int for n in counts) and counts==(0,0),'PENDING424 if native additions are requested: this retained adapter admits zero only')
    require('native_composition_admission' not in contract,'Zero additions cannot carry a new native admission')
    return None

def native_counts_from_config(cfg,read_fn=read,pin_fn=pin):
    return historical.native_counts_from_config(cfg,read_fn,pin_fn)

def native_declarations(contract,admission):
    validate_native(contract);require(admission is None,'No current native admission in the retained zero-addition adapter');return [],[]

def installed_configuration_counts(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
    validate_native(contract,read_fn,pin_fn);require(admission is None,'No current native admission in the retained zero-addition adapter')
    for key in INHERITED_KEYS:
        require(cfg.get(key)==capture['native_extensions'].get(key),'Inherited native component changed: '+key)
    require(cfg['entrypoint']==capture['current_entrypoint']==ENTRYPOINT,'Inherited native route changed')
    result=native_counts_from_config(cfg,read_fn,pin_fn)
    for key in ('native_rules','native_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union'):
        require(result[key]==capture[key],'Zero-addition native count changed: '+key)
    return result

def install_configuration(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
    installed_configuration_counts(cfg,contract,admission,capture,read_fn,pin_fn)
    return cfg
