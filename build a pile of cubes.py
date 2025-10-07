def find_nb(m):
    n=0
    i = 0
    while n < m:
        i += 1
        n += i**3
        if n == m:
            return i
    return -1
        

print(find_nb(91716553919377))
print(find_nb(4183059834009))
