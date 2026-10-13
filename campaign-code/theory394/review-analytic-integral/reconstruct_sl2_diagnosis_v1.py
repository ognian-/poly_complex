from pathlib import Path
s=Path('campaign-code/theory394/integral-history/sl2_actual_module_v1.py').read_text()
s=s.replace("D=Path(__file__).parent", "D=Path('campaign-code/theory394/review-analytic-integral')")
s=s.replace("Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();Q=", "Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();assert Z*d1==0, ('immediatekernel',len(rels));Q=")
s=s.replace("S,U,V=Q.smith_form();h0=d1.transpose().smith_form()[0]", "S,U,V=Q.smith_form();assert Z*d1==0, 'postQSmith';h0=d1.transpose().smith_form()[0];assert Z*d1==0, 'postH0Smith'")
s=s.replace("H=matrix(ZZ,[g['Z'].row_module().coordinate_vector","assert g['Z']*g['d1']==0, 'beforeH';H=matrix(ZZ,[g['Z'].row_module().coordinate_vector")
s=s.replace("smith_map=g['U']","assert g['Z']*g['d1']==0, 'afterH';smith_map=g['U']")
s=s.replace("enc=lambda M:","assert g['Z']*g['d1']==0, 'beforeenc';enc=lambda M:")
exec(compile(s,'primary-sl2-instrumented','exec'))
