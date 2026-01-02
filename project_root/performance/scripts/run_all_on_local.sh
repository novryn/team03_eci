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


START_TIME=$(date +%s)
START_TIME_HUMAN=$(date "+%Y-%m-%d %H:%M:%S")

echo "===================================="
echo "🚀 PERFORMANCE TEST START"
echo "Start Time: $START_TIME_HUMAN"
echo "===================================="


echo "=== RUN LOAD (INITIAL) ==="
bash performance/scripts/run_jmeter.sh --glob "*_load.jmx" _local

echo "=== RUN SPIKE ==="
bash performance/scripts/run_jmeter.sh --glob "*_spike.jmx" _local

echo "=== RUN LOAD (RECOVERY) ==="
bash performance/scripts/run_jmeter.sh --glob "*_load.jmx" _local_recovery


echo "=== VERIFY NON-GET (ETC) ==="
export REQUIRE_GET=false

for f in performance/result/vm_create_delete*_local.jtl; do
  [ -f "$f" ] || continue
  $PYTHON_CMD performance/scripts/analyze_result.py "$f" || true
done


echo "=== VERIFY LOAD (GET) ==="
export REQUIRE_GET=true
for f in performance/result/*_load_local.jtl; do
  $PYTHON_CMD performance/scripts/analyze_result.py "$f" || true
done

for f in performance/result/*_load_local_recovery.jtl; do
  $PYTHON_CMD performance/scripts/analyze_result.py "$f" || true
done

echo "=== VERIFY SPIKE (GET) ==="
export REQUIRE_GET=true
for f in performance/result/*_spike_local.jtl; do
  $PYTHON_CMD performance/scripts/analyze_spike_result.py "$f" || true
done

echo "=== DONE ==="


END_TIME=$(date +%s)
END_TIME_HUMAN=$(date "+%Y-%m-%d %H:%M:%S")
DURATION=$((END_TIME - START_TIME))

HOURS=$((DURATION / 3600))
MINUTES=$(((DURATION % 3600) / 60))
SECONDS=$((DURATION % 60))

echo "===================================="
echo "🏁 PERFORMANCE TEST END"
echo "End Time:   $END_TIME_HUMAN"
printf "⏱ Duration: %02d:%02d:%02d (HH:MM:SS)\n" $HOURS $MINUTES $SECONDS
echo "===================================="