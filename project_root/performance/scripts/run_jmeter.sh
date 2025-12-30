#!/bin/bash
set -e

if [ -z "$1" ]; then
  echo "Usage: bash run_jmeter.sh <jmx_name> [suffix]"
  exit 1
fi

JMX_NAME=$1
SUFFIX=$2

set -a
source .env
set +a

if [ -n "$JMETER_CMD" ]; then

  $JMETER_CMD "$JMETER_BIN" -n \
    -t "performance/jmx/${JMX_NAME}.jmx" \
    -l "performance/result/${JMX_NAME}${SUFFIX}.jtl" \
    -e -o "performance/report/${JMX_NAME}${SUFFIX}" \
    -JACCESS_TOKEN="$ACCESS_TOKEN"
else

  "$JMETER_BIN" -n \
    -t "performance/jmx/${JMX_NAME}.jmx" \
    -l "performance/result/${JMX_NAME}${SUFFIX}.jtl" \
    -e -o "performance/report/${JMX_NAME}${SUFFIX}" \
    -JACCESS_TOKEN="$ACCESS_TOKEN"
fi