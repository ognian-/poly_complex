"""Run a geometry Sage/Python checker using the installed Sage CLI.
Usage: python run_sage_v1.py primitive_orbit_service_v1.py --self-test
"""
import pathlib,subprocess,sys
p=pathlib.Path(__file__).resolve().parent
if len(sys.argv)<2:raise SystemExit('checker filename required')
script=(p/sys.argv[1]).resolve()
if script.parent!=p or not script.is_file():raise SystemExit('use an existing geometry checker filename')
root=p.parents[2]
code='import os,sys,runpy; os.chdir('+repr(str(root))+'); sys.argv='+repr([str(script)]+sys.argv[2:])+'; runpy.run_path('+repr(str(script))+',run_name="__main__")'
raise SystemExit(subprocess.run(['sage','-c',code]).returncode)
