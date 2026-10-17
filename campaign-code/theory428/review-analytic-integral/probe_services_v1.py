"""Fresh changed-input CLI probes. Output stays in the review directory."""
from pathlib import Path
import json,subprocess,time
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
rows=[]
analytic=[('noncentral_entropy_v1.py','noncentral-entropy-request-v1.json',{'head_pair':[1,43],'level':3,'epsilon':'2/5','time':'1/7'}),('octic_quotient_haar_v1.py','octic-quotient-haar-request-v1.json',{'sector':2,'t':'3/7','level':3}),('selected_fractional_v1.py','selected-fractional-request-v1.json',{'alpha':'3','selection_shape':'3/5','cutoff':24,'s':'5/4','difference_step':'1/32'}),('cartier_transition_v1.py','cartier-transition-request-v1.json',{'target_thickness':30,'scaling_index':5}),('cable_cone_v1.py','cable-cone-request-v1.json',{'vertex':73,'scalar_shift':'-19/7'}),('reciprocal_bits_v1.py','reciprocal-bits-request-v1.json',{'alpha':'5/3','selection_shape':'4/5','attempt':13,'tape':'0111010010110100101011101001011010010110101011010010110110100101101010010110101011010100101101010010'})]
jobs=[]
for code,request,change in analytic:
    z=json.loads((ROOT/'campaign-code/theory428/analytic'/request).read_text());z.update(change);jobs.append(('analytic',code,z,'PASS'))
jobs.extend([
('integral-history','affine_q8_service_v1.py',{'schema':'Theory428AffineQ8Request-v1','receiver':'original-U-affine-Q8-full84','word':[3,5,2,7,1],'homology84':[int(i%11)-5 for i in range(84)],'claim':'declared-affine-action'},'PASS'),
('integral-history','moving_profile_service_v1.py',{'schema':'Theory428MovingProfileRequest-v1','receiver':'original81-label-moving-profile','left':[3,4,17,29,48],'claim':'retained-maximal-coupling'},'PASS'),
('integral-history','metric_minor_v1.py',{'schema':'Theory428MetricMinorRequest-v1','receiver':'actual-Work2-new-phase-Jacobian','weights':[7,11],'claim':'guarded-Schur-lower-bound'},'PASS'),
('integral-history','cable_energy_service_v1.py',{'schema':'Theory428EnergyCableRequest-v1','receiver':'original324-cochain-energy-adapted-Hplus','cochain':[[7,-3],[164,5],[323,-7]],'claim':'readout-preserving-trial'},'PASS')])
for fam,code,z,expect in jobs:
    name=code.removesuffix('.py');req=OUT/(name+'-changed-request-v1.json');req.write_text(json.dumps(z,indent=2)+'\n');start=time.monotonic()
    cmd=['bash','campaign-code/theory361/run-python.sh',str(ROOT/'campaign-code/theory428'/fam/code),str(req)]
    p=subprocess.run(cmd,capture_output=True,text=True);(OUT/(name+'-changed-stdout-v1.json')).write_text(p.stdout);(OUT/(name+'-changed-stderr-v1.txt')).write_text(p.stderr)
    result=json.loads(p.stdout);assert p.returncode==0 and result['status']==expect,(code,p.returncode,result)
    rows.append({'code':code,'request':str(req.relative_to(ROOT)),'status':result['status'],'elapsed_seconds':time.monotonic()-start});print('PASS changed CLI',code,flush=True)
    # A changed variance/claim must be rejected, even though all coefficients
    # remain valid. This is one fresh hostile control for every public service.
    hostile=dict(z);hostile['receiver']='unmarked-receiver-with-forgotten-variance';hr=OUT/(name+'-hostile-request-v1.json');hr.write_text(json.dumps(hostile,indent=2)+'\n')
    p=subprocess.run(cmd[:-1]+[str(hr)],capture_output=True,text=True);(OUT/(name+'-hostile-stdout-v1.json')).write_text(p.stdout);(OUT/(name+'-hostile-stderr-v1.txt')).write_text(p.stderr)
    result=json.loads(p.stdout);assert result['status']in ['REFUSED','REJECT'];rows.append({'code':code,'request':str(hr.relative_to(ROOT)),'status':result['status'],'hostile':'receiver variance erased'})
(OUT/'changed-services-output-v1.json').write_text(json.dumps({'schema':'Theory428IndependentChangedServices-v1','status':'PASS','calls':len(rows),'rows':rows,'automatic_promotions':0},indent=2)+'\n')
