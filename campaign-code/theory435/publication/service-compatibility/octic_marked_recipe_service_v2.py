"""Historical421 recipe with byte-identical archived root-marker evidence."""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT/'campaign-code/theory421/runtime'))
from snapshot_adapter_v1 import main
if __name__ == '__main__':
    raise SystemExit(main('campaign-code/theory435/publication/service-compatibility/octic-marked-recipe-dependencies-v2.json', '40b084aff8f7b844f2c2bf137d6c52aae9c48d9d7e396da3fe5f4f22dad9db83'))
