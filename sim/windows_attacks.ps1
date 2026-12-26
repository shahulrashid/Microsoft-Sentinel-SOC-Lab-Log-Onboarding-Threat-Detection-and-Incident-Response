# Run as Administrator on YOUR lab VM only.
auditpol /set /subcategory:"Process Creation" /success:enable
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit" /v ProcessCreationIncludeCmdLine_Enabled /t REG_DWORD /d 1 /f
# 1. Failed logons (4625)
1..12 | ForEach-Object { net use \\127.0.0.1\IPC$ /user:fakeuser "WrongPass$_" 2>$null }
# 2. New local admin (4720, 4732), removed again afterwards
$p = "Lab!" + [guid]::NewGuid().ToString("N").Substring(0,10)
net user labintruder $p /add
net localgroup administrators labintruder /add
Start-Sleep 5
net user labintruder /delete
# 3. Harmless encoded PowerShell (4688)
$cmd = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes('Write-Output "lab test"'))
powershell.exe -EncodedCommand $cmd
