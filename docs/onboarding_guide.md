# Log source onboarding guide: Linux / firewall (CEF)
Client: ________  Author: ________  Date: ________

## Prerequisites
Sentinel workspace; Linux forwarder with rsyslog and Python; rights to create DCRs; firewall admin contact.

## Steps
1. Install the Common Event Format solution and create the DCR (facility local4).
2. Run the forwarder installer from the connector page.
3. Point the firewall at the forwarder, port 514, CEF format, facility local4.
4. Restrict port 514 to the firewall's IP only.

## Validation
`CommonSecurityLog | where TimeGenerated > ago(15m) | summarize count() by DeviceVendor`

## Sign-off
Events seen (time, count): ________  Client approver: ________
