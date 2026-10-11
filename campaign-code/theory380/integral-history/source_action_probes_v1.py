from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,gzip,runpy,hashlib
D=Path(__file__).resolve().parent;M=runpy.run_path(str(D/'cubical_power_homotopy_v1.py'));rows=[]
# Actual source quantitative rounding on all new Work2 vertices; no nativeC4 added.
W=json.load(gzip.open(D/'work2-half-square-v1.json.gz','rt'))
def centered(q):return q-((q+Q(1,2)).numerator//(q+Q(1,2)).denominator)
for region in W['regions']:
 for v in region['vertices']:
  h={i:Q(q)for i,q in v['primitive']};J={i:Q(q)for i,q in v['integral_J']};r={i:Q(q)for i,q in v['residual']};cent={i:centered(q)for i,q in h.items()if centered(q)};integerh=M['add']((h,1),(cent,-1));assert all(q.denominator==1 for q in integerh.values());corr=M['add']((J,1),(M['delta'](integerh,2,0),1));assert all(q.denominator==1 for q in corr.values());error=M['add']((r,1),(M['delta'](cent,2,0),1));norm=max(map(abs,error.values()),default=Q());assert norm<=Q(v['radius'])+3
  rows.append(dict(region=region['name'],a=v['a'],b=v['b'],radius=v['radius'],actual_error_norm=str(norm),bound=str(Q(v['radius'])+3),integer_correction=[[i,str(q)]for i,q in sorted(corr.items())]))
# Literal retained choice obstruction, fresh independent finite arithmetic.
lifts=[h for h in range(9)if 3*h%9==3];retained=[h for h in lifts if h%3==0];assert lifts==[1,4,7]and not retained
# Algebraic character power3 fixes signs but mapsallvertices toonecomponent.
# Original interval endpoints0,e3 become0under3I, so componentresolvedrelative
# pair map requires themergedtargetcomponent rather than same two components.
out=dict(schema='Theory380LiteralSourceLocalProbes-v1',quantitative_integer_correction=dict(rows=rows,count=len(rows),max_phase_radius='1/15',uniform_family_coefficient_bound='46/15',native_C4_added=False),retained_homotopy_lift=dict(ring='Z/9',complex_differential=3,map_scalar=3,all_upper_homotopies=lifts,retained_lower_homotopy=0,compatible_upper_homotopies=retained,upper_map_nullhomotopic=True,chosen_lower_lifts=False),component_pair_control=dict(power=3,source_vertices=[[0,0,0,0],[0,0,0,1]],target_vertices=[[0,0,0,0],[0,0,0,0]],same_two_distinct_component_target=False,ordered_pair_requires_retargeting=True),initialized_tag_to_Henon=dict(actual_real_map='(x,y)->(y,12y²-x)',full_inverse='(u,v)->(12u²-v,u)',original_marker_length_prefix_decoder=None,original_floor_seam_conjugacy=False,source_original_action_completed=False),automatic_promotions=0)
(D/'source-action-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Fresh source reads, immutablemirror. Do not copyorclaim theoldreadasnew.
old=json.load(gzip.open('campaign-code/theory379/integral-history/source-reread-v1.json.gz','rt'));new=[]
for row in old:
 spans=[]
 for s in row['spans']:
  p=Path(s['path']);raw=p.read_bytes();digest=hashlib.sha256(raw).hexdigest();assert digest==s['sha256'];lines=raw.decode().splitlines();spans.append(dict(path=s['path'],bytes=len(raw),sha256=digest,start_line=s['start_line'],end_line=s['end_line'],purpose=s['purpose'],text='\n'.join(lines[s['start_line']-1:s['end_line']])+'\n'))
 new.append(dict(ordinal=row['ordinal'],commitment_id=row['commitment_id'],new_read=True,actual_changed_receiver_inputs=['integral-cubical-power-homotopy','positive-half-square-integer-sector-switch','real-EML-Henon','integral-Heisenberg-contact-parity','integral-exterior-augmentation'],spans=spans))
(D/'source-reread-v1.json.gz').write_bytes(gzip.compress(json.dumps(new,sort_keys=True).encode(),mtime=0));print('source reads',len(new),'quantitative corrections',len(rows))
