def are_isomorphic(s, t):
    if len(s) != len(t):
        return False
    
    mapping_s_to_x = {}
    mapping_t_to_x = {}

    mapped_s_to_x = ""
    mapped_t_to_x = ""

    for char_s in s:
        if char_s not in mapping_s_to_x:
            mapping_s_to_x[char_s] = len(mapping_s_to_x)
        mapped_s_to_x += chr(mapping_s_to_x[char_s])

    for char_t in t:
        if char_t not in mapping_t_to_x:
            mapping_t_to_x[char_t] = len(mapping_t_to_x)
        mapped_t_to_x += chr(mapping_t_to_x[char_t])
    
    return mapped_s_to_x == mapped_t_to_x

result = are_isomorphic("f111", "b232")
print(result)

# Good problem
# This one is pretty difficult, good for finals


# Jaydr is trying to crack down on people substituting letters to get around banned phrases.
# Given two strings s and t, determine if they are isomorphic.
# Two strings s and t are isomorphic if the characters in s can be replaced to get t.
# All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.
# Example 1:
# Input: s = "egg", t = "add"
# Output: true
# Explanation:
# The strings s and t can be made identical by:
# Mapping 'e' to 'a'.
# Mapping 'g' to 'd'.
# Example 2:
# Input: s = "f11", t = "b23"
# Output: false
# Explanation:
# The strings s and t can not be made identical as '1' needs to be mapped to both '2' and '3'.
# Example 3:
# Input: s = "paper", t = "title"
# Output: true
# Constraints:
# 1 <= s.length <= 5 * 104
# t.length == s.length
# s and t consist of any valid ascii character.