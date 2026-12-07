
# ==========================================
# PYTHON ASSIGNMENT - ALL 4 PROBLEMS
# ==========================================


# PROBLEM 1: E-COMMERCE INVENTORY DISPATCH

print("\n===== PROBLEM 1: INVENTORY DISPATCH =====")

total_packages = 143
batch_size = 15

# Calculate full trips and leftover packages
full_trips = total_packages // batch_size
leftover_packages = total_packages % batch_size

print("Total Packages:", total_packages)
print("Full Delivery Trips:", full_trips)
print("Leftover Packages:", leftover_packages)


# PROBLEM 2: API PAYLOAD PRICING AND TAX

print("\n===== PROBLEM 2: CHECKOUT AND VAT =====")

license_quantity = 4
unit_price = 18500
handling_fee = 1200
vat_multiplier = 1.075

# Calculate subtotal
subtotal = license_quantity * unit_price

# Add handling fee
gross_subtotal = subtotal + handling_fee

# Apply VAT
final_payable = float(gross_subtotal * vat_multiplier)

print("Number of Licenses:", license_quantity)
print("Unit Price: N", unit_price)
print("Subtotal: N", subtotal)
print("Handling Fee: N", handling_fee)
print("VAT Multiplier:", vat_multiplier)
print("Final Amount Payable: N", final_payable)


# PROBLEM 3: INFRASTRUCTURE RESOURCE SCALING

print("\n===== PROBLEM 3: AI RESOURCE SCALING =====")

initial_load = 2500
growth_factor = 2
scaling_cycles = 5

# Calculate growth scale factor using exponentiation
scale_factor = growth_factor ** scaling_cycles

# Calculate final projected traffic
final_load = initial_load * scale_factor

print("Initial Request Load:", initial_load)
print("Growth Factor:", growth_factor)
print("Scaling Cycles:", scaling_cycles)
print("Growth Scale Factor:", scale_factor)
print("Final Projected Load:", final_load, "requests per minute")


# PROBLEM 4: MULTI-STEP REPL PIPELINE

print("\n===== PROBLEM 4: REPL MEMORY CALCULATION =====")

# Perform the calculations using variables
base_sum = 4500 + 3200
multiplied_result = base_sum * 3
subtracted_result = multiplied_result - 1500

# Store the final result
final_balance = subtracted_result

print("Initial Sum:", base_sum)
print("After Multiplication:", multiplied_result)
print("After Subtraction:", subtracted_result)
print("Final Balance:", final_balance)
