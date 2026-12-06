a = input()
a = list(map(int, a.replace('+', ' ').split()))
a.sort()
print('+'.join(map(str, a)))