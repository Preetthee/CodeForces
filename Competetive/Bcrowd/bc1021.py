money = float(input())
money = round(money * 100)
hundred = int(money // 10000)
money %= 10000
fifty = money // 5000
money %= 5000
twenty = money // 2000
money %= 2000
ten = money // 1000
money %= 1000
five = money // 500
money %= 500
two = money // 200
money %= 200
one = money // 100
money %= 100
fifty_cents = money // 50
money %= 50
twenty_five_cents = money // 25
money %= 25
ten_cents = money // 10
money %= 10
five_cents = money // 5
money %= 5
one_cent = money // 1
print("NOTAS:")
print(f"{hundred} nota(s) de R$ 100.00\n{fifty} nota(s) de R$ 50.00\n{twenty} nota(s) de R$ 20.00\n{ten} nota(s) de R$ 10.00\n{five} nota(s) de R$ 5.00\n{two} nota(s) de R$ 2.00")
print("MOEDAS:")
print(f"{one} moeda(s) de R$ 1.00\n{fifty_cents} moeda(s) de R$ 0.50\n{twenty_five_cents} moeda(s) de R$ 0.25\n{ten_cents} moeda(s) de R$ 0.10\n{five_cents} moeda(s) de R$ 0.05\n{one_cent} moeda(s) de R$ 0.01")