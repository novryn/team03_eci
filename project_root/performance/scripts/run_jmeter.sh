#!/bin/bash

JMETER_BIN=jmeter
JMX_PATH=performance/jmx/nic_list_load.jmx
RESULT=performance/result/result.jtl
REPORT=performance/report

$JMETER_BIN -n \
  -t $JMX_PATH \
  -l $RESULT \
  -e -o $REPORT \
  -JACCESS_TOKEN="$ACCESS_TOKEN"