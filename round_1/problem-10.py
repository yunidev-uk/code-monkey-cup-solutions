def balanced(num):
    num_str = str(num)
    even = sum(int(digit) for digit in num_str[::2])
    odd = sum(int(digit) for digit in num_str[1::2])
    return even == odd

def balanced(num):
    num_str = str(num)
    even = 0
    odd = 0
    for i in range(len(num_str)):
        if i % 2 == 0:
            even += int(num_str[i])
        else:
            odd += int(num_str[i])
    return even == odd

result = balanced(24123)
print(result)

# Maybe a little simple? Not too bad but again it feels like a 1 min problem tops


# You are given a string num consisting of only digits. A string of digits is called balanced if the sum of the digits at even indices is equal to the sum of digits at odd indices.
# Return true if num is balanced, otherwise return false.
# Example 1:
# Input: num = "1234"
# Output: false
# Explanation:
# The sum of digits at even indices is 1 + 3 == 4, and the sum of digits at odd indices is 2 + 4 == 6.
# Since 4 is not equal to 6, num is not balanced.
# Example 2:
# Input: num = "24123"
# Output: true
# Explanation:
# The sum of digits at even indices is 2 + 1 + 3 == 6, and the sum of digits at odd indices is 4 + 2 == 6.
# Since both are equal the num is balanced.
# Constraints:
# 2 <= num.length <= 100
# num consists of digits only