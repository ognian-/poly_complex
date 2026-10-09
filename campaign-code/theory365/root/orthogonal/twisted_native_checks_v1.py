from pathlib import Path
import importlib.util,json
R=Path.cwd();O=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('native_exterior',R/'campaign-code/theory365/higher-history/original_cubical_exterior_v1.py')
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)
def plus(a,b):return C.N.add((a,1),(b,1))
chi=C.xi((0,))
def D(d,a):
 if d==3:return {}
 return plus(C.cubical_delta(d,a),C.cup(1,chi,d,a))
assert not C.cubical_delta(1,chi)
assert not C.cup(1,chi,1,chi)
assert D(0,C.xi(()))==chi
checks=[]
for I in [(),(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]:
 a=C.xi(I);d=len(I)
 assert not D(d+1,D(d,a)) if d<3 else not D(d,a)
 # Integral contraction e0: the chosen increasing basis has e0 first.
 h=lambda J:{} if 0 not in J else C.xi(tuple(x for x in J if x!=0))
 hd={} if 0 in I or d==3 else h(tuple(sorted((0,)+I)))
 dh={} if 0 not in I else D(d-1,h(I))
 assert plus(hd,dh)==a
 checks.append(dict(axes=I,contracted=True))
for d in range(3):
 for address in [0,1,C.N.CELL_COUNTS[d]-1]:
  assert not D(d+1,D(d,{address:1}))
counts=[C.N.CELL_COUNTS[d]for d in range(4)]
assert counts==[81,324,486,324]
assert sum((-1)**d*n for d,n in enumerate(counts))==-81
t=O/'twisted-native-receipt-v1.json';assert not t.exists()
t.write_text(json.dumps(dict(schema='Theory365OriginalTwistedNativeExterior-v1',status='PASS',coordinate_contraction=checks,changed_supported_cochain_checks=9,native_cell_counts=counts,full_Euler_characteristic=-81,unit_is_cocycle=False,full_acyclicity_claimed=False,building_map_supplied=False,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
print('PASS actual nativeSerrecup twist,8integral contraction,9changedD²checks;fullacycliccastrejected')
