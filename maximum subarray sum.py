#The maximum sum subarray problem consists in finding the maximum sum of a contiguous subsequence in an array or list of integers:

#For example:

#Input: [-2, 1, -3, 4, -1, 2, 1, -5, 4]
#Output: 6 (Sum of [4, -1, 2, 1])
#Easy case is when the list is made up of only positive numbers and the maximum sum is the sum of the whole array. 
# If the list is made up of only negative numbers, return 0 instead.
#  Your solution should be fast, it will be tested on very large arrays so slow solutions will time out.

#Empty list is considered to have zero greatest sum. Note that the empty list or array is also a valid sublist/subarray.


def max_sequence(num):
    
    max_sum=0
    current_sum = 0
    start = 0
    end = 0
    temp_start=0

    if all(x<0 for x in num):
        return 0
    else:
    
        for i in range(len(num)):
            current_sum += num[i]
            if current_sum<0:
                current_sum=0
                temp_start = i + 1
            elif current_sum>max_sum:
                max_sum = current_sum
                start = temp_start
                end = i
        return f"{max_sum} (Sum of {num[start : end+1]})"


print(max_sequence([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(max_sequence([-2]))