print("AI Planning - Spare Tire Problem (Structured Plan)")

# Initial State
flat_tire = "axle"
spare_tire = "trunk"
tools = "trunk"
car = "ground"

print("\n--- Initial State ---")
print("Flat Tire:", flat_tire)
print("Spare Tire:", spare_tire)
print("Tools:", tools)
print("Car:", car)

print("\n--- Planning Execution ---")

steps = [
    "Step 1: Open trunk",
    "Step 2: Take spare tire from trunk",
    "Step 3: Take tools (jack & wrench)",
    "Step 4: Loosen nuts of flat tire",
    "Step 5: Lift car using jack",
    "Step 6: Remove flat tire",
    "Step 7: Mount spare tire on axle",
    "Step 8: Tighten nuts",
    "Step 9: Lower the car",
    "Step 10: Close trunk"
]

for step in steps:
    print(step)

# Update Final State
flat_tire = "ground"
spare_tire = "axle"
tools = "ground"

print("\n--- Goal State ---")
print("Flat Tire:", flat_tire)
print("Spare Tire:", spare_tire)
print("Tools:", tools)
print("Car:", car)

if spare_tire == "axle" and flat_tire == "ground":
    print("\nGoal Achieved: Tire replaced successfully")
else:
    print("\nGoal Not Achieved")