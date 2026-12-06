X, Y = map(int, input().split())

CQ = 4.00
XS = 4.50
XB = 5.00
TS = 2.00
R = 1.50

if X == 1:
    print("Total: R$ {:.2f}".format(Y * CQ))
elif X == 2:
    print("Total: R$ {:.2f}".format(Y * XS))
elif X == 3:
    print("Total: R$ {:.2f}".format(Y * XB))
elif X == 4:
    print("Total: R$ {:.2f}".format(Y * TS))
else:
    print("Total: R$ {:.2f}".format(Y * R))