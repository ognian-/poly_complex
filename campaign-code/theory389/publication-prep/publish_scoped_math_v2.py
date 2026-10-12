"""Compatibility entrypoint; use the reviewed v3 implementation."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name("publish_scoped_math_v3.py")),run_name="__main__")
