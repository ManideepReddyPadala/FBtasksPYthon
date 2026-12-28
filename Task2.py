q,u=map(int,input().split())
st=q*u
if (st>1000):
    st*=0.9
print(f"the sub total is: {st:.2f}")