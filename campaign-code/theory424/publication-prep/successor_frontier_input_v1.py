"""Resolve the exact root-admitted current successor frontier without version guessing."""
import re
from publication_io_v1 import read,pin,require
CONTRACT='campaign-code/theory424/root/publication-contract-v1.json'
def successor_frontier_path():
 contract=read(CONTRACT);require(contract['root_adjudicated']is True and contract['automatic_promotions']==0,'Root publication contract required')
 dref=contract['root_publication_decisions'];require(pin(dref['path'])==dref,'Root decisions changed')
 decision=read(dref['path']);require(decision['root_adjudicated']is True and decision['adjudicated_by']=='root'and decision['automatic_promotions']==0,'Exact root decision authority')
 ref=decision['successor_primary_frontier'];require(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact successor frontier pin required')
 require(re.fullmatch(r'campaign-code/theory424/root/successor-primary-frontier-v[1-9][0-9]*\.txt',ref['path'])is not None,'Wrong successor frontier role/version')
 require(pin(ref['path'])==ref,'Successor frontier changed')
 return ref['path']
