"""Theory342 v2 probes: an explicit lossless geometry input representation.

The shared probe recorder is unchanged. Only its campaign-local fixture
selection is redirected; no global import hook, theorem or promotion changes.
"""
from types import SimpleNamespace
import autonomous_campaign_review as recorder
import theory342_compact as compact


def probes():
    original = recorder.importlib

    def resolve(name):
        if name == 'theory342_overlap':
            return compact
        return original.import_module(name)

    recorder.importlib = SimpleNamespace(import_module=resolve)
    try:
        recorder.probes(342)
    finally:
        recorder.importlib = original


if __name__ == '__main__':
    probes()
