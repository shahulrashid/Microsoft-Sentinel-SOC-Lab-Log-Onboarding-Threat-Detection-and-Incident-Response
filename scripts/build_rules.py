"""Turn the detections into an ARM template and one .kql file each."""
import json, pathlib, uuid
IP, ACC, HOST = ("IP", "Address"), ("Account", "Name"), ("Host", "HostName")
# name, severity, tactic, technique, entity (type, field, column), query
RULES = [
 ("Windows brute force", "Medium", "CredentialAccess", "T1110", [(*ACC, "TargetUserName"), (*HOST, "Computer")],
  "SecurityEvent\n| where EventID == 4625\n| summarize Failures=count() by TargetUserName, Computer\n| where Failures >= 10"),
 ("User added to local Administrators", "High", "Persistence", "T1098", [(*ACC, "SubjectUserName"), (*HOST, "Computer")],
  "SecurityEvent\n| where EventID == 4732 and TargetSid == 'S-1-5-32-544'\n| project TimeGenerated, Computer, SubjectUserName, MemberSid"),
 ("Encoded PowerShell", "Medium", "Execution", "T1059", [(*ACC, "SubjectUserName"), (*HOST, "Computer")],
  "SecurityEvent\n| where EventID == 4688 and NewProcessName endswith 'powershell.exe'\n| where CommandLine matches regex @'(?i)\\s-(e|ec|enc|encodedcommand)\\s'\n| project TimeGenerated, Computer, SubjectUserName, CommandLine"),
 ("SSH brute force", "Medium", "CredentialAccess", "T1110", [(*IP, "SrcIp"), (*HOST, "Computer")],
  "Syslog\n| where ProcessName == 'sshd' and SyslogMessage has_any ('Failed password', 'Invalid user')\n| extend SrcIp = extract(@'from (\\S+)', 1, SyslogMessage)\n| summarize Failures=count() by SrcIp, Computer\n| where Failures >= 10"),
 ("Firewall port scan", "Medium", "Discovery", "T1046", [(*IP, "SourceIP")],
  "CommonSecurityLog\n| where DeviceAction in~ ('deny', 'drop', 'blocked')\n| summarize Ports=dcount(DestinationPort) by SourceIP, DestinationIP\n| where Ports >= 20"),
 ("Payroll app brute force", "High", "CredentialAccess", "T1110", [(*IP, "SrcIp"), (*ACC, "User")],
  "PayrollApp\n| where Result == 'fail'\n| summarize Failures=count() by SrcIp, User\n| where Failures >= 10"),
]
root = pathlib.Path(__file__).resolve().parent.parent
resources = []
for name, sev, tactic, tech, entities, query in RULES:
    (root / "kql" / (name.lower().replace(" ", "_") + ".kql")).write_text(query + "\n")
    rid = str(uuid.uuid5(uuid.NAMESPACE_DNS, name))
    resources.append({
        "type": "Microsoft.OperationalInsights/workspaces/providers/alertRules",
        "apiVersion": "2023-02-01",
        "name": f"[concat(parameters('workspace'), '/Microsoft.SecurityInsights/{rid}')]",
        "kind": "Scheduled",
        "properties": {
            "displayName": f"LAB - {name}", "enabled": True, "severity": sev, "query": query,
            "queryFrequency": "PT5M", "queryPeriod": "PT15M",
            "triggerOperator": "GreaterThan", "triggerThreshold": 0,
            "suppressionEnabled": False, "suppressionDuration": "PT1H",
            "tactics": [tactic], "techniques": [tech],
            "entityMappings": [{"entityType": t, "fieldMappings": [{"identifier": i, "columnName": c}]}
                               for t, i, c in entities],
        }})
template = {"$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentTemplate.json#",
            "contentVersion": "1.0.0.0", "parameters": {"workspace": {"type": "string"}},
            "resources": resources}
(root / "scripts" / "rules.json").write_text(json.dumps(template, indent=2))
print(len(resources), "rules")
