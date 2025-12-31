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
  rm -rf "performance/result/${JMX_NAME}${SUFFIX}.jtl"
  rm -rf "performance/report/${JMX_NAME}${SUFFIX}"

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
done