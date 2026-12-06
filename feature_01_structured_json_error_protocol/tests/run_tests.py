#!/usr/bin/env python3
"""Harbor verifier for VeriMinds tasks.

Harbor requires a numeric reward at /logs/verifier/reward.txt. This script is
the only place that decides the reward. It reads the two task test lists:

    tests/fail_to_pass.json  - tests that must fail before and pass after
    tests/pass_to_pass.json  - existing tests that must keep passing

A task scores 1.0 only when every listed node ID passes. Anything else,
including missing tests or a pytest error, scores 0.0. The reward file is
always (re)written, even on an unexpected exception.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import traceback
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
APP_DIR = Path(os.environ.get("APP_DIR", "/app"))
LOG_DIR = Path(os.environ.get("REWARD_DIR", "/logs/verifier"))
PYTEST_TIMEOUT_SEC = int(os.environ.get("PYTEST_TIMEOUT_SEC", "900"))


def load_node_ids(name: str) -> list[str]:
    path = TESTS_DIR / name
    if not path.is_file():
        raise FileNotFoundError(f"missing required test list: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise ValueError(f"{path} must contain a JSON array of strings")
    return [item for item in data if item.strip()]


def write_reward(value: float, reason: str) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (LOG_DIR / "reward.txt").write_text(f"{value}\n", encoding="utf-8")
    (LOG_DIR / "reward.json").write_text(
        json.dumps({"reward": value, "reason": reason}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"REWARD={value} ({reason})")


def run_group(label: str, node_ids: list[str]) -> tuple[bool, str]:
    if not node_ids:
        return True, f"{label}: no tests listed"
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "--color=no",
        "-p",
        "no:cacheprovider",
        f"--junitxml={LOG_DIR / (label + '.xml')}",
        *node_ids,
    ]
    print(f"\n=== {label}: {' '.join(node_ids)} ===")
    try:
        completed = subprocess.run(
            command,
            cwd=str(APP_DIR),
            text=True,
            encoding="utf-8",
            errors="replace",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=PYTEST_TIMEOUT_SEC,
        )
    except subprocess.TimeoutExpired:
        print(f"{label} timed out after {PYTEST_TIMEOUT_SEC}s")
        return False, f"{label}: timed out after {PYTEST_TIMEOUT_SEC}s"
    except OSError as exc:
        print(f"{label} could not start pytest: {exc}")
        return False, f"{label}: could not start pytest: {exc}"

    print(completed.stdout or "")
    (LOG_DIR / f"{label}.log").write_text(completed.stdout or "", encoding="utf-8")
    if completed.returncode == 0:
        return True, f"{label}: all listed tests passed"
    return False, f"{label}: pytest exited {completed.returncode}"


def main() -> int:
    try:
        fail_to_pass = load_node_ids("fail_to_pass.json")
        pass_to_pass = load_node_ids("pass_to_pass.json")
    except Exception as exc:  # noqa: BLE001 - reward must still be written
        print(f"Could not load test lists: {exc}")
        write_reward(0.0, f"could not load test lists: {exc}")
        return 0

    if not fail_to_pass and not pass_to_pass:
        print(
            "This task has no tests yet (placeholder). "
            "Recording 0.0; this is expected before a feature is chosen."
        )
        write_reward(0.0, "placeholder task: no tests defined")
        return 0

    ok_f2p, reason_f2p = run_group("fail_to_pass", fail_to_pass)
    ok_p2p, reason_p2p = run_group("pass_to_pass", pass_to_pass)

    if ok_f2p and ok_p2p:
        write_reward(1.0, "all fail_to_pass and pass_to_pass tests passed")
    else:
        write_reward(0.0, "; ".join(reason for reason in (reason_f2p, reason_p2p) if reason))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception:  # noqa: BLE001 - never leave Harbor without a reward
        traceback.print_exc()
        try:
            write_reward(0.0, "unexpected verifier error")
        except Exception:  # noqa: BLE001
            traceback.print_exc()
        raise SystemExit(0)
