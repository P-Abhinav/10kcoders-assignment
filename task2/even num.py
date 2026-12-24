def even(n,m):
    result=[]
    count=0
    for i in range(n,m+1):
        if i%2==0:
            result.append(i)
            count=count+1
    print(result)
    print(count)
print(even(10,20))