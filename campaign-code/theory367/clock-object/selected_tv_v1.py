#!/usr/bin/env python3
"""Finite TV upper bound for unchanged a=1 selected clock; no sampler."""
from pathlib import Path
import importlib.util, json
from sage.all import QQ
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('clock_cut',HERE/'certified_cut_v1.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
epsilon=QQ(1)/64;R=QQ(256)
left,lr=m.clock(1,epsilon,bmin=QQ(1)/2**32,bmax=128,tolerance=QQ(1)/10**12)
right,rr=m.clock(1,R,bmin=QQ(1)/2**32,bmax=12,tolerance=QQ(1)/10**12)
psi,pr=m.psi(1)
A=1-(-psi).exp()
w=1-(-m.RF(epsilon)).exp()
bound=(w*left['cdf']+right['survival'])/A
assert 0<bound.upper()<1
out={'schema':'Theory367SelectedTVFiniteCertificate-v1','u':'1','selection_a':'1',
 'epsilon':str(epsilon),'R':str(R),'selected_normalizer':m.enclosure(A),
 'omitted_selected_mass_upper':str(bound.upper().exact_rational()),
 'display_upper':str(bound.upper()),'tv_convention':'sup_events |P-Q|',
 'comparison':'selected original law versus its exact conditional restriction to [epsilon,R]',
 'left_clock':lr,'right_clock':rr,'Psi':pr,'random_sampler':False,
 'finite_law_substitution':False,'automatic_promotions':0}
(HERE/'selected-TV-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS selected original-law TV bound',bound.upper())
