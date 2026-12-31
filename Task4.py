lst=[]
def add():
    n=input().strip().lower()
    if n not in lst: lst.append(n); print(f"Add {n} -> Added")
    else: print("Already exists")
def removee():
    n=input().strip().lower()
    if n in lst: print(f"Remove {n} -> Removed"); lst.remove(n)
    else: print(f"{n}, is not available in the inventory")
def searchh():
    n=input().strip().lower()
    if n in lst: print(f"{n} is found")
    else: print(f"{n}, is not available in the inventory")
def display():
    if lst!=False: print("Displaying all the items present in the inventory",lst)
    else: print("There are currently no items available in the inventory")
def exitt():
    print("Fine. Done with the work")
    
while(True):
    p=int(input())
    if(p==1): add()
    if(p==2): removee()
    if(p==3): searchh()
    if(p==4): display()
    if(p==5): exitt(); break

