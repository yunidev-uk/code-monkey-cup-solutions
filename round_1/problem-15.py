def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n - 1) + fib(n - 2)
    
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

result = fib(50)
print(result)

# Too simple if you allow the recursive solution?
# You can literally just copy paste the definition of the Fibonacci sequence and it works
# Perhaps increase the input size to make the recursive solution too slow?
# 50 should be fine, takes 5 mins or so on my machine with recursion, but instant with iterative


# The Fibonacci numbers, commonly denoted F(n) form a sequence, called the Fibonacci sequence, such that each number is the sum of the two preceding ones, starting from 0 and 1. That is,
# F(0) = 0, F(1) = 1
# F(n) = F(n - 1) + F(n - 2), for n > 1.

# Given n, calculate F(n).
# Example 1:
# Input: n = 2
# Output: 1
# Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1.

# Example 2:
# Input: n = 3
# Output: 2
# Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2.

# Example 3:
# Input: n = 50
# Output: 12586269025
# Explanation: F(50) = F(49) + F(48) = 7778742049 + 4807526976  = 12586269025.
# Constraints:
# 0 <= n <= 50