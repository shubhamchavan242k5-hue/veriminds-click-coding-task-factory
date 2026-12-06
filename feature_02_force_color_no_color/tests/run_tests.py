from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


def run_pytest(node_ids: list[str]) -> tuple[int, str]:
    if not node_ids:
        return 0, "no tests to run"

    env = os.environ.copy()
    app_dir = os.environ.get("APP_DIR", "/app")
    src_dir = os.path.join(app_dir, "src")
    env["PYTHONPATH"] = src_dir + os.pathsep + env.get("PYTHONPATH", "")

    cmd = [sys.executable, "-m", "pytest", "-q", *node_ids]
    proc = subprocess.run(
        cmd,
        cwd=app_dir,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    output = proc.stdout or ""
    return proc.returncode, output


def read_node_ids(path: Path) -> list[str]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list) or not all(isinstance(item, str) for item in raw):
        raise ValueError(f"{path} must contain a JSON array of pytest node ids")
    return raw


def main() -> int:
    logs_dir = Path(os.environ.get("REWARD_DIR", "/logs/verifier"))
    logs_dir.mkdir(parents=True, exist_ok=True)

    tests_dir = Path(os.environ.get("TESTS_DIR", "/tests"))
    fail_to_pass = read_node_ids(tests_dir / "fail_to_pass.json")
    pass_to_pass = read_node_ids(tests_dir / "pass_to_pass.json")

    reward = 0.0
    details: list[str] = []

    fail_code, fail_output = run_pytest(fail_to_pass)
    (logs_dir / "fail_to_pass.log").write_text(fail_output, encoding="utf-8")
    if fail_code == 0:
        details.append("fail_to_pass: all tests passed")
    else:
        details.append(f"fail_to_pass: pytest exited {fail_code}")

    pass_code, pass_output = run_pytest(pass_to_pass)
    (logs_dir / "pass_to_pass.log").write_text(pass_output, encoding="utf-8")
    if pass_code == 0:
        details.append("pass_to_pass: all listed tests passed")
    else:
        details.append(f"pass_to_pass: pytest exited {pass_code}")

    if fail_code == 0 and pass_code == 0:
        reward = 1.0

    reason = "; ".join(details)
    (logs_dir / "reward.txt").write_text(f"{reward}\n", encoding="utf-8")
    (logs_dir / "reward.json").write_text(
        json.dumps({"reward": reward, "reason": reason}, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"REWARD={reward}")
    print(reason)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
