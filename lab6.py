
from urllib.parse import urlparse
import ipaddress

url = input("Enter URL: ")

parsed = urlparse(url if "://" in url else "https://" + url)
domain = parsed.hostname or ""

suspicious_keywords = [
    "login", "verify", "password",
    "bank", "secure", "update"
]

warnings = []

# Check suspicious keywords
if any(word in url.lower() for word in suspicious_keywords):
    warnings.append("Suspicious keyword found")

# Check IP-based domain
try:
    ipaddress.ip_address(domain)
    warnings.append("IP-based domain detected")
except ValueError:
    pass

# Check excessive subdomains
if len(domain.split(".")) > 3:
    warnings.append("Excessive subdomains detected")

# Display result
if warnings:
    print("\nWarning: Suspicious URL detected!")
    for warning in warnings:
        print("-", warning)
else:
    print("\nNo common phishing indicators detected.")

