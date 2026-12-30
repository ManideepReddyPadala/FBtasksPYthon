lst=[120, 250, 130, 100]
def total():
    cnt=0
    for i in lst:
        cnt+=1
        print(f"Day {cnt}: {i}")
def average():
    tot=cnt=0
    for i in lst:
        cnt+=1
        tot+=i
    if cnt==0:
        print("Empty list: No sales recorded")
    print(f"total: {tot}")
    avg=tot/cnt
    print(f"average: {avg:.2f}")
whil="1"
while(whil):
    whil=input()
    if whil=='1': print('Sales summary')
    if whil=="2": total()
    if whil=="3": average()
    if whil=="4": print("User exited"); break





    

    

