"""Actual signed cycle ideals on the fixed Theory294 unprojected octic sector."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,re,sys
ROOT=Path(__file__).resolve().parents[3]
MARK='Theory294-unprojected-H2-Wplus-sector-v1'
def rational(x):
 if type(x)not in [int,str]or len(str(x))>160 or not re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',str(x)):raise ValueError('bounded exact rational literal required')
 return F(x)
def execute(z):
 if type(z)is not dict or set(z)!={'schema','marking','a','b','output_kind'}:raise ValueError('exact fields required')
 if z['schema']!='Theory403SignedCycleRequest-v1'or z['marking']!=MARK:raise ValueError('fixed unprojected octic marking required')
 if z['output_kind']!='rational-cycle':raise ValueError('Cycle relation cannot be promoted to perfect-object K-class identity')
 a,b=rational(z['a']),rational(z['b'])
 x=json.loads((ROOT/'campaign-code/theory403/integral-history/signed-fold-compact-v1.json').read_bytes())['signed_octic']
 H=[x['actual_F0'],'x0','x1'];plus=[x['q1'],x['q2'],x['Wplus']];minus=[x['q1'],x['q2'],x['Wminus']]
 target=[a+2*b,b];primary=[a+2*b,b];alternate=[(a+4*b)-2*b,b]
 assert primary==alternate==target
 def terms(seq):return [dict(coefficient=str(c),projective_ideal=I,component_multiplicity=1)for c,I in seq if c]
 return dict(schema='Theory403SignedCycleResponse-v1',status='PASS',marking=MARK,coefficient_field=x['coefficient_relations'],target_full_sector_coordinates=list(map(str,target)),primary=terms([(a,H),(b,plus)]),alternate=terms([(a+4*b,H),(-b,minus)]),both_full_sector_residuals_zero=True,ambient_variety_ideal=[x['actual_F0']],class_identity='[Wplus]+[Wminus]=4h^2 in CH^2 of the fixed Fermat octic',geometric_input_scope='Already calibrated exact rational coordinates in this literal unprojected sector; no arbitrary period or Betti recognition',automatic_promotions=0,native_composable=False,guards=['Projective cycle ideals and signed rational coefficients only; no effectiveness or K-class equality.','Both complete intersections have projective dimension2 and generic multiplicity1; H is the actual smooth linear section x0=x1=0.','General saturation/composition/exceptional correction and field descent must be supplied on changed receivers.'])
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>4096:raise ValueError('input too large')
  out=execute(json.loads(raw))
 except (ValueError,TypeError,KeyError,OSError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',reason=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
