print("Car Diagnosis Expert System")

engine = input("Is engine starting? (yes/no): ")
fuel = input("Is fuel available? (yes/no): ")
battery = input("Is battery OK? (yes/no): ")
overheat = input("Is engine overheating? (yes/no): ")
noise = input("Is there strange noise? (yes/no): ")
tire = input("Is tire punctured? (yes/no): ")
brake = input("Are brakes working? (yes/no): ")

print("\n--- Diagnosis ---")

# Engine related rules
if engine == "no" and fuel == "no":
    print("Solution: Fill fuel")
elif engine == "no" and battery == "no":
    print("Solution: Charge battery")
elif engine == "no":
    print("Solution: Check starter motor")

# Other rules
elif overheat == "yes":
    print("Solution: Check coolant level")
elif noise == "yes":
    print("Solution: Check engine oil")
elif tire == "yes":
    print("Solution: Replace tire")
elif brake == "no":
    print("Solution: Check brake system")
else:
    print("Car is working fine")