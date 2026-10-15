import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from strict_adapter_v1 import main
raise SystemExit(main('campaign-code/theory415/runtime/dependency-fixtures/gem-interval-source-v1.json','3de10812fb1d50d4928bd9c36c96b1e238f69183f76097026e729dea3b450094'))
