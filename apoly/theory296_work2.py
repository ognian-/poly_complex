"""Exact integral-target torsion calculation; native comparison remains a hole."""
from fractions import Fraction as Q
from theory257_adjudication import install,json_data

def run():
    rows=[]
    for k in range(-8,9):
        eta=Q(1,2)+k;c=-2*eta
        assert c.denominator==1
        value=c*eta
        residue=value%1
        assert residue==Q(1,2) and (2*value).denominator==1
        rows.append({'branch':k,'eta':str(eta),'c':str(c),'target_residue':str(residue)})
    out={'schema':'Theory296IntegralRegulatorTarget-v1','branches':rows,
      'target_model_exact_order':2,'native_T_order_proved':False,
      'missing_input':'integral chain-product comparison or normalized perturbed regulator evaluation',
      'automatic_promotions':0}
    install('theory296-work2.json',json_data(out));return out
if __name__=='__main__':print(run())
