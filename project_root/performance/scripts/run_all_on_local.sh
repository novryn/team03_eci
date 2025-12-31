#!/bin/bash
set -e

if command -v python &> /dev/null; then
    PYTHON_CMD="python"
elif command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v py &> /dev/null; then
    PYTHON_CMD="py"
else
    echo "[ERROR] Python not found in PATH"
    echo "[INFO] Trying winpty python..."
    PYTHON_CMD="winpty python"
fi

echo "[INFO] Using Python command: $PYTHON_CMD"

echo "=== RUN JMETER (LOCAL) ==="

bash performance/scripts/run_jmeter.sh \
  vm_list_load \
  vm_create_delete \
  network_interface_list_load \
  blk_get_load \
  blk_get_spike \
  object/buckets \
  object/user_grants \
  object/users \
  _local

echo "=== VERIFY RESULTS ==="

export REQUIRE_GET=false
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/vm_create_delete_local.jtl || true

export REQUIRE_GET=true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/network_interface_list_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/object_buckets_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/object_user_grants_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/object_users_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/vm_list_load_local.jtl || true

echo "=== DONE ==="