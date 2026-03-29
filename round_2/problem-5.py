def is_perfect(num):
    if num == 1:
        return True
    divisors_sum = 1
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            divisors_sum += i
    return divisors_sum == num

result = is_perfect(28)
print(result)


# A perfect number is a positive integer that is equal to the sum of its positive divisors, excluding the number itself. A divisor of an integer x is an integer that can divide x evenly.
# Given an integer n, return true if n is a perfect number, otherwise return false.
# Example 1:
# Input: num = 28
# Output: true
# Explanation: 28 = 1 + 2 + 4 + 7 + 14
# 1, 2, 4, 7, and 14 are all divisors of 28.
# Example 2:
# Input: num = 7
# Output: false
# Constraints:
# 1 <= num <= 108