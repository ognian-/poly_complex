from general_selected_mellin_v1 import *
rows=[]
for u,a,b,im in [('6','3/2','1/2','0'),('8','5/4','3/2','0'),('6','3/2','1/2','1/3'),('8','7/3','3/4','-1/2')]:
 req=dict(schema='Theory419GeneralSelectedMellinRequest-v1',receiver='original-k1-r2-clock',u=u,a=a,offset_real=b,offset_imag=im,absolute_error='1/10000')
 (D/f'mellin-request-{len(rows)+1}-v1.json').write_text(json.dumps(req,indent=2)+'\n')
 z=evaluate(req);rows.append(z);print(z['value'],flush=True)
base=rows[0]['request'];bad=[]
for patch in [{'a':'0'},{'u':'1'},{'offset_real':'0'},{'offset_imag':'3'},{'receiver':'declared-other-clock'},{'a':'1.5'},{'absolute_error':'1/1000000'}]:
 try:evaluate(dict(base,**patch));raise AssertionError('hostile accepted')
 except ValueError as e:bad.append(dict(patch=patch,reason=str(e)))
assert not kernel_high(C(R(QQ(0),QQ(1))),C(QQ(3)/2),C(QQ(1)/2),True).real().is_finite()
assert kernel_high(C(2),C(QQ(3)/2),C(QQ(1)/2),True).real().is_finite()
(D/'general-selected-mellin-output-v1.json').write_text(json.dumps(dict(schema='Theory419GeneralSelectedMellinValidation-v1',status='PASS',cases=rows,hostiles=bad,analytic_crossing_ball_rejected=True,valid_holomorphic_ball_accepted=True,automatic_promotions=0),indent=2)+'\n')
