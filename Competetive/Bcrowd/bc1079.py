x = int(input())
avs = ""
for i in range(x):
    x,y,z = map(float, input().split())
    av = (x*2+y*3+z*5)/(2+3+5)
    av = str(f"{av:.1f}")
    avs = avs + av + "\n"
print(f"{avs[:-1]}")