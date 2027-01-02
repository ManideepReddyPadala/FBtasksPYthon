
def validate_scores(Marks):
    for i,j in Marks.items():
        if j<0 or j>100 or isinstance(j,int)==False:
            print(f"Invalid marks for {i}")
            Marks.pop(i)
    if Marks==False:
        print("Marks sheet is empty")
    return 
def calculate_total(hey):
    tot=0
    for i in hey.values():
        tot+=i
    return tot
def calculate_average(hehe,haha):
    avg=hehe/len(haha)
    return round(avg,2)
def reporting_grade(huhu,jaja):
    grad=list(jaja.items())
    for index, (key,value) in enumerate(grad):
        if huhu>=value:
            print("Grade:", key)
            if 0!=index!=3:
                print(f"Boundaries: {grad[index][0]}->{grad[index][1]}: {huhu} : {grad[index-1][0]}->{grad[index-1][1]} \n")
            else:
                print(f"Boundaries: {grad[index][0]}->{grad[index][1]} \n")
            break
gr={"A":80,"B":60,"C":40,"D":0}
m={"Maths":80,"English":75,"Science":85}
n={'Maths':39,'English':83,'Science':77}
print("Progress Report of m")
validate_scores(m)
finall=calculate_total(m)
print("Total: ",finall)
averagee=calculate_average(finall,m)
print("Average: ",averagee)
reporting_grade(averagee,gr)
print("Progress Report of n")
validate_scores(n)
finalll=calculate_total(n)
print("Total: ",finalll)
averageee=calculate_average(finalll,n)
print("Average: ",averageee)
reporting_grade(averageee,gr)