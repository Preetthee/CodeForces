out = ""
while True:
    x = int(input())
    if x == 2002:
        break
    elif x != 2002:
        out += "Senha Invalida\n"
    elif x == 2002:
        out += "Acesso Permitido\n"
print(out + "Acesso Permitido")