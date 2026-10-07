"""Write new runtime scaffolding from explicit root-reviewed interface names.

This utility makes no mathematical decisions, publishes no atlas record and
never activates a dependency digest. It refuses to replace an existing file.
"""
from pathlib import Path
import argparse,json
ROOT=Path(__file__).resolve().parents[2]

def install(path,text):
 p=ROOT/path
 if p.exists():
  if p.read_text()!=text:raise ValueError("refuse changed existing scaffold "+path)
 else:p.write_text(text)

def scaffold(n,ports):
 tag=f"theory{n}"
 src=(ROOT/"apoly/theory349_services.py").read_text().replace("349",str(n))
 src=src.replace("Reviewed integral periods and actual geometric/Ricci receivers.", "Reviewed receiver-local literal ports; authority remains scoped.")
 start=src.index("DEPENDENCY_SHA = '")+len("DEPENDENCY_SHA = '")
 end=src.index("'",start)
 src=src[:start]+"PENDING"+src[end:]
 src=src[:src.index("def integral(packet):")]+"".join(f"def {fam}(packet): return _call('{fam}', packet)\n" for fam,_ in ports)
 install(f"apoly/{tag}_services.py",src)
 interfaces='"""Explicit literal ports retaining inherited forcing guards."""\nfrom autonomous_runtime import declarations, extra_pins, extended_engine\nfrom theory345_interfaces import install_inherited_forcing_guard\n'
 interfaces+=''.join(f"import {tag}_{fam} as {fam}_module\n" for fam,_ in ports)
 interfaces+=f"from {tag}_services import "+', '.join([fam for fam,_ in ports]+['DEPENDENCY_PATH','DEPENDENCY_SHA'])+'\n\nSPECS = (\n'
 interfaces+=''.join(f"    ('{name}', {fam}_module.INPUT_SORT, {fam}_module.OUTPUT_SORT, {fam}),\n" for fam,name in ports)
 interfaces+=f")\nRULES, INTERFACES, RAW_TYPES = declarations({n}, SPECS)\n\ndef pins(): return extra_pins({n}, DEPENDENCY_PATH, DEPENDENCY_SHA)\n\ndef engine(given, *, include_new=True):\n    return install_inherited_forcing_guard(extended_engine({n}, given, pins, include_new))\n"
 install(f"apoly/{tag}_interfaces.py",interfaces)
 backend=(ROOT/'apoly/theory349_live_search_current.py').read_text().replace('349',str(n))
 install(f"apoly/{tag}_live_search_current.py",backend)
 cli=(ROOT/'apoly/theory349_search.py').read_text().replace('349',str(n))
 install(f"apoly/{tag}_search.py",cli)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('theory',type=int);p.add_argument('ports',help='JSON pairs [family,interface]');a=p.parse_args();scaffold(a.theory,json.loads(a.ports))
