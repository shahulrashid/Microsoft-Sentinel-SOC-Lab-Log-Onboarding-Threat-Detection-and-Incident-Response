#!/usr/bin/env bash
set -euo pipefail
RG=rg-sentinel-lab; WS=law-sentinel-lab; LOC=centralindia
MYIP=$(curl -s https://api.ipify.org)   # Cloud Shell IP; replace with YOUR PC's public IP
read -rp "Your PC's public IP [$MYIP]: " IN; MYIP=${IN:-$MYIP}
read -rsp "VM admin password (12+ chars, mixed): " PW; echo
az group create -n $RG -l $LOC -o none
az monitor log-analytics workspace create -g $RG -n $WS -o none
az extension add -n sentinel --upgrade -y
az sentinel onboarding-state create -g $RG --workspace-name $WS -n default -o none
for spec in "vm-win Win2022Datacenter 3389" "vm-linux Ubuntu2204 22"; do
  read -r NAME IMG PORT <<< "$spec"
  az vm create -g $RG -n $NAME --image $IMG --size Standard_B2s --admin-username labadmin \
    --admin-password "$PW" --authentication-type password --assign-identity --nsg-rule NONE -o none
  az network nsg rule create -g $RG --nsg-name ${NAME}NSG -n admin --priority 1000 \
    --source-address-prefixes "$MYIP" --destination-port-ranges $PORT --access Allow --protocol Tcp -o none
  az vm auto-shutdown -g $RG -n $NAME --time 1730 -o none   # 17:30 UTC = 23:00 IST
done
az vm list-ip-addresses -g $RG -o table
