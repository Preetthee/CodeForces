a,b = map(int, input().split())
if a>b:
    time = (24-a)+b
elif a<b:
    time = b-a
elif a==b:
    time = 24
print(f"O JOGO DUROU {time} HORA(S)")