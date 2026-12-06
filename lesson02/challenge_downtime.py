# challenge_downtime.py: cost of machine downtime

downtime_minutes = float(input("Downtime minutes: "))
cost_per_hour = float(input("Cost per hour: "))

downtime_hours = downtime_minutes / 60
total_cost = downtime_hours * cost_per_hour

print(f"Downtime cost: ${total_cost:,.2f}")
