from typing import List

def maximumSubarraySum(nums: List[int], k: int) -> int:
    max_sum = 0
    curr_sum = 0
    freq = {}
    
    for i in range(len(nums)):
        val = nums[i]
        curr_sum += val
        freq[val] = freq.get(val, 0) + 1
        
        if i >= k:
            left_val = nums[i - k]
            curr_sum -= left_val
            freq[left_val] -= 1
            if freq[left_val] == 0:
                del freq[left_val]
        
        if i >= k - 1 and len(freq) == k:
            max_sum = max(max_sum, curr_sum)
            
    return max_sum

print(maximumSubarraySum(nums=[1, 5, 4, 2, 9, 9, 9], k=3))
# Output: 15