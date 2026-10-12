"""Read-only inputs and append-only outputs for the independent runtime review."""
from pathlib import Path
import hashlib, json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def mathematical_payload(value):
    """Quotient only declared timing instrumentation; retain all mathematical data."""
    if type(value) is dict:
        return {k:mathematical_payload(v) for k,v in value.items() if k!='elapsed_seconds'}
    if type(value) is list:
        return [mathematical_payload(v) for v in value]
    return value

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

def read(path):
    if isinstance(path, dict):
        assert pin(path['path']) == path, path
        path = path['path']
    path = Path(path)
    return json.loads((path if path.is_absolute() else ROOT / path).read_text())

def write(path, value):
    path = Path(path)
    assert path.is_relative_to(HERE), path
    assert not path.exists(), path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

GROUPS = {
    't385-local': ('cubical-coefficient-coherence', 'Sign local coefficients and marked integral cubical relative power'),
    't385-sevenary': ('cubical-coefficient-coherence', 'Seventh ordered integral cubical coalgebra comparison'),
    't385-law': ('EML-initialized-history-law', 'Initialized recorder prism fine law and physical Stokes degree'),
    't385-jets': ('EML-initialized-history-law', 'Mixed third rational jets and retained branch history'),
    't385-history': ('EML-initialized-history-law', 'Initialized history source law and retained recorder'),
    't385-exterior': ('integral-exterior-syzygies', 'Nonunimodular integral exterior kernel and parity'),
    't385-transpose': ('framed-building-coefficients', 'Transpose framed lattices and cyclic coefficient torsion'),
    't385-gamma': ('original-Gamma-diffusion', 'Rational subunit Gamma disjoint product fair bit source'),
    't385-cir': ('original-Gamma-diffusion', 'CIR local time clock and conditional excursion receiver'),
    't385-angular': ('original-RDIC-metric', 'Actual angular Hessian spectral bracket noncommuting corner'),
    't385-dirac': ('original-RDIC-metric', 'Actual finite Dirac CP return mesh refinement'),
    't385-sector': ('original-RDIC-metric', 'Weakstar spectral sector with original and changed clock'),
    't385-entropy': ('original-RDIC-metric', 'Entropy logarithmic production and square root energy boundary'),
    't385-thorin': ('original-Thorin-law', 'Original Thorin density above one and finite convolution'),
    't385-stein': ('original-Thorin-law', 'Original Thorin source growing Stein two rule typed composition'),
    't385-contact': ('contact-spectral', 'Contact spectral moving central labels and joint mass'),
    't385-cm-solid-prefix': ('supersingular-Nygaard', 'CM reduced solid Roos monomial coset finite prefix'),
    't385-geometry-k3-clifford-component-v1': ('K3-Clifford-source-kernel', 'K3 rational Clifford component and nineteen dimensional kernel subspace'),
}
