def find_power(s):
    longest_consecutive = 0
    current_consecutive = 0
    last_char = None
    for char in s:
        if char == last_char:
            current_consecutive += 1
        else:
            longest_consecutive = max(longest_consecutive, current_consecutive)
            current_consecutive = 1
            last_char = char
    longest_consecutive = max(longest_consecutive, current_consecutive)
    return longest_consecutive

result = find_power("abbcccddddeeeeedcba")
print(result)

# Good problem. Not particularly difficult, but no trivial solution I can think of.


# The power of the string is the maximum length of a non-empty substring that contains only one unique character.
# Given a string s, return the power of s.
# Example 1:
# Input: s = "wwwwaiting"
# Output: 4
# Explanation: The substring "wwww" is of length 4 with the character 'W' only.

# Example 2:
# Input: s = "abbcccddddeeeeedcba"
# Output: 5
# Explanation: The substring "eeeee" is of length 5 with the character 'e' only.
# Constraints:
# 1 <= s.length <= 500
# s consists of only lowercase English letters.