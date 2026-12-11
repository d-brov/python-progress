name = input("Hello. Enter your name here: ").strip().title()
session = {
    "skater": name,
    "jumps": [],        
    "angles": []
}
for i in range(1, 5):
    jump_type = input(f"Enter jump {i}: ").strip().upper()
    knee_angle = int(input(f"Enter jump {i} knee angle: "))
    attempt = (jump_type, knee_angle)
    jumps, angles = attempt
    session["jumps"].append(jumps)
    session["angles"].append(angles)

unique = set(session["jumps"])
session["unique_count"] = len(unique)
triples = [triple for triple in session["jumps"] if triple.startswith("3")]

average_angle = sum(session["angles"]) / len(session["angles"])

if average_angle < 110:
    session["injury_risk"] = "HIGH RISK (Watch knee!)"
else:
    session["injury_risk"] = "LOW RISK (Safe landings)"

print("\n=== FINAL REPORT ===")
for k, v in session.items():
    print(f"{k}: {v}")
print(f"Unique jumps: {unique}")
print(f"Triple jumps attempted: {triples}")
