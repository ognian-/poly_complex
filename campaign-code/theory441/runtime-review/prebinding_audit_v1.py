"""Independent runtime observations; no authoritative mutations."""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
K3 = ROOT / "campaign-code/theory441/k3-source"
OCT = ROOT / "campaign-code/theory441/octic"


def pin(p):
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw),
                sha256=hashlib.sha256(raw).hexdigest())


def invoke(script, raw, directory, label, expected):
    source = directory / (label + ".request.json")
    source.write_text(raw)
    p = subprocess.run([sys.executable, "-B", str(script), "--input", str(source)],
                       cwd=ROOT, capture_output=True, text=True, timeout=30)
    (directory / (label + ".stdout.json")).write_text(p.stdout)
    (directory / (label + ".stderr.txt")).write_text(p.stderr)
    assert p.returncode == expected, (label, p.returncode, p.stderr)
    out = json.loads(p.stdout)
    assert out["automatic_promotions"] == 0
    return out, dict(label=label, exit_code=p.returncode, output=out["status"],
                     request=pin(source),
                     stdout=pin(directory / (label + ".stdout.json")))


def row(v, m):
    return [sum(v[i] * m[i][j] for i in range(len(v))) for j in range(len(m[0]))]


def main():
    outdir = HERE / "prebinding-runs-v1"
    outdir.mkdir(parents=True, exist_ok=True)
    receipts = []
    manifests = []
    for p in [K3 / "manifest-v2.json", OCT / "manifest-v1.json"]:
        doc = json.loads(p.read_bytes())
        failures = [r["path"] for r in doc["files"] if pin(ROOT / r["path"]) != r]
        assert not failures, failures
        manifests.append(dict(manifest=pin(p), checked_files=len(doc["files"])))
    q = dict(schema="Theory441PolarizationRequest-v1", a="13/7",
             cyclic_order=3, kernel_second=2, mode="theta")
    o, r = invoke(K3 / "polarization_service_v2.py", json.dumps(q), outdir,
                  "k3-fresh-signed-theta", 0)
    receipts.append(r)
    a = Fraction(13, 7)
    D = a*a-1
    p = o["result"]["polarization"]
    assert Fraction(p["parameter_a"]) == a and Fraction(p["D"]) == D
    assert Fraction(p["elliptic_cubic_discriminant"]) == -6912*a*a/D**4
    assert p["polarization_type"] == [1, 3] and p["L_square"] == 6
    assert p["quotient_index"] == 3
    assert o["certifies_isogeny_or_Hom_guard"] is False
    assert o["certifies_analytic_quartic_or_algebraic_coordinate_map"] is False
    for label, change in [
        ("k3-bool-order", {"cyclic_order": True}),
        ("k3-bool-kernel", {"kernel_second": True}),
        ("k3-extra", {"unrecognized": 0}),
        ("k3-singular", {"a": "-1"}),
        ("k3-wrong-schema", {"schema": "wrong"}),
    ]:
        _, r = invoke(K3 / "polarization_service_v2.py", json.dumps(q | change),
                      outdir, label, 2)
        receipts.append(r)
    _, r = invoke(K3 / "polarization_service_v2.py",
                  json.dumps(q)[:-1] + ', "a":"2"}', outdir, "k3-duplicate", 2)
    receipts.append(r)
    q = dict(schema="Theory441PartitionCycleRequest-v1",
             receiver="signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8",
             partition=[[0, 1], [2, 5], [3, 4]],
             action_kind="arithmetic-conjugation-of-actual-plane-ideals",
             include_h_squared=True,
             target_fixed_coordinates=[(7*i) % 11 - 5 for i in range(43)])
    o, r = invoke(OCT / "partition_cycle_checker_v2.py", json.dumps(q), outdir,
                  "octic-fresh-mixed-target", 0)
    receipts.append(r)
    geom = next(c for c in json.loads((OCT / "partition-arithmetic-output-v1.json").read_bytes())["cases"]
                if c["partition"] == q["partition"])
    v = q["target_fixed_coordinates"]
    plane_v = row(v, geom["fixed_basis"])
    assert o["plane_basis_coordinates"] == plane_v
    coefs = o["orbit_cycle_coefficients_for_multiple"]
    orbit_plane = [row(x, geom["fixed_basis"])
                   for x in geom["orbit_coordinates_in_fixed_basis"]]
    reconstructed = row(coefs, orbit_plane)
    reconstructed[-1] += o["hyperplane_square_coefficient_for_multiple"]
    assert reconstructed == [o["least_positive_multiplier_in_displayed_image"]*x for x in plane_v]
    assert o["target_degree"] == sum(plane_v[:-1]) + 8*plane_v[-1]
    assert o["image_index"] == 2
    # An index-two image admits only orders one and two in the quotient.
    assert o["least_positive_multiplier_in_displayed_image"] in (1, 2)
    for label, change in [
        ("octic-bool-target", {"target_fixed_coordinates": [True] + v[1:]}),
        ("octic-wrong-action", {"action_kind": "coefficient-conjugation"}),
        ("octic-numeric-h", {"include_h_squared": 1}),
        ("octic-extra", {"unrecognized": 0}),
        ("octic-unbounded", {"target_fixed_coordinates": [1000001] + v[1:]}),
    ]:
        _, r = invoke(OCT / "partition_cycle_checker_v2.py", json.dumps(q | change),
                      outdir, label, 2)
        receipts.append(r)
    _, r = invoke(OCT / "partition_cycle_checker_v2.py",
                  json.dumps(q)[:-1] + ', "include_h_squared":false}',
                  outdir, "octic-duplicate", 2)
    receipts.append(r)
    # Test the service's internal evidence guard in a disposable complete copy.
    with tempfile.TemporaryDirectory(prefix="t441-runtime-dependency-") as td:
        d = Path(td) / "campaign-code/theory441/octic"
        d.mkdir(parents=True)
        for name in ["partition_cycle_checker_v2.py", "checker-dependencies-v1.json",
                     "partition-arithmetic-output-v1.json", "runtime-data-v1.json"]:
            shutil.copyfile(OCT / name, d / name)
        with (d / "runtime-data-v1.json").open("ab") as f:
            f.write(b" ")
        changed, r = invoke(d / "partition_cycle_checker_v2.py", json.dumps(q),
                            outdir, "octic-changed-dependency", 2)
        assert changed["reason"] == "Changed immutable dependency"
        receipts.append(r)
    report = dict(
        schema="Theory441PrebindingRuntimeAudit-v1", status="PASS-PREBINDING",
        automatic_promotions=0,
        independence="Octic author-independent. K3 self-authored service receives fresh runtime audit; independent mathematical review is review-k3.",
        scope="Direct final services, frozen manifests, fresh supplied parameters and target coefficients, strict guards, isolated changed dependency.",
        frozen_manifests=manifests,
        implementations=[pin(K3 / "polarization_service_v2.py"),
                         pin(K3 / "polarization_service_v1.py"),
                         pin(K3 / "polarization_theta_adapter_v1.py"),
                         pin(OCT / "partition_cycle_checker_v2.py")],
        probes=receipts,
        actual_input_checks=dict(k3="Fresh a=13/7, negative-kernel theta mode; discriminant independently simplified to -6912*a^2/(a^2-1)^4.",
                                 octic="Fresh 43-coordinate signed target; emitted orbit and h² coefficients independently reconstruct its multiple in the 344-coordinate plane basis."),
        config_binding="PENDING: actual staged441 registry, admission, dependency coverage, configured discovery/execution and reviewed retrieval must still be checked.",
        source_boundaries="No Hom/isogeny guard, analytic theta model, full Chow descent, mixed lattice saturation, native composition or automatic promotion inferred.")
    (HERE / "prebinding-review-v1.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(dict(status=report["status"], probes=len(receipts),
                          manifest_files=sum(x["checked_files"] for x in manifests))))


if __name__ == "__main__":
    main()
