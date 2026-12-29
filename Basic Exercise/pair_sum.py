# Function to check if there exists a pair in the list whose sum is equal to the given value 'k'

def check_sum(nums, k) :
    for i in range(len(nums)) :
        for j in range(i+1, len(nums)) :
            if (nums[i] + nums[j] == k) :
                return True
    return False


print(check_sum([1, 5, 7, 9, 3], 8))