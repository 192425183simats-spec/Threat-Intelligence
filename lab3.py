
document = input("Enter security policy document:\n").lower()

requirements = {
    "Scope": ["scope", "applies to"],
    "Roles and Responsibilities": ["roles", "responsibilities"],
    "Enforcement": ["enforcement", "disciplinary action"],
    "Review Cycle": ["review cycle", "review annually"],
    "Approval Authority": ["approved by", "approval authority"]
}

missing = []

for element, keywords in requirements.items():
    if any(word in document for word in keywords):
        print(element, ": Present")
    else:
        print(element, ": Missing")
        missing.append(element)

print("\nMissing Governance Elements:")

if missing:
    for item in missing:
        print("-", item)
else:
    print("All required elements are present.")
