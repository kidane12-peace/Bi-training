# Branch deposit values
april_deposit = 150000000
may_deposit = 165000000

# Calculate deposit growth
growth = may_deposit - april_deposit

# Calculate growth percentage
growth_percentage = (growth / april_deposit) * 100

# Display results
print("April Deposit:", april_deposit)
print("May Deposit:", may_deposit)
print("Deposit Growth:", growth)
print("Growth Percentage:", round(growth_percentage, 2), "%")
