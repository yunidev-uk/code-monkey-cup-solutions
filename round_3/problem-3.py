def reverse_vowels(s):
    vowels = 'aeiouAEIOU'
    found_vowels = [char for char in s if char in vowels]
    reversed_vowels = found_vowels[::-1]
    final = ""
    vowel_index = 0
    for char in s:
        if char in vowels:
            final += reversed_vowels[vowel_index]
            vowel_index += 1
        else:
            final += char
    return final

result = reverse_vowels("IceCreAm")
print(result)

# Good problem, takes a bit of thinking, lots of ways to do it


# Most humans are capable of reading a word with its vowels out of order. We are trying to figure out whether MrMouton is dyslexic or not, so we need something for him to read.
# Given a string s, reverse only all the vowels in the string and return it.
# The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.
# Example 1:
# Input: s = "IceCreAm"
# Output: "AceCreIm"
# Explanation:
# The vowels in s are ['I', 'e', 'e', 'A']. On reversing the vowels, s becomes "AceCreIm".
# Example 2:
# Input: s = "leetcode"
# Output: "leotcede"