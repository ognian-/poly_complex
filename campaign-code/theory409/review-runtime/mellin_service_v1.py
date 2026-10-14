"""Versioned strict detached review proposal; root admission required."""
from strict_adapter_v1 import main
if __name__ == "__main__":
    raise SystemExit(main('mellin', 'campaign-code/theory409/review-runtime/mellin-dependencies-v1.json', 'ac786316724abe21f902cdc51f76a7219cc156d721bed5745f39109cfedf7e48', 'Theory409ComplexMellinRequest-v1', 'Theory409ComplexMellinOutput-v1', 4096, 'campaign-code/theory409/analytic/mellin_complex_v1.py'))
