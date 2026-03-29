def is_anagram(a, b):
    return sorted(a) == sorted(b)

from collections import Counter
def is_anagram(a, b):
    return Counter(a) == Counter(b)

def is_anagram(a, b):
    if len(a) != len(b):
        return False
    count = {}
    for char in a:
        count[char] = count.get(char, 0) + 1
    for char in b:
        if char not in count or count[char] == 0:
            return False
        count[char] -= 1
    return True

def is_anagram(a, b):
    count_a = {}
    for char in a:
        count_a[char] = count_a.get(char, 0) + 1
    count_b = {}
    for char in b:
        count_b[char] = count_b.get(char, 0) + 1
    return count_a == count_b

result = is_anagram("listen", "silent")
print(result)

# Maybe we could dis-allow sorted for the problem?
# You can also use Counter() though, and there are almost
# certainly more ways to do it. The last one is most interesting
# and I think is fine for as a problem if was can modify the
# prompt to force the solution somehow


# An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once.
# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
# Example 1:
# Input: s = "destiny", t = "tinysed"
# Output: true
# Example 2:
# Input: s = "rat", t = "car"
# Output: false
# Constraints:
# 1 <= s.length, t.length <= 5 * 104
# s and t consist of lowercase English letters.