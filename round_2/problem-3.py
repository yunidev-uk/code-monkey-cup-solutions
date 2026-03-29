def sum_binary(s1, s2):
    max_len = max(len(s1), len(s2))
    s1 = s1.zfill(max_len)
    s2 = s2.zfill(max_len)
    
    carry = 0
    result = []
    
    for i in range(max_len - 1, -1, -1):
        bit_sum = int(s1[i]) + int(s2[i]) + carry
        result.append(str(bit_sum % 2))
        carry = bit_sum // 2
    
    if carry:
        result.append(str(carry))
    
    return ''.join(reversed(result))

# decimal addition method
def sum_binary(s1, s2):
    num1 = int(s1, 2)
    num2 = int(s2, 2)
    total = num1 + num2
    return bin(total)[2:]

result = sum_binary("1010", "1011")
print(result)

# Good problem, but you can also do it by converting to decimal,
# summing and converting back, which we might not want to allow


# Given two binary strings a and b, return their sum as a binary string.
# Example 1:
# Input: a = "11", b = "1"
# Output: "100"

# Example 2:
# Input: a = "1010", b = "1011"
# Output: "10101"
# Constraints:
# 1 <= a.length, b.length <= 104
# a and b consist only of '0' or '1' characters.
# Each string does not contain leading zeros except for the zero itself.
# Problem 4
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.
# An input string is valid if:
# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
# Example 1:
# Input: s = "()"
# Output: true
# Example 2:
# Input: s = "()[]{}"
# Output: true
# Example 3:
# Input: s = "(]"
# Output: false
# Example 4:
# Input: s = "([])"
# Output: true
# Example 5:
# Input: s = "([)]"
# Output: false
# Constraints:
# 1 <= s.length <= 104
# s consists of parentheses only '()[]{}'.