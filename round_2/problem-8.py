def fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "YeePepe"
    elif n % 3 == 0:
        return "Yee"
    elif n % 5 == 0:
        return "Pepe"
    else:
        return str(n)
    
def fizzbuzzarr(n):
    return [fizzbuzz(i) for i in range(1, n + 1)]

result = fizzbuzzarr(15)
print(result)

# Cute variant of fizzbuzz.
# I think it will catch some people off guard having to output an array
# instead of just fizzbuzz(n).


# Given an integer n, return a string array answer (1-indexed) where:
# answer[i] == "YeePepe" if i is divisible by 3 and 5.
# answer[i] == "Yee" if i is divisible by 3.
# answer[i] == "Pepe" if i is divisible by 5.
# answer[i] == i (as a string) if none of the above conditions are true.
# Example 1:
# Input: n = 3
# Output: ["1","2","Yee"]

# Example 2:
# Input: n = 5
# Output: ["1","2","Yee","4","Pepe"]

# Example 3:
# Input: n = 15
# Output: ["1","2","Yee","4","Pepe","Yee","7","8","Yee","Pepe","11","Yee","13","14","YeePepe"]