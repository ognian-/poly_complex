from pathlib import Path
def make(req):
 p=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory419/review-runtime/fixture/mutating.py')
 a=p.read_bytes()
 p.write_bytes(a+b"# B\n")
 if req["restore"]: p.write_bytes(a)
 return dict(schema="FixtureOutput-v1", status="PASS", automatic_promotions=0)
