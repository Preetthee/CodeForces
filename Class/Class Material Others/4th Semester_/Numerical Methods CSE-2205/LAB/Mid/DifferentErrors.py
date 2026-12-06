def calculate_errors(true_value, approx_value):
    # Absolute Error
    absolute_error = abs(true_value - approx_value)
    
    # Relative Error
    relative_error = absolute_error / abs(true_value)
    
    # True Percent Relative Error
    percent_relative_error = relative_error * 100
    
    return absolute_error, relative_error, percent_relative_error


true_value = 4.1204     # True value 
approx_value = 4.12     # Approximation

ae, re, pre = calculate_errors(true_value, approx_value)

print(f"Absolute Error: {ae:.4f}")
print(f"Relative Error: {re:.4f}")
print(f"True Percent Relative Error: {pre:.4f}%")
