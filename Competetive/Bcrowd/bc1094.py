x = int(input())
total,rabbit,rat,frog = 0,0,0,0
for i in range(x):
    t = input()
    if "C" in t:
        t = t.replace(" C", "")
        t = int(t)
        total+=t
        rabbit+=t
    elif "R" in t:
        t = t.replace(" R", "")
        t = int(t)
        total+=t
        rat+=t
    elif "S" in t:
        t = t.replace(" S", "")
        t = int(t)
        total+=t
        frog+=t
rabbitP = (rabbit/total)*100
ratP = (rat/total)*100
frogP = (frog/total)*100
print(f"Total: {total} cobaias\nTotal de coelhos: {rabbit}\nTotal de ratos: {rat}\nTotal de sapos: {frog}\nPercentual de coelhos: {rabbitP:.2f} %\nPercentual de ratos: {ratP:.2f} %\nPercentual de sapos: {frogP:.2f} %")