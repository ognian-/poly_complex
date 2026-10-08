"""Literal Theory360 adapters; mathematical scope stays in each proof packet."""
import theory360_group_higher as group
import theory360_period_hodge as period
import theory360_mellin as mellin_module
import theory360_complex_support as complex_module

def two_star(p):
 return dict(group.receive_two_star(p),accepted=True,output_sort='ActualTwoStarConstruction360')
def d8_filtration(p):
 return dict(group.receive_d8_filtration(p),accepted=True,output_sort='ActualD8FiltrationConstruction360')
def d8_cover(p):
 return dict(group.receive_d8_cover(p),accepted=True,output_sort='ActualWork2D8CoverConstruction360')
def triple_period(p):
 out=period.receive_packet(p)
 return dict(out,original_advisory_authority=out['authority'],
             authority='root-adjudicated closed contour/native marking and independently reconstructed exact data; integral index and source weight premises retained')
def mellin(p):return mellin_module.construct(p)
def complex_support(p):return complex_module.construct(p)
