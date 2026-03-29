from collections import Counter
def find_majority(nums):
    count = Counter(nums)
    return max(count, key=count.get)

def find_majority(nums):
    count = Counter(nums)
    return count.most_common(1)[0][0]

def find_majority(nums):
    count = {}
    for num in nums:
        count[num] = count.get(num, 0) + 1
    majority = None
    max_count = 0
    for num, freq in count.items():
        if freq > max_count:
            max_count = freq
            majority = num
    return majority

result = find_majority([2,2,1,1,1,2,2])
print(result)

# I think a good problem. Maybe a little too easy if you can use Counter?
# That said, it's pretty straightforward anyway - you can just find the most common
# element in the array


# Given an array nums of size n, return the majority element.
# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.
# Example 1:
# Input: nums = [3,2,3]
# Output: 3

# Example 2:
# Input: nums = [2,2,1,1,1,2,2]
# Output: 2
# Constraints:
# n == nums.length
# 1 <= n <= 5 * 104
# -109 <= nums[i] <= 109
# The input is generated such that a majority element will exist in the array.