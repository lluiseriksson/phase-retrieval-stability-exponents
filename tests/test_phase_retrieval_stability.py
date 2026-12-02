import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_phase_retrieval_stability as vpr


def test_ast_zero_floats():
    res = vpr.ast_audit_zero_floats(ROOT / "scripts" / "verify_phase_retrieval_stability.py")
    assert res["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["forbidden_imports"] == []


def test_paley_prime_certificates():
    res = vpr.verify_paley_prime_certificates()
    assert res["paley5"]["subsets_verified"] == 10
    assert res["paley5"]["exact_lmin"] == -2
    assert res["paley13"]["subsets_verified"] == 1716
    assert res["paley13"]["omega_interval"] == ["2703/50000", "169/3125"]
    assert res["paley17"]["subsets_verified"] == 24310
    assert res["paley17"]["agl1_orbits"] == 190
    assert res["paley17"]["omega_interval"] == ["27/2000", "169/12500"]


def test_square_prime_power_collapse():
    res = vpr.verify_square_prime_power_collapse()
    for q, s, supp in [("q=9", 3, 4), ("q=25", 5, 8), ("q=49", 7, 12)]:
        assert res[q]["s"] == s
        assert res[q]["support_size"] == supp
        assert res[q]["exact_minus_s_eigenvector_verified"] is True
        assert res[q]["affine_line_char_sum_all_gamma_verified"] is True


def test_catalan_entropic_ptolemy():
    res = vpr.verify_catalan_entropic_and_ptolemy_bounds()
    assert res["beta_harm_strictly_exceeds_gaussian_quarter"] is True
    assert res["gaussian_entropic_bases"] == {"alpha=2": "1/4", "alpha=3": "4/27", "alpha=4": "27/256"}


def test_deterministic_master_sha256():
    cert_path = ROOT / "data" / "phase_retrieval_stability_certificates.json"
    data = json.loads(cert_path.read_text(encoding="utf-8"))
    sha = data.pop("master_sha256")
    canon = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert hashlib.sha256(canon).hexdigest() == sha
