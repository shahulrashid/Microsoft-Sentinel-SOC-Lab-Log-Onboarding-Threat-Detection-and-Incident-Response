# Logs not reporting: check in this order
1. Last event: `CommonSecurityLog | summarize max(TimeGenerated)`
2. Agent heartbeat: `Heartbeat | summarize max(TimeGenerated) by Computer`
3. Agent service: `sudo systemctl status azuremonitoragent`
4. Syslog daemon: `sudo systemctl status rsyslog` and `sudo ss -lnptu | grep 514`
5. Packets arriving: `sudo tcpdump -i any port 514 -A`
6. DCR: correct VM associated, correct facility and severity
7. Network: NSG / host firewall, outbound 443 from the forwarder
8. Disk space: `df -h`

## Break-and-fix exercise
| What I broke | Symptom | How I found it | Fix |
|---|---|---|---|
| Stopped rsyslog | | | |
| Removed DCR association | | | |
