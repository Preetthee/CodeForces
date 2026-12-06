x = input()
if x.isalpha():
    if x.isupper():
        print("ALPHA\nIS CAPITAL")
    elif x.islower():
        print("ALPHA\nIS SMALL")
else:
    print("IS DIGIT")