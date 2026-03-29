def a_in_b(s_a, s_b):
    a_count = {char: s_a.count(char) for char in set(s_a)}
    b_count = {char: s_b.count(char) for char in set(s_b)}

    for char, count in a_count.items():
        if char not in b_count or b_count[char] < count:
            return False

    return True

result = a_in_b("aa", "aab")
print(result)

# Good problem, maybe a bit too easy for this round?


# You need to write a very important, must read, absolutely serious email to Destiny. But you don’t want him to know it was you, so you don’t get permabanned from chat.
# Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.
# Each letter in magazine can only be used once in ransomNote.
# Example 1:
# Input: ransomNote = "a", magazine = "b"
# Output: false

# Example 2:
# Input: ransomNote = "aa", magazine = "ab"
# Output: false

# Example 3:
# Input: ransomNote = "aa", magazine = "aba"
# Output: true
# Constraints:
# 1 <= ransomNote.length, magazine.length <= 105
# ransomNote and magazine consist of lowercase English letters.