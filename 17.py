List=[10, 15, 22, 7, 8, 9 ]
even=[]
odd=[]
for i in List:
    if i%2==0:
        even.append(i)
    elif i%2!=0:
        odd.append(i)

print("Even list:",even)
print("Odd list:",odd)