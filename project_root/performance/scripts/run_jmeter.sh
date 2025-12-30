#!/bin/bash
set -e

if [ -z "$1" ]; then
  echo "Usage: bash run_jmeter.sh <jmx_name> [suffix]"
  exit 1
fi

JMX_NAME=$1
SUFFIX=$2

if [ -f ".env" ]; then
  set -a
  source .env
  set +a
else
  echo "[INFO] .env not found, using environment variables"
fi

export PYTHONPATH="$(pwd)"

REPORT_DIR="performance/report/${JMX_NAME}${SUFFIX}"

if [ -d "$REPORT_DIR" ]; then
  echo "[INFO] Removing existing report dir: $REPORT_DIR"
  rm -rf "$REPORT_DIR"
fi

echo "[INFO] Running JMeter: ${JMX_NAME}${SUFFIX}"


if [[ "$JMETER_BIN" == *.bat ]]; then
  echo "[INFO] Detected Windows JMeter (.bat)"
  cmd.exe /c "$JMETER_BIN" -n \
    -t "performance/jmx/${JMX_NAME}.jmx" \
    -l "performance/result/${JMX_NAME}${SUFFIX}.jtl" \
    -e -o "performance/report/${JMX_NAME}${SUFFIX}" \
    -JECI_ACCESS_TOKEN="$ECI_ACCESS_TOKEN"

else
  echo "[INFO] Detected Unix-like JMeter"
  "$JMETER_BIN" -n \
    -t "performance/jmx/${JMX_NAME}.jmx" \
    -l "performance/result/${JMX_NAME}${SUFFIX}.jtl" \
    -e -o "performance/report/${JMX_NAME}${SUFFIX}" \
    -JECI_ACCESS_TOKEN="$ECI_ACCESS_TOKEN"
fi
