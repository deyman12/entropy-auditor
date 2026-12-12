import os
import sys
sys.path.insert(0, "src")
from entropy_auditor.cli import audit


def test_audit():
    good = audit(os.urandom(50000))
    assert good["distinct_bytes"] == 256
    assert good["shannon_bits_per_byte"] > 7.9
    bad = audit(bytes(5000))
    assert "SUSPICIOUS" in bad["verdict"]


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
