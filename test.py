import math
#s = f"3141592653589793115997963468544"
#print(s)
#314159265358979323846264338327
#3141592653589793115997963468544
#n = "3434"
# for i in n:
#     print(i)
# n =  "477444"
# print(set(n)[1])
# n = "VA"
# n = sorted(n)
# print(n)
#print("0\n""0\n""0\n")
# d = 0
# s = 0
# s = d
# print(s)
# import math
# a,b = 24,6
# gcd = math.gcd(a,b)
# print(gcd)
# a, b = 399603090, 123123213213132
# while b: a, b = b, a % b
# print(abs(a))
# import math
# n = 399_603_090
# log_fact = math.lgamma(n + 1)
# print(f"log(n!) = {log_fact}")
# s = "Fox was riding a bus"
# print(s[:int(len(s)/2)])
# print(math.log(35,33940307968))
# print(abs(0-0))
# s = "ba"
# print(f"{s[-1]}{s[1:-1:]}{s[0]}")
# print("".join(sorted(ns)))
#ccdeefoors scdeefoorsc
# s = "abcd"
# n = s
# s = s*2
# print(s,n)
# import sys
# sys.set_int_max_str_digits(50000000)

# t1, t2, n = map(int, input().split())
# arr = [0]*(n+2)
# arr[0] = t1
# arr[1] = t2

# for i in range(2, n):
#     arr[i] = arr[i-2] + (arr[i-1] * arr[i-1])
# print(arr[n-1])
# s = [1,4,13,6,8,5,3,5]
# s.pop(s.index(max(s)))
# print(s)
# s = "1243001102000"
# s = s.replace("0","")
# print(s)
# m = [1,2]
# m[1] = m[1]+1
# print(m)

# s = "amanda"
# s = s[:2] + s[2 + 1:]
# print(s)

# s = "amanda"
# s = s.replace(s[2],"")
# print(s)

# print(5//4)
# s = "abcdef"
# print(s[3:])
# a = False
# for i in range(len(s)):
#         if s[i]=="h":
#             s = s[i:]
#         print(s)
#         if s[i]=="e":
#             s = s[i:]
#         print(s)
#         if s[i]=="l":
#             s = s[i:]
#         print(s)
#         if s[i]=="o":
#             s = s[i:]
#         print(s)

# arr = list(map(int, input().split()))

# print()

# s1 = "helo"
# s2 = s1[1:]
# print(s2)



n = int(input())
arr = list(map(int, input().split()))
s = sm = arr[0]
for i in range(1, len(arr)):
    if arr[i] > s + arr[i]:
        s = arr[i]
    else:
        s = s + arr[i]

    if s > sm:
        sm = s
print(sm)

