"""Bounded separately callable effective rational cycle checker on actual G×F."""
from sage.all import *
from pathlib import Path
import json,argparse
p=argparse.ArgumentParser();p.add_argument('--request',required=True);a=p.parse_args();r=json.load(open(a.request));reason=None
if r.get('schema')!='Theory424CentralEffectiveRequest-v1' or r.get('receiver')!='actual-central-122-GxF':reason='wrong-schema-or-receiver'
for k in ['a','b']:
 if type(r.get(k)) is not int or not 1<=r[k]<=64:reason='a-b-positive-bounded-integers-required'
if reason is None and r['a']*r['b']<72:reason='negative-fiber-coefficient'
if reason:print(json.dumps(dict(status='REJECT',reason=reason,mathematical_nonexistence=False,automatic_promotions=0)));raise SystemExit(0)
p=json.load(open('campaign-code/theory423/integral-history/central-divisor-v1.json'));M=matrix(ZZ,p['Hom_period_matrix']);J=matrix(ZZ,[[0,1],[-1,0]]);a,b=r['a'],r['b'];Delta=a*b-72;Q=M.augment(b*identity_matrix(ZZ,2));K=block_matrix([[a*J,M.T*J],[J*M,b*J]]);V=block_diagonal_matrix([J,zero_matrix(ZZ,2)]);assert Q.T*J*Q+Delta*V==b*K
S=Q.smith_form()[0];n=prod(abs(x)for x in S.diagonal());print(json.dumps(dict(status='PASS',receiver=r['receiver'],a=a,b=b,cycle='(1/b) q_b^-1(0)+(ab-72)/b V',kernel_components=int(n),kernel_component_multiplicity=1,coefficients=[str(QQ(1)/b),str(QQ(Delta)/b)],marked_form=[list(map(int,z))for z in K],linebundle_equality=False,native_composable=False,automatic_promotions=0)))
