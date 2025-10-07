def sum_dig_pow(a, b): # range(a, b + 1) will be studied by the function
    l=0
    k=0
    l2=[]

    for i in range(a,b+1):
        x = [ int(m) for m in str(i)]
        for j in x :
            k=k+1
            l = l + j**k
            if i == l:
                l2.append(i)
        k =0
        l=0
    return l2
print(sum_dig_pow(1,100))


