List=[12, 7, 9, 20, 5, 8]
even=0
odd=0
for L in List:
    if L%2==0:
        even=even+1
    else:
        odd=odd+1
print("Even:",even)
print("Odd:",odd)