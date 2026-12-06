n = int(input())
output = ""
for i in range(n):
    x,y = map(int, input().split())
    num = [x,y]
    num.sort()
    x,y = num
    oddnum = 0
    for odd in range(x+1,y):
        if odd%2 != 0:
            oddnum+=odd
    output+=f"{oddnum}\n"
print(output[:-1])  