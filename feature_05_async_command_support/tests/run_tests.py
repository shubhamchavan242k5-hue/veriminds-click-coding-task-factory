#!/usr/bin/env python3
"""Run the task's fail-to-pass and pass-to-pass test groups."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
APP_DIR = Path(os.environ.get("APP_DIR", "/app"))
LOG_DIR = Path(os.environ.get("REWARD_DIR", "/logs/verifier"))
PYTEST_TIMEOUT_SEC = int(os.environ.get("PYTEST_TIMEOUT_SEC", "900"))


def load_node_ids(name: str) -> list[str]:
    path = TESTS_DIR / name
    data = json.loads(path.read_text(encoding="utf-8"))

    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise ValueError(f"{path} must contain a JSON array of strings")

    return data


def resolve_node_id(node_id: str) -> str:
    if node_id.startswith("test_async_command_support.py"):
        return str(TESTS_DIR / node_id)

    return node_id


def run_group(label: str, node_ids: list[str]) -> tuple[bool, str]:
    if not node_ids:
        return True, f"{label}: no tests listed"

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        "-rA",
        "-p",
        "no:cacheprovider",
        f"--rootdir={APP_DIR}",
        f"--junitxml={LOG_DIR / (label + '.xml')}",
        *[resolve_node_id(node_id) for node_id in node_ids],
    ]
    print(f"\n=== {label} ({len(node_ids)} tests) ===")
    print("Command:", subprocess.list2cmdline(command))

    try:
        completed = subprocess.run(
            command,
            cwd=APP_DIR,
            text=True,
            encoding="utf-8",
            errors="replace",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=PYTEST_TIMEOUT_SEC,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        output = exc.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", errors="replace")
        result = f"{label}: timed out after {PYTEST_TIMEOUT_SEC}s\n{output}"
        (LOG_DIR / f"{label}.log").write_text(result, encoding="utf-8")
        print(result)
        return False, result
    except OSError as exc:
        result = f"{label}: could not start pytest: {exc}"
        (LOG_DIR / f"{label}.log").write_text(result, encoding="utf-8")
        print(result)
        return False, result

    output = completed.stdout or ""
    (LOG_DIR / f"{label}.log").write_text(output, encoding="utf-8")
    print(output, end="" if output.endswith("\n") else "\n")
    print(f"{label} pytest exit code: {completed.returncode}")

    if completed.returncode == 0:
        return True, f"{label}: pytest exited 0"

    return False, f"{label}: pytest exited {completed.returncode}"


def main() -> int:
    try:
        fail_to_pass = load_node_ids("fail_to_pass.json")
        pass_to_pass = load_node_ids("pass_to_pass.json")
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Could not load test lists: {exc}")
        return 2

    f2p_ok, f2p_result = run_group("fail_to_pass", fail_to_pass)
    p2p_ok, p2p_result = run_group("pass_to_pass", pass_to_pass)
    reward = 1 if f2p_ok and p2p_ok else 0

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (LOG_DIR / "reward.txt").write_text(f"{reward}\n", encoding="utf-8")
    print(f"Results: {f2p_result}; {p2p_result}")
    print(f"Harbor reward: {reward}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())