import requests
import socket
from urllib.parse import urlparse

print("Simple Cyber Security Scanner")

# taking input
url = input("Enter website URL (with http/https): ")

# ------------------ website info ------------------
print("\nChecking website info...")

try:
    res = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    
    print("\nStatus Code:", res.status_code)
    print("Server Used:", res.headers.get('Server'))
    print("Type of Content:", res.headers.get('Content-Type'))

except:
    print("Unable to connect to the website")
    exit()

# ------------------ port scanning ------------------
print("\nScanning some common ports...")

parsed = urlparse(url)
host = parsed.netloc

ports = [80, 443, 21, 22]

for p in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        result = s.connect_ex((host, p))
        
        if result == 0:
            print(f"Port {p} is open")
        else:
            print(f"Port {p} is closed")
    
    except:
        print(f"Error checking port {p}")
    
    s.close()

# ------------------ security headers ------------------
print("\nChecking basic security headers...")

sec_headers = ["X-Frame-Options", "Content-Security-Policy", "Strict-Transport-Security"]

for h in sec_headers:
    if h in res.headers:
        print(h, "is present")
    else:
        print(h, "is missing")

# ------------------ basic vulnerability test ------------------
print("\nRunning a simple test...")

test_url = url + "?test=1'"

try:
    test_res = requests.get(test_url, headers={"User-Agent": "Mozilla/5.0"})
    
    if "error" in test_res.text.lower():
        print("Website might be vulnerable (needs checking)")
    else:
        print("No obvious issue found")

except:
    print("Test could not be completed")