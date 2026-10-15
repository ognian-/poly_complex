from pathlib import Path
def evaluate(req):
 return dict(schema='FixtureOutput',status='PASS',value=Path('value.txt').read_text(),automatic_promotions=0)
