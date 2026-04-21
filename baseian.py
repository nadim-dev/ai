print("Bayesian Belief Network - Step by Step Calculation")

# Input from user
P_A = float(input("Enter Prior Probability P(A): "))
P_B_given_A = float(input("Enter Conditional Probability P(B|A): "))
P_B = float(input("Enter Probability P(B): "))

# Step 1: Show given values
print("\n--- Step 1: Given Values ---")
print("P(A) =", P_A)
print("P(B|A) =", P_B_given_A)
print("P(B) =", P_B)

# Step 2: Calculate numerator
numerator = P_B_given_A * P_A
print("\n--- Step 2: Calculate Numerator ---")
print("P(B|A) * P(A) =", numerator)

# Step 3: Apply Bayes Theorem
P_A_given_B = numerator / P_B
print("\n--- Step 3: Apply Bayes Theorem ---")
print("P(A|B) = (P(B|A) * P(A)) / P(B)")

# Step 4: Final Result
print("\n--- Final Result ---")
print("Posterior Probability P(A|B) =", P_A_given_B)