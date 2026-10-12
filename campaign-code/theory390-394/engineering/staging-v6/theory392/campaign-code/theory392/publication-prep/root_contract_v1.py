"""Resolve additional root decisions from explicit exact contract references."""
import re
import publication_io_v1 as io
from publication_io_v1 import read, pin, require

CONTRACT='campaign-code/theory392/root/publication-contract-v1.json'
STEMS={'scoped_math_admission':'scoped-math-admission',
       'reviewed_record_qualifications':'reviewed-record-receiver-qualifications',
       'native_composition_admission':'native-composition-admission',
       'mathematical_adjudication':'mathematical-adjudication',
       'coordinate_specification':'coordinate-specs'}

def contract_input_path(role, contract=None):
    contract=read(CONTRACT) if contract is None else contract
    ref=contract[role]
    require(isinstance(ref,dict) and set(ref)=={'path','bytes','sha256'},'Contract input needs an exact pin: '+role)
    prefix='campaign-code/theory392/root/'+STEMS[role]
    require(re.fullmatch(re.escape(prefix)+r'-v[1-9][0-9]*\.'+('md' if role=='mathematical_adjudication' else 'json'),ref['path']) is not None,'Wrong contract input role: '+role)
    literal=io.ROOT/ref['path']
    require(not literal.is_symlink() and literal.resolve()==literal,'Contract input path must be literal and confined: '+role)
    require(type(ref['bytes'])is int and ref['bytes']>0 and re.fullmatch(r'[0-9a-f]{64}',ref['sha256']) is not None,'Invalid contract input pin: '+role)
    require(pin(ref['path'])==ref,'Changed root contract input: '+role)
    return ref['path']
