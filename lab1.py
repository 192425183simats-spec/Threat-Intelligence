
def identify_threat_area(scenario):
    scenario = scenario.lower()

    if any(word in scenario for word in ["bank", "banking", "transaction", "credit card"]):
        return "Banking Fraud Prevention"

    elif any(word in scenario for word in ["hospital", "healthcare", "patient", "medical"]):
        return "Healthcare Data Protection"

    elif any(word in scenario for word in ["e-commerce", "online shopping", "retail", "customer orders"]):
        return "E-Commerce Fraud Prevention"

    elif any(word in scenario for word in ["school", "college", "university", "education"]):
        return "Educational Data Protection"

    elif any(word in scenario for word in ["government", "public sector"]):
        return "Government Cybersecurity"

    else:
        return "General Cyber Threat Intelligence"


scenario = input("Enter a business scenario: ")

result = identify_threat_area(scenario)

print("\nBusiness Scenario:", scenario)
print("Threat Intelligence Application Area:", result)
