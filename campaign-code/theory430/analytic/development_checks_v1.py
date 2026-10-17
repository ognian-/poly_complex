from pathlib import Path
import subprocess,concurrent.futures,json
D=Path(__file__).parent
codes={'entropy':'entropy_boundary_v1.py','af':'cable_core_v1.py','pd':'witt_transport_v1.py','bits':'gamma_bits_v1.py','npt':'npt_product_v1.py','physical':'physical_stationary_guard_v1.py','cm':'cm_period_v1.py'}
def go(k):
 cmd=(['python3','-B']if k in['pd','physical']else['bash','campaign-code/theory361/run-python.sh'])+[str(D/codes[k]),str(D/(k+'-original-request-v1.json'))];p=subprocess.run(cmd,capture_output=True,text=True);(D/(k+'-output-v1.json')).write_text(p.stdout);(D/(k+'-stderr-v1.txt')).write_text(p.stderr);return dict(k=k,rc=p.returncode,out=p.stdout[:150],error=p.stderr[-1500:])
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 for x in ex.map(go,codes):print(json.dumps(x),flush=True)
