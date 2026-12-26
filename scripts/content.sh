#!/usr/bin/env bash
# Run after PayrollApp_CL, SecurityEvent, Syslog and CommonSecurityLog contain data.
set -euo pipefail
cd "$(dirname "$0")/.."
RG=rg-sentinel-lab; WS=law-sentinel-lab
az monitor log-analytics workspace saved-search create -g $RG --workspace-name $WS -n PayrollApp \
  --category Parsers --display-name PayrollApp --fa PayrollApp --saved-query "$(cat kql/parser.kql)" -o none
az deployment group create -g $RG --template-file scripts/rules.json --parameters workspace=$WS -o none
echo "Parser and rules deployed"
