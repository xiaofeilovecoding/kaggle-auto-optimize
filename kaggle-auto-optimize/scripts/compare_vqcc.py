"""Compare one changed VQCC task using archive-bound local verifier receipts."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import sys
from zipfile import BadZipFile, ZipFile


TASKS = ("invsqrt", "dqi", "dfthcsos")
ANGLE = re.compile(r"dfthcsos/angle_k_(0|[1-9][0-9]*)\.km[bx]")


def inspect_archive(path):
    with path.open("rb") as stream:
        archive_sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
        stream.seek(0)
        with ZipFile(stream) as archive:
            members = {task: {} for task in TASKS}
            angles = set()
            names = [entry.filename for entry in archive.infolist()]
            if len(names) != len(set(names)):
                raise ValueError(f"{path}: duplicate ZIP member names")

            for entry in archive.infolist():
                name = entry.filename
                if name == "dfthcsos/":
                    continue
                angle = ANGLE.fullmatch(name)
                if angle:
                    index = int(angle[1])
                    if index in angles:
                        raise ValueError(f"{path}: duplicate chemistry angle index {index}")
                    angles.add(index)
                    task = "dfthcsos"
                elif name == "dfthcsos/submission.npz":
                    task = "dfthcsos"
                elif name in {"invsqrt.kmb", "invsqrt.kmx", "dqi.kmb", "dqi.kmx"}:
                    task = name.split(".")[0]
                else:
                    raise ValueError(f"{path}: unexpected ZIP member {name!r}")

                with archive.open(entry) as member:
                    members[task][name] = hashlib.file_digest(member, "sha256").hexdigest()

    if any(len(members[task]) != 1 for task in ("invsqrt", "dqi")):
        raise ValueError(f"{path}: expected one invsqrt circuit and one DQI circuit")
    if "dfthcsos/submission.npz" not in members["dfthcsos"]:
        raise ValueError(f"{path}: missing chemistry factorization")
    if not angles or angles != set(range(len(angles))):
        raise ValueError(f"{path}: chemistry angle indices must be contiguous from zero")
    return archive_sha256, members


def read_receipt(path, task, archive_sha256):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if data["archive_sha256"] != archive_sha256:
        raise ValueError(f"{path}: receipt does not match the ZIP SHA-256")
    if data["mode"] != "full" or not isinstance(data["salt"], str):
        raise ValueError(f"{path}: expected a full verifier receipt with an explicit salt")

    result = data["results"][task]
    verifier = result["verifier"]
    if result["return_code"] != 0 or verifier["status"] != "PASS":
        raise ValueError(f"{path}: {task} did not pass full verification")
    cost = verifier["score"]
    if type(cost) not in (int, float) or not math.isfinite(cost) or cost <= 0:
        raise ValueError(f"{path}: expected a finite positive task cost")
    return data["salt"], cost


def compare(task, baseline_zip, baseline_receipt, candidate_zip, candidate_receipt):
    baseline_hash, baseline_members = inspect_archive(baseline_zip)
    candidate_hash, candidate_members = inspect_archive(candidate_zip)
    changed_tasks = [
        name for name in TASKS if baseline_members[name] != candidate_members[name]
    ]
    if changed_tasks != [task]:
        raise ValueError(f"Expected only {task} to change. Observed: {changed_tasks}")

    baseline_salt, baseline_cost = read_receipt(baseline_receipt, task, baseline_hash)
    candidate_salt, candidate_cost = read_receipt(candidate_receipt, task, candidate_hash)
    if baseline_salt != candidate_salt:
        raise ValueError("Both receipts must use the same salt")

    return {
        "task": task,
        "salt": baseline_salt,
        "baseline_archive_sha256": baseline_hash,
        "candidate_archive_sha256": candidate_hash,
        "baseline_task_cost": baseline_cost,
        "candidate_task_cost": candidate_cost,
        "task_cost_reduction_percent": (1 - candidate_cost / baseline_cost) * 100,
        "estimated_total_score_multiplier": (baseline_cost / candidate_cost) ** (1 / 3),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=TASKS)
    for field in ("baseline_zip", "baseline_receipt", "candidate_zip", "candidate_receipt"):
        parser.add_argument(field, type=Path)
    args = parser.parse_args()
    try:
        result = compare(
            args.task, args.baseline_zip, args.baseline_receipt,
            args.candidate_zip, args.candidate_receipt,
        )
    except (BadZipFile, OSError, ValueError, KeyError, TypeError, OverflowError) as error:
        print(f"Comparison rejected: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
