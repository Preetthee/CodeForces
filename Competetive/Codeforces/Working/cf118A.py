x = input()
x = x.upper()
Vowels = "AEIOUY"
for Vowel in Vowels:
    x = x.replace(f"{Vowel}","")
x = x.swapcase()
x = ".".join(x)
print(f".{x}")