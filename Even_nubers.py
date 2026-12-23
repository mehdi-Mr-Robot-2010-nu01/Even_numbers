def number_of_evens(nums):
    def is_even(n):
        return (n % 2 == 0)
        
    count = 0
    for n in nums :
        if is_even(n):
            count += 1
    return count
        
count = number_of_evens([2, 4, 6, 8, 10, 7, 3, 11, 19])
print(count)