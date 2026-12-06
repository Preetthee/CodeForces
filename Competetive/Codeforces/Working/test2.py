def calculate_errors(tv, cv):
    ea = abs(tv - cv)
    ep = (ea / tv) * 100 if tv != 0 else 0
    return ea, ep

try:
    true_baseline = float(input("Enter True (Exact) Value: "))
    solver_output = float(input("Enter Calculated (Solver) Value: "))
    absolute, percentage = calculate_errors(true_baseline, solver_output)
    print(f"\n--- Error Report ---")
    print(f"Absolute Error:   {round(absolute, 4)}")
    print(f"Percentage Error: {round(percentage, 2)}%")

except ValueError:
    print("\nError: Please enter valid numerical numbers.")