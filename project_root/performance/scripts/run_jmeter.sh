#!/bin/bash
set -e

if [ -z "$1" ]; then
  echo "Usage: bash run_jmeter.sh <jmx_name1> [jmx_name2 ...] <suffix>"
  exit 1
fi

SUFFIX="${@: -1}"
JMX_NAMES=("${@:1:$#-1}")

if [ -f ".env" ]; then
  set -a
  source .env
  set +a
else
  echo "[INFO] .env not found, using environment variables"
fi

export PYTHONPATH="$(pwd)"

for JMX_NAME in "${JMX_NAMES[@]}"; do
  SAFE_NAME="${JMX_NAME//\//_}"

  RESULT_JTL="performance/result/${SAFE_NAME}${SUFFIX}.jtl"
  REPORT_DIR="performance/report/${SAFE_NAME}${SUFFIX}"

  rm -rf "$RESULT_JTL"
  rm -rf "$REPORT_DIR"

  echo "[INFO] Running JMeter: ${SAFE_NAME}${SUFFIX}"

  if [[ "$JMETER_BIN" == *.bat ]]; then
    echo "[INFO] Detected Windows JMeter (.bat)"
    cmd.exe /c "$JMETER_BIN" -n \
      -t "performance/jmx/${JMX_NAME}.jmx" \
      -l "$RESULT_JTL" \
      -e -o "$REPORT_DIR" \
      -JECI_ACCESS_TOKEN="$ECI_ACCESS_TOKEN" \
      -JBUILD_ID="$BUILD_ID"
  else
    echo "[INFO] Detected Unix-like JMeter"
    "$JMETER_BIN" -n \
      -t "performance/jmx/${JMX_NAME}.jmx" \
      -l "$RESULT_JTL" \
      -e -o "$REPORT_DIR" \
      -JECI_ACCESS_TOKEN="$ECI_ACCESS_TOKEN" \
      -JBUILD_ID="$BUILD_ID"
  fi
done
