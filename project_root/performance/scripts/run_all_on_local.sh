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
  blk_sched_get_load \
  blk_sched_get_spike \
  blk_snap_get_load \
  blk_snap_get_spike \
  blk_stor_get_load \
  blk_stor_get_spike \
  ct_vm_get_load \
  ct_vm_get_spike \
  nt_nic_get_load \
  nt_nic_get_spike \
  nt_pip_get_load \
  nt_pip_get_spike \
  nt_sbnt_get_load \
  nt_sbnt_get_spike \
  nt_vnet_get_load \
  nt_vnet_get_spike \
  vm_create_delete \
  obj_actbuc_get_load \
  obj_actgrants_get_load \
  obj_actusers_get_load \
  _local

echo "=== VERIFY RESULTS ==="

export REQUIRE_GET=false
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/vm_create_delete_local.jtl || true

export REQUIRE_GET=true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_sched_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_sched_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_snap_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_snap_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_stor_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/blk_stor_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/ct_vm_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/ct_vm_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_nic_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_nic_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_pip_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_pip_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_sbnt_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_sbnt_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_vnet_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/nt_vnet_get_spike_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/obj_actbuc_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/obj_actgrants_get_load_local.jtl || true
$PYTHON_CMD performance/scripts/analyze_result.py performance/result/obj_actusers_get_load_local.jtl || true

echo "=== DONE ==="