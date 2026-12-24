def receives_two_counts(n,m):
    even=[]
    odd=[]
    for i in range(n,m+1):
        if i%2==0:
            even.append(i)
        else:
            odd.append(i)
    return even,odd
print(receives_two_counts(10,20))
  
