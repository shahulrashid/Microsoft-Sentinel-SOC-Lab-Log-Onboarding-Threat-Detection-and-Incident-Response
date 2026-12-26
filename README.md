# Mini SOC in Microsoft Sentinel
Lab: Windows + Linux + simulated firewall + custom app -> Sentinel -> detections -> playbook -> report.
All attacks are simulated on your own lab VMs. Sample firewall events are synthetic.

## Cost first
Check the current Sentinel trial and pricing, create a budget alert (Cost Management > Budgets),
deallocate VMs after each session, and delete the resource group when finished.

## Week 1: build and onboard
1. In Azure Cloud Shell (Bash): `bash scripts/deploy.sh`
2. In the Defender portal (security.microsoft.com), open Microsoft Sentinel and connect the workspace if needed.
3. Content hub: install **Windows Security Events**, **Syslog**, **Common Event Format**, **Custom Logs via AMA**.
4. Create data collection rules (DCRs):
   - Windows Security Events via AMA -> vm-win -> All Security Events
   - Syslog via AMA -> vm-linux -> auth, authpriv (Info and above)
   - CEF via AMA -> vm-linux -> local4 (Info and above). Keep local4 out of the Syslog DCR to avoid duplicates.
5. On vm-linux, run the forwarder installer command shown on the CEF connector page.
6. On vm-linux: `sudo mkdir -p /var/log/payroll && sudo touch /var/log/payroll/app.log`
7. Custom text log DCR: file `/var/log/payroll/app.log`, table `PayrollApp_CL`, transform `source`.

## Week 2: detect
1. Run the simulators (below) and wait 5-15 minutes.
2. `bash scripts/content.sh` (saves the parser, then deploys the rules).

| Simulator | Where to run | Should trigger |
|---|---|---|
| `python3 sim/fw_logs.py` | vm-linux | Port scan |
| `sudo python3 sim/app_logs.py` | vm-linux | Payroll brute force |
| `sim/windows_attacks.ps1` | vm-win, admin PowerShell | Windows brute force, new admin, encoded PowerShell |
| `bash sim/ssh_fail.sh` | vm-linux | SSH brute force |

Rules only look back 15 minutes, so **run the simulators again after deploying the rules**.

## Week 3: respond and report
1. Deploy `playbook/playbook.json` (see docs/playbook.md).
2. Sentinel > Workbooks > Add > Edit > Advanced editor: paste `workbook/soc.json`.
3. Fill in the documents in `docs/` with your own results and screenshots.
