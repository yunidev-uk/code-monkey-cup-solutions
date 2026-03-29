def max_vowel_consonant_freq(s):
    vowels = 'aeiou'
    vowel_freq = {}
    consonant_freq = {}

    for char in s:
        if char in vowels:
            vowel_freq[char] = vowel_freq.get(char, 0) + 1
        else:
            consonant_freq[char] = consonant_freq.get(char, 0) + 1

    max_vowel_freq = max(vowel_freq.values()) if vowel_freq else 0
    max_consonant_freq = max(consonant_freq.values()) if consonant_freq else 0

    return max_vowel_freq + max_consonant_freq

from collections import Counter
def max_vowel_consonant_freq(s):
    vowels = 'aeiou'
    vowel_freq = Counter(char for char in s if char in vowels)
    consonant_freq = Counter(char for char in s if char not in vowels)

    max_vowel_freq = max(vowel_freq.values()) if vowel_freq else 0
    max_consonant_freq = max(consonant_freq.values()) if consonant_freq else 0

    return max_vowel_freq + max_consonant_freq

result = max_vowel_consonant_freq("successes")
print(result)

# Good problem
# collections.Counter is a nice shortcut but doesn't really change the nature
# of the problem


# You are given a string s consisting of lowercase English letters ('a' to 'z').
# Your task is to:
# Find the vowel (one of 'a', 'e', 'i', 'o', or 'u') with the maximum frequency.
# Find the consonant (all other letters excluding vowels) with the maximum frequency.
# Return the sum of the two frequencies.
# Note: If multiple vowels or consonants have the same maximum frequency, you may choose any one of them. If there are no vowels or no consonants in the string, consider their frequency as 0.
# The frequency of a letter x is the number of times it occurs in the string.
# Example 1:
# Input: s = "successes"
# Output: 6
# Explanation:
# The vowels are: 'u' (frequency 1), 'e' (frequency 2). The maximum frequency is 2.
# The consonants are: 's' (frequency 4), 'c' (frequency 2). The maximum frequency is 4.
# The output is 2 + 4 = 6.
# Example 2:
# Input: s = "aeiaeia"
# Output: 3
# Explanation:
# The vowels are: 'a' (frequency 3), 'e' ( frequency 2), 'i' (frequency 2). The maximum frequency is 3.
# There are no consonants in s. Hence, maximum consonant frequency = 0.
# The output is 3 + 0 = 3.
# Constraints:
# 1 <= s.length <= 100
# s consists of lowercase English letters only.