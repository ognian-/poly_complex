"""Read-only independent reviewer checks for Theory290 multiwall Mellin."""
from math import factorial
import sympy as s
from theory290_mellin import wall_polynomial,multiwall,ELL


def audit():
    h=s.Symbol('h');paired=0;simple=0
    for p in range(1,5):
        jet=s.series((s.pi*h/s.sin(s.pi*h))**p*s.exp(-ELL*h),h,0,p).removeO().expand().coeff(h,p-1)
        for n in range(1,5):
            assert s.simplify(wall_polynomial(p,p,n)-(-1)**(n*p)*jet)==0
            paired+=1
            assert wall_polynomial(p,1,n)==(-1)**n*factorial(n-1)**(p-1)
            simple+=1
    base={'p':2,'q':3,'walls':3,'shift':'1/2','log_real':'1/3',
          'log_imag_pi':'1/4','truncation':'2','branch':'supplied-log','coefficient':'Q'}
    changes=[{'log_imag_pi':'5/2'},{'log_imag_pi':'-5/2'},
             {'truncation':'1/2'},{'walls':True},{'p':True},{'q':0},
             {'walls':'2'},{'walls':5},{'coefficient':'C'},{'branch':'principal'},
             {'log_real':'sqrt(2)'},{'shift':0},{'extra':0}]
    rejected=0
    for patch in changes:
        try:multiwall({**base,**patch})
        except ValueError:rejected+=1
        else:raise AssertionError(patch)
    packet=multiwall(base)
    assert len(packet['walls'])==3
    assert packet['orientation']=='right upward minus left upward'
    assert packet['individual_contour_values']=='not constructed'
    assert wall_polynomial(1,1,2)==1  # wrong one-wall sign would be -1.
    assert wall_polynomial(3,1,3)==-4  # missing factorial factor would be -1.
    print({'paired_sine_checks':paired,'simple_pole_checks':simple,
           'guard_rejections':rejected,'positive_packet':1,
           'analytic_proof':'independent beta-anchor and orientation reconstruction in review markdown'})


if __name__=='__main__':audit()
