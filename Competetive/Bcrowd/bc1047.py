a,b,c,d = map(int, input().split())
start = (a*60)+b
end = (c*60)+d
if start>end:
    time = ((24*60)-start)+end
elif start<end:
    time = end-start
elif start==end:
    time = (24*60)
hours = int(time/60)
minutes = time%60
print(f"O JOGO DUROU {hours} HORA(S) E {minutes} MINUTO(S)")