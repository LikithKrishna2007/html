print("new output")
list=[1,2]
list2=[]
for i in list:
    for j in list:
        if(i!=j):
            list2.append([i,j])
print(list2)



print("new output")
list=[3,4]
list2=[]
for i in list:
    for j in list:
        if(i!=j):
            list2.append([i*2,j*2])
print(list2)



print("new output")
list=[3,4]
list2=[list[0]*2,list[1]*2]
list3=[]
for i in list2:
    for j in list2:
        if(i!=j):
            list3.append([i,j])
print(list3)


print("new output")
list=[1,2,3]
list2=[]
for i in list:
    for j in list:
        for k in list:
            if(i!=j & i!=k & k!=i):
             list2.append([i,j])
print(list2)


list4=[1,3,3,4,2,1,2]
set2=set(list4)
print(set2)
list6=sorted(set2)
print(list6)
total=sum(list4)
print("total is:",total)