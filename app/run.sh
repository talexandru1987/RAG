#!/bin/bash 
### COMMON SETUP; DO NOT MODIFY ### 
set -e 
 
# --- CONFIGURE THIS SECTION --- 
run_all_tests() { 
  echo "Running all tests..."
  script_dir="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
  test_file="${script_dir}/tests/test_requirements.py"
  if [[ -f "/eval_assets/tests/test_requirements.py" ]]; then
    test_file="/eval_assets/tests/test_requirements.py"
  fi

  TASK_PROJECT_ROOT="/app" PYTHONPATH="/app:${PYTHONPATH:-}" python3 -m pytest -vv "$test_file"
} 
# --- END CONFIGURATION SECTION --- 
 
### COMMON EXECUTION; DO NOT MODIFY ### 
run_all_tests
