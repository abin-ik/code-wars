def solution(number):
    t=0
    for i in range(number):
        if i%3==0 or i%5==0:
            #print(i)
            t=t+i
    print(t)
print(solution(10))