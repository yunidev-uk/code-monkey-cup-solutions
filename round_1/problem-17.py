# Trick
def contains_duplicates(arr):
    return len(set(arr)) != len(arr)

# Standard solution
def contains_duplicates(arr):
    seen = set()
    for num in arr:
        if num in seen:
            return True
        seen.add(num)
    return False

# If you don't know what a set is
def contains_duplicates(arr):
    for num in arr:
        count = 0
        for other in arr:
            if num == other:
                count += 1
        if count > 1:
            return True
    return False

result = contains_duplicates([1, 2, 3, 4, 5])
print(result)

# If you compare set length a set to the original array, it's an easy one liner,
# but this maybe isn't immediately obvious? You can also just do the same solution
# as problem 12, which is probably fine, but we might want to avoid duplicating solutions


# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.
# Example 1:
# Input: nums = [1,2,3,1]
# Output: true
# Explanation:
# The element 1 occurs at the indices 0 and 3.
# Example 2:
# Input: nums = [1,2,3,4]
# Output: false
# Explanation:
# All elements are distinct.
# Example 3:
# Input: nums = [1,1,1,3,3,4,3,2,4,2]
# Output: true
# Constraints:
# 1 <= nums.length <= 105
# -109 <= nums[i] <= 109