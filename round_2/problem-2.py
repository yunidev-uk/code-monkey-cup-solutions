def rpn(s):
    stack = []
    for arg in s.split():
        if arg == '+':
            stack.append(stack.pop() + stack.pop())
        elif arg == '*':
            stack.append(stack.pop() * stack.pop())
        else:
            stack.append(int(arg))
    return stack[0]

result = "10 6 * -12 4 * 5 + +"
print(rpn(result))


# temmieDank can't understand how to use brackets in maths, so has invented a strange little calculator that doesn't need them.
# Instead of writing operators between numbers, the calculator reads them after the numbers used by that operator.
# For example, the expression “(2 + 1) * 3” would be written as “2 1 + 3 *”.
# The calculator only supports addition (+) and multiplication (*).
# Your task is as follows:
# Given a string `s` containing input to this calculator,
# return the integer result of evaluating it.
# You may assume the expression is always valid.


# Example 1:
# Input: s = "2 1 + 3 *"
# Output: 9
# Rationale: (2 + 1) * 3 = 9
# Example 2:
# Input: s = "14 2 5 + *"
# Output: 24
# Rationale: 14 * (2 + 5) = 140
# Example 3:
# Input: s = "10 6 * -12 4 * 5 + +"
# Output: 17
# Rationale: (10 * 6) + (-12 * 4) + 5 = 17
# Constraints:
# 1 <= s.length
# Terms in the input expression are separated by spaces
# The input expression is valid
# Note:
# This is also known as Reverse Polish Notation