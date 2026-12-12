"""Entropy Auditor CLI."""
import argparse
import json
import math
import sys
from collections import Counter


def audit(data: bytes) -> dict:
    if len(data) < 100:
        raise ValueError("need at least 100 bytes; more "
                         "is better")
    counts = Counter(data)
    expected = len(data) / 256
    chi_square = sum((counts.get(i, 0) - expected) ** 2 /
                     expected for i in range(256))
    bits = bin(int.from_bytes(data, "big")).count("1")
    total_bits = len(data) * 8
    monobit_z = abs(bits - total_bits / 2) / \
        math.sqrt(total_bits / 4)
    runs = 1
    previous = None
    for byte in data:
        for shift in range(7, -1, -1):
            bit = (byte >> shift) & 1
            if previous is not None and bit != previous:
                runs += 1
            previous = bit
    expected_runs = total_bits / 2 + 1
    probs = [c / len(data) for c in counts.values()]
    shannon = -sum(p * math.log2(p) for p in probs)
    min_entropy = -math.log2(max(probs))
    verdict = "ok"
    if chi_square > 330 or monobit_z > 4:
        verdict = "SUSPICIOUS: distribution is not uniform"
    if len(counts) < 200:
        verdict = "SUSPICIOUS: many byte values missing"
    return {
        "bytes": len(data),
        "distinct_bytes": len(counts),
        "chi_square": round(chi_square, 1),
        "chi_square_expected": "255 +/- 45 (1 sigma)",
        "monobit_z": round(monobit_z, 2),
        "runs": runs,
        "expected_runs": int(expected_runs),
        "shannon_bits_per_byte": round(shannon, 3),
        "min_entropy_bits_per_byte": round(min_entropy, 3),
        "verdict": verdict,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(prog="entropy-auditor")
    parser.add_argument("file",
                        help="binary sample, or @hex")
    args = parser.parse_args(argv)
    if args.file.startswith("@"):
        data = bytes.fromhex(args.file[1:])
    else:
        with open(args.file, "rb") as f:
            data = f.read()
    try:
        print(json.dumps(audit(data), indent=2))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
