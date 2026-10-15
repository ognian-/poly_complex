import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/classical-order-source-v1.json','6dc867ce433f784dbd2e81be5493704b158f2a48ad1375fccdedab50963f1efd'))
