def is_palindrome(val):
    s = str(val)
    return s == s[::-1]

def is_palindrome(val):
    if val < 0:
        return False
    original = val
    reversed_num = 0
    while val > 0:
        digit = val % 10
        reversed_num = reversed_num * 10 + digit
        val //= 10
    return original == reversed_num

def is_palindrome(val):
    if val < 0:
        return False
    left = 0
    right = len(str(val)) - 1
    s = str(val)
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

result = is_palindrome(-121)
print(result)

# This one feels very easy, maybe we could disallow
# any conversion away from an int?
# That would force to at least loop over the digits.
# It feels a bit arbitrary to disallow string conversion
# or arrays though


# An integer is a palindrome when it reads the same forward and backward.
# For example, 121 is a palindrome while 123 is not.
# Given an integer x, return true if x is a palindrome, and false otherwise.
# Example 1:
# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.

# Example 2:
# Input: x = -121
# Output: false
# Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

# Example 3:
# Input: x = 10
# Output: false
# Explanation: Reads 01 from right to left. Therefore it is not a palindrome.
# Constraints:
# -231 <= x <= 231 - 1