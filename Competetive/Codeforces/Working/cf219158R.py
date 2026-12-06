x = int(input())
year = x//365
x = x%365
month = x//30
x = x%30
print(f"{year} years\n{month} months\n{x} days")