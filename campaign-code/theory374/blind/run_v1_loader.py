"""Load the preserved hyphenated v1 runner without editing its executed bytes."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location("theory374_blind_v1", Path(__file__).with_name("run-v1.py"))
module = module_from_spec(spec)
spec.loader.exec_module(module)
ROOT, OUT = module.ROOT, module.OUT
reference, run, write = module.reference, module.run, module.write
