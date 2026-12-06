numbers = map(int, input().split())
count = 0
for number in numbers:
   
    if number >= 10:
        count+=1
print(f"{count}")