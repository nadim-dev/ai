# Water Jug Problem (4-gallon & 3-gallon)

CAP_A = 4   # capacity of 4-gallon jug
CAP_B = 3   # capacity of 3-gallon jug

A, B = 0, 0   # initial state (both jugs empty)
step = 0

# Function to display current state
def show():
    print(f"Step {step}: 4-gallon = {A}, 3-gallon = {B}")

# Initial state
show()

# Step 1: Fill 3-gallon jug completely
step += 1
B = CAP_B
show()

# Step 2: Pour water from 3-gallon jug to 4-gallon jug
step += 1
pour = min(B, CAP_A - A)   # pour only possible amount
A += pour
B -= pour
show()

# Step 3: Fill 3-gallon jug again
step += 1
B = CAP_B
show()

# Step 4: Pour again into 4-gallon jug until it is full
step += 1
pour = min(B, CAP_A - A)
A += pour
B -= pour
show()

# Step 5: Empty 4-gallon jug
step += 1
A = 0
show()

# Step 6: Pour remaining water from 3-gallon jug to 4-gallon jug
step += 1
pour = min(B, CAP_A - A)
A += pour
B -= pour
show()

# Final result
print("\nResult: Exactly 2 gallons in the 4-gallon jug")