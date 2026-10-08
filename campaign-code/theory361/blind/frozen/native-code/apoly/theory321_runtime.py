"""Versioned capacity adapter, preserving all frozen Theory317 declarations."""
from copy import deepcopy
from dataclasses import replace
import theory317_runtime as parent
from theory261_search import ObjectRegistry
from theory321_search_capacity import SearchEngine
from theory257_adjudication import ROOT,file_sha

def engine(given,*,extra_rules=(),extra_interfaces=(),extra_raw_types=(),extra_pins=None):
 rules,interfaces,raw=parent.declarations()
 parent._check_declarations(rules,interfaces,raw,parent._baseline())
 pins=parent.pins()
 for path in ('apoly/theory321_runtime.py','apoly/theory321_search_capacity.py'):
  pins[path]=file_sha(ROOT/path)
 for path,expected in (extra_pins or {}).items():
  if path in pins and pins[path]!=expected:raise ValueError('extension conflicts with inherited source pin: '+path)
  pins[path]=expected
 return SearchEngine(ObjectRegistry(given,extra_raw_types=raw|frozenset(extra_raw_types)),
  extra_rules=rules+tuple(replace(rule) for rule in extra_rules),
  extra_interfaces=interfaces+tuple(deepcopy(spec) for spec in extra_interfaces),pins=pins)
