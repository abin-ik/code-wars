def sum_dig_pow(a, b):
    return [i for i in range(a, b+1) if i == sum(int(d)**len(str(i)) for d in str(i))]

print(sum_dig_pow(1, 100))
