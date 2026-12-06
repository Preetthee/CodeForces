x,y,z = map(int, input().split())
a,b,c = x,y,z
numbers = [x,y,z]
numbers.sort()
x,y,z = numbers
print(f"{x}\n{y}\n{z}\n\n{a}\n{b}\n{c}")