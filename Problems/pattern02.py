nums = [2, 4, 5, 7, 6, 8, -5]
n = len(nums)
k = 3

# Naive Approach - O(n)
my_list = []
for i in range(n-k+1):
    cur_sum = 0
    for j in range(i, k+i):
        cur_sum += nums[j]
    my_list.append(cur_sum)
print(my_list)


# nums = [2, 4, 5, 7, 6, 8]
# Sliding Window - O(n)
my_list = []
cur_sum = sum(nums[:k])
my_list.append(cur_sum)
for i in range(n-k):
    cur_sum = cur_sum - nums[i] + nums[k+i]
    my_list.append(cur_sum)
print(my_list)