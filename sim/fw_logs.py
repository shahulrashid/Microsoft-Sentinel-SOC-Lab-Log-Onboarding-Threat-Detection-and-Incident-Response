"""Send synthetic Palo Alto / Fortinet CEF events to the local syslog daemon."""
import random, socket, sys, time
HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

def send(vendor, product, act, src, dst, port):
    stamp = time.strftime("%b %d %H:%M:%S")
    cef = (f"CEF:0|{vendor}|{product}|1.0|100|traffic|3|"
           f"src={src} dst={dst} dpt={port} proto=TCP act={act}")
    s.sendto(f"<165>{stamp} labfw {cef}".encode(), (HOST, 514))
    time.sleep(0.02)

for _ in range(100):   # normal traffic
    v, p = random.choice([("Palo Alto Networks", "PAN-OS"), ("Fortinet", "Fortigate")])
    send(v, p, "allow", f"10.0.0.{random.randint(2,50)}", "198.51.100.10", random.choice([80, 443, 53]))
for port in range(20, 80):   # port scan
    send("Palo Alto Networks", "PAN-OS", "deny", "203.0.113.66", "10.0.0.5", port)
print("sent 160 events")
