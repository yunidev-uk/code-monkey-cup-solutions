# recursive
def add_digits(num):
    if (num < 10):
        return num
    else:
        return add_digits(sum(int(digit) for digit in str(num)))
    
# iterative
def add_digits(num):
    while num >= 10:
        num = sum(int(digit) for digit in str(num))
    return num

result = add_digits(38)
print(result)

# Probably a fine problem, as people are often confused by recursion
# An iterative solution is also possible, but to me feels less intuitive
# It's definitely on the boundary of too simple though I think


# Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.
# Example 1:
# Input: num = 38
# Output: 2
# Explanation: The process is
# 38 --> 3 + 8 --> 11
# 11 --> 1 + 1 --> 2 
# Since 2 has only one digit, return it.

# Example 2:
# Input: num = 0
# Output: 0
# Constraints:
# 0 <= num <= 231 - 1