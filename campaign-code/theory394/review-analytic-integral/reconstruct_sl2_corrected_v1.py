from pathlib import Path
s=Path('campaign-code/theory394/integral-history/sl2_actual_module_v1.py').read_text()
s=s.replace("D=Path(__file__).parent", "D=Path('campaign-code/theory394/review-analytic-integral')")
s=s.replace("R[g]=J.inverse().transpose()", "R[g]=matrix(ZZ,J.inverse().transpose())")
s=s.replace("Z=d1.transpose().right_kernel_matrix()", "assert d1.base_ring() is ZZ;Z=d1.transpose().right_kernel_matrix()")
s=s.replace("'sl2-actual-module-v1.json'", "'sl2-corrected-independent-v1.json'")
exec(compile(s,'primary-sl2-integral-base-corrected','exec'))
