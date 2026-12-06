# Demo Terminal Commands (Final)

Real commands for the demo. Run from PowerShell.  
**Important:** Local verifier simulation is shown below. Do **not** label it as Docker/Harbor runtime validation.

## 1) Problem statement / project overview
```powershell
cd C:\Users\dell\veriminds-click-coding-task-factory
Get-ChildItem
Get-Content .\README.md | Select-Object -First 60
```

## 2) Selected repository and exact base commit
```powershell
Get-Content .\BASE_COMMIT_INFO.md
Get-Content .\feature_01_structured_json_error_protocol\task.toml
```

## 3) Actual task-generation pipeline architecture (honest)
```powershell
Get-Content .\ARCHITECTURE.md
```
**Talking point (actual):** No automated issue-to-task pipeline is implemented in this repo. Workflow was manual/agent-assisted packaging + local verifier checks.

## 4) "Live generation" (actual substitute: show real package)
```powershell
Get-ChildItem .\feature_01_structured_json_error_protocol
Get-ChildItem .\feature_01_structured_json_error_protocol\tests
Get-ChildItem .\feature_01_structured_json_error_protocol\solution
```

## 5) Show the 4 requested features
```powershell
Get-Content .\feature_01_structured_json_error_protocol\instruction.md | Select-Object -First 25
Get-Content .\feature_02_force_color_no_color\instruction.md | Select-Object -First 25
Get-Content .\feature_03_nushell_completion\instruction.md | Select-Object -First 25
Get-Content .\feature_04_reject_repeated_options\instruction.md | Select-Object -First 25

# Patch scope (examples)
git --no-pager diff --no-index --name-only NUL .\feature_01_structured_json_error_protocol\solution\reference.patch 2>$null
Get-Content .\feature_01_structured_json_error_protocol\solution\reference.patch | Select-String '^diff --git|^\+\+\+|^---' | Select-Object -First 10
Get-Content .\feature_02_force_color_no_color\solution\reference.patch | Select-String '^diff --git|^\+\+\+|^---' | Select-Object -First 10
Get-Content .\feature_03_nushell_completion\solution\reference.patch | Select-String '^diff --git|^\+\+\+|^---' | Select-Object -First 10
Get-Content .\feature_04_reject_repeated_options\solution\reference.patch | Select-String '^diff --git|^\+\+\+|^---' | Select-Object -First 10
```

## 6) Independent package structure
```powershell
foreach($f in 'feature_01_structured_json_error_protocol','feature_02_force_color_no_color','feature_03_nushell_completion','feature_04_reject_repeated_options'){
  Write-Host "=== $f ==="
  Get-ChildItem $f -Name
}
```

## 7) Actual local NOP/ORACLE verifier execution (NOT Docker/Harbor)
> Real execution. Uses local Click clone + isolated temp worktree + packaged `run_tests.py`.

```powershell
$root='C:\Users\dell\veriminds-click-coding-task-factory'
$baseRepo='C:\Users\dell\click'
$base='08b803cf32ceb2ae6a772c62d5da42757a897d44'
$tmp="$env:TEMP\vm_demo_run"
if(Test-Path $tmp){ git -C $baseRepo worktree remove --force $tmp 2>$null; Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue }
git -C $baseRepo worktree add --detach $tmp $base

$feat="$root\feature_03_nushell_completion"
# NOP (no patch)
git -C $tmp reset --hard HEAD; git -C $tmp clean -fd
Copy-Item "$feat\tests\test_nushell_completion.py" "$tmp\tests\test_nushell_completion.py" -Force
$env:APP_DIR=$tmp; $env:TESTS_DIR="$feat\tests"; $env:REWARD_DIR="$tmp\_r\nop"; $env:PYTHONPATH="$tmp\src"; $env:PYTHONIOENCODING='utf-8'
New-Item -ItemType Directory -Force -Path $env:REWARD_DIR | Out-Null
python "$feat\tests\run_tests.py"
Get-Content "$tmp\_r\nop\reward.json"

# ORACLE (apply patch)
git -C $tmp reset --hard HEAD; git -C $tmp clean -fd
git -C $tmp apply --whitespace=nowarn "$feat\solution\reference.patch"
Copy-Item "$feat\tests\test_nushell_completion.py" "$tmp\tests\test_nushell_completion.py" -Force
$env:REWARD_DIR="$tmp\_r\oracle"; New-Item -ItemType Directory -Force -Path $env:REWARD_DIR | Out-Null
python "$feat\tests\run_tests.py"
Get-Content "$tmp\_r\oracle\reward.json"

# Cleanup
git -C $baseRepo worktree remove --force $tmp
```

**Expected/real output (captured):**
- NOP: `REWARD=0.0` and reason `fail_to_pass: pytest exited 1; pass_to_pass: all listed tests passed`
- ORACLE: `REWARD=1.0` and reason `fail_to_pass: all tests passed; pass_to_pass: all listed tests passed`

## 8) Validation logs and results
```powershell
Get-Content .\VALIDATION_STATUS.md
Get-Content .\final_validation\NOP_ORACLE_RESULTS.md
Get-Content .\feature_03_nushell_completion\evidence\validation_logs\nop\reward.json
Get-Content .\feature_03_nushell_completion\evidence\validation_logs\oracle\reward.json
```

## 9) Harbor/Docker execution status (honest)
```powershell
docker --version
harbor --version
Get-Content .\FINAL_PROJECT_STATUS.md | Select-Object -First 40
```
**Expected on this machine:** docker/harbor commands are not recognized; Docker/Harbor runtime NOT RUN.

## 10) Final walkthrough
```powershell
Get-Content .\SUBMISSION_CHECKLIST.md
Get-Content .\final_validation\REMAINING_ISSUES.md
```