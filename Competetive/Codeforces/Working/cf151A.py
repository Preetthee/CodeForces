n,k,l,c,d,p,nl,np = map(int,input().split())
num = int(k*l)/nl,int(c*d),int(p/np)
num = sorted(num)
x,y,z = num
print()
print(f"{x//n:.0f}")