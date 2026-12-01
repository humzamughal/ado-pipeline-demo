import argparse
import json
from datetime import datetime, timezone

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["smoke", "full"],
    default="smoke",
)
args = parser.parse_args()

# Each case contains two inputs and the expected sum.
cases = [(2, 3, 5)]

if args.mode == "full":
    cases.extend([
        (0, 0, 0),
        (-2, 5, 3),
        (100, 200, 300),
    ])

for first, second, expected in cases:
    actual = first + second

    if actual != expected:
        raise AssertionError(
            f"{first} + {second}: expected {expected}, got {actual}"
        )

    print(f"PASS: {first} + {second} = {actual}")

print(json.dumps({
    "mode": args.mode,
    "checks_passed": len(cases),
    "completed_at": datetime.now(timezone.utc).isoformat(),
}, indent=2))
