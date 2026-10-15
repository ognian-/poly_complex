from pathlib import Path
p=Path(__file__).with_name('reconstruct_v1.py')
s=p.read_text()
prefix=s[:s.index('# The integral lattice')]
prefix=prefix.replace('results={}',"results=json.load(open(OUT/'reconstruction-output-v1.json'))")
exec(compile(prefix+s[s.index('# Projective representatives'):],str(p),'exec'))
