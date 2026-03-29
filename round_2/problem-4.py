def valid_brackets(s):
    stack = []
    bracket_map = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in bracket_map.values():
            stack.append(char)
        elif char in bracket_map.keys():
            if len(stack) == 0 or stack[-1] != bracket_map[char]:
                return False
            stack.pop()
    return len(stack) == 0

result = valid_brackets("([])[{}]{}")
print(result)

# Good problem. Requires you to understand and use a stack, so maybe a bit more difficult than the others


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