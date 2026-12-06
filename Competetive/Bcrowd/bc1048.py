salary = float(input())
if salary <= 400:
    rate = 15
    salaryN = salary+((salary/100)*rate)
elif salary <= 800:
    rate = 12
    salaryN = salary+((salary/100)*rate)
elif salary <= 1200:
    rate = 10
    salaryN = salary+((salary/100)*rate)
elif salary <= 2000:
    rate = 7
    salaryN = salary+((salary/100)*rate)
elif salary > 2000:
    rate = 4
    salaryN = salary+((salary/100)*rate)
print(f"Novo salario: {salaryN:.2f}\nReajuste ganho: {(salaryN-salary):.2f}\nEm percentual: {rate} %")