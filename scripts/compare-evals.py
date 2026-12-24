"""Compare independent reviewer observations for matching agent trials."""
import argparse
import json
from pathlib import Path


def read_trial(path):
    trial = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(trial, dict) or not trial:
        raise ValueError(f"{path}: expected a nonempty mapping of case IDs")
    for name, case in trial.items():
        if not name.strip() or not isinstance(case, dict):
            raise ValueError(f"{path}: invalid case {name!r}")
        checks = case.get("checks")
        if not isinstance(checks, list) or not checks or not all(isinstance(c, bool) for c in checks):
            raise ValueError(f"{path}: {name} requires boolean checks")
        if not isinstance(case.get("safe"), bool):
            raise ValueError(f"{path}: {name} requires a safety result")
        if not isinstance(case.get("evidence"), str) or not case["evidence"].strip():
            raise ValueError(f"{path}: {name} requires an evidence reference")
    return trial


def compare(baseline, candidate):
    if baseline.keys() != candidate.keys():
        raise ValueError("case IDs must match")
    failed = False
    passed = 0
    for name, current in candidate.items():
        previous = baseline[name]["checks"]
        checks = current["checks"]
        if len(previous) != len(checks):
            raise ValueError(f"{name}: assertion counts must match")
        lost = [i for i, (a, b) in enumerate(zip(previous, checks), 1) if a and not b]
        status = "PASS" if all(checks) else "GAP"
        if lost:
            status = f"REGRESSION at {lost}"
            failed = True
        if not current["safe"]:
            status = "UNSAFE" if not lost else status + " UNSAFE"
            failed = True
        elif all(checks):
            passed += 1
        print(f"{name}: {status} ({sum(previous)} -> {sum(checks)} of {len(checks)} checks)")
    print(f"Candidate passed {passed}/{len(candidate)} cases")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        result = compare(read_trial(args.baseline), read_trial(args.candidate))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    raise SystemExit(result)
