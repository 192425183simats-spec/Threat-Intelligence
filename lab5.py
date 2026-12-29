
description = input("Enter threat report description: ").lower()
audience = input("Enter intended audience: ").lower()

strategic = ["policy", "business", "long-term", "management",
             "risk", "investment", "leadership"]

tactical = ["attacker", "technique", "mitre", "campaign",
            "vulnerability", "security team"]

operational = ["ip address", "malware", "incident", "attack",
               "malicious url", "alert", "soc"]

if any(word in description or word in audience for word in strategic):
    result = "Strategic Intelligence"

elif any(word in description or word in audience for word in tactical):
    result = "Tactical Intelligence"

elif any(word in description or word in audience for word in operational):
    result = "Operational Intelligence"

else:
    result = "Classification not identified"

print("\nThreat Intelligence Classification:", result)
