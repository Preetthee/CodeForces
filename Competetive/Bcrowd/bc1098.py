j1, j2, j3 = 10,20,30
print("I=0 J=1\nI=0 J=2\nI=0 J=3")
for i in range(0,19,2):
    j1+=2
    j2+=2
    j3+=2
    i+=2
    if j1%10 == 0 and j2%10 == 0 and j3%10 == 0:
        print(f"I={i/10:.0f} J={j1/10:.0f}")
        print(f"I={i/10:.0f} J={j2/10:.0f}")
        print(f"I={i/10:.0f} J={j3/10:.0f}")
    else:
        print(f"I={i/10} J={j1/10}")
        print(f"I={i/10} J={j2/10}")
        print(f"I={i/10} J={j3/10}")