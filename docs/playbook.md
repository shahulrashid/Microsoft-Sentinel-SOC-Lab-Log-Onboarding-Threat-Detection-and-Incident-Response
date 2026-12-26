# Playbook: add IP reputation to incidents
1. Get a free API key from abuseipdb.com.
2. `az deployment group create -g rg-sentinel-lab --template-file playbook/playbook.json` (paste the key when asked).
3. Give the Logic App's managed identity **Microsoft Sentinel Responder** on the resource group.
4. Sentinel > Automation > Manage playbook permissions: allow rg-sentinel-lab.
5. Create an automation rule: when an incident is created, run `enrich-incident-ip`.

Note: the simulated IPs are reserved documentation addresses, so expect no reputation history.
To test with real data, run the playbook on a test incident containing a public IP you choose.
