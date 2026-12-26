"""Append synthetic payroll application logins."""
import datetime as dt, random
PATH = "/var/log/payroll/app.log"
def line(user, ip, result):
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return f"{now} app=payroll user={user} src={ip} action=login result={result}\n"
with open(PATH, "a") as f:
    for _ in range(20):
        f.write(line(random.choice(["asha", "ravi", "meera"]), "10.0.0.20", "success"))
    for _ in range(15):
        f.write(line("admin", "203.0.113.77", "fail"))
print("written")
