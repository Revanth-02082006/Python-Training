list=[101, 105, 102, 105, 103, 101]
updated=[]
for i in list:
    if i not in updated:
        updated.append(i)
print(updated)