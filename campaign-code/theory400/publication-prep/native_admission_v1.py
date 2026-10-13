"""Theory400 supports zero native additions and preserves the pinned router."""
from publication_io_v1 import require

def validate_native(contract):
    counts=contract['new_native_rules'],contract['new_native_interfaces']
    require(all(type(n) is int and n==0 for n in counts),'New native composition requires its own reviewed serializer and runtime admission')
    require('native_composition_admission' not in contract,'Unused native admission cannot imply installation')
    return None

def native_declarations(contract,admission):
    validate_native(contract)
    require(admission is None,'Unexpected native admission')
    return [],[]

def install_configuration(cfg,contract,admission,capture):
    validate_native(contract)
    require(admission is None,'Unexpected native admission')
    require(cfg['entrypoint']==capture['current_entrypoint'],'Inherited entrypoint changed')
    require(cfg.get('native_composition_extension',{})==capture['native_composition_extension'],'Inherited native extension changed')
    return cfg
