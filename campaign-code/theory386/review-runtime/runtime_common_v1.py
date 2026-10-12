"""Independent runtime review helpers; write only inside this review packet."""
from pathlib import Path
import hashlib,json,subprocess,sys,time,os
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
DISPATCHER='apoly/checked_source_service_qualified.py'
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):
  assert pin(p['path'])=={k:p[k] for k in ('path','bytes','sha256')},p
  p=p['path']
 p=Path(p);return json.loads((p if p.is_absolute() else ROOT/p).read_bytes())
def write(p,v):
 p=Path(p);p=p if p.is_absolute() else HERE/p
 assert p.is_relative_to(HERE),p
 b=json.dumps(v,sort_keys=True,indent=2,allow_nan=False).encode()+b'\n'
 assert len(b)<100000000
 if p.exists():assert p.read_bytes()==b,('immutable review artifact',p)
 else:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 return pin(p)
def payload(x):
 if isinstance(x,dict):return {k:payload(v) for k,v in x.items() if k not in ('elapsed_seconds',)}
 if isinstance(x,list):return [payload(v) for v in x]
 return x
def invoke(label,cmd,timeout=350):
 base=HERE/'public-installation'/label;base.parent.mkdir(parents=True,exist_ok=True)
 t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True,timeout=timeout)
 for suffix,data in [('-stdout.txt',p.stdout),('-stderr.txt',p.stderr)]:
  f=Path(str(base)+suffix);assert not f.exists(),f;f.write_text(data)
 process=dict(command=cmd,exit_code=p.returncode,elapsed_seconds=time.monotonic()-t,stdout=pin(str(base)+'-stdout.txt'),stderr=pin(str(base)+'-stderr.txt'))
 pref=write(str(base)+'-process.json',process)
 try:value=json.loads(p.stdout or p.stderr)
 except ValueError:value=None
 return p.returncode,value,pref
GROUPS={
 't386-gamma':('Gamma-CIR-law','Rational Gamma finite product law bounded sampler'),
 't386-cir':('Gamma-CIR-law','CIR independent duration inverse clock Kummer boundary'),
 't386-normalization':('Gamma-CIR-law','Gamma Beta normalization interval rounded arithmetic DAG'),
 't386-angular':('original-RDIC','Actual angular metric expectation Hessian bracket'),
 't386-dirac':('original-RDIC','Dirac full CP aligned partition actual heat displacement'),
 't386-sector':('original-RDIC','Original Psi clock weakstar spectral sector'),
 't386-entropy':('original-RDIC','Diffuse original clock entropy production regularization'),
 't386-graph':('original-RDIC','Original pinching Fourier graph connected matrix corner'),
 't386-contact':('contact-spectral','Contact joint mass asymptotics systole Robin guard'),
 't386-thorin':('original-Thorin','Original noninteger Thorin density Mellin strip'),
 't386-stein':('original-Thorin','Tail adaptive Stein typed local two rule observer'),
 't386-refinement':('original-Thorin','Finite Thorin positive atom refinement Laplace objective'),
 't386-history':('initialized-EML-history','Initialized history product independent CIR Markov kernel'),
 't386-product-law':('initialized-EML-history','Initialized Bernoulli cylinder history product law'),
 't386-tag-inverse':('initialized-EML-history','Tag production retained bit inverse'),
 't386-composition':('cubical-signed-coherence','Integral cubical signed powers composition'),
 't386-sevenary-descent':('cubical-signed-coherence','Integral signed sevenary cubical descent'),
 't386-derived':('integral-derived-coefficients','Derived reduction integral degree one matrix Tor'),
 't386-geometry-marked-derived-ghost-v1':('retained-derived-choice','Marked derived ghost endpoint identity homotopy obstruction'),
 't386-cm11-signed-curve':('CM-geometric-correspondence','Actual signed Abel Jacobi curve integral theta degree projector'),
 't386-cm-witt2':('solid-Witt-comparison','Finite Witt Frobenius Nygaard Galois corrected target')}
