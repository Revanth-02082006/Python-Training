py=["Asha", "Ravi", "Meena", "Karan"]
ai=["Meena", "Divya", "Ravi"]
common=[]
for i in py:
    if i in ai:
        common.append(i)
print(common)