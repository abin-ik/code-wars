#Write an algorithm that takes an array and moves all of the zeros to the end, 
# preserving the order of the other elements.

#move_zeros([1, 0, 1, 2, 0, 1, 3]) # returns [1, 1, 2, 1, 3, 0, 0]

def move_zeros(l):
    c=[i for i in l if i == 0]
    l1=[i for i in l if i!= 0]
    l1=l1+c
    return l1
    
print(move_zeros([1,2,0,5,7,0]))