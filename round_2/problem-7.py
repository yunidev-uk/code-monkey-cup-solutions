def is_valid(word: str):
    vowels = "aeiouAEIOU"
    return len(word) >= 3 and word.isalnum() and any(c in vowels for c in word) and any(c not in vowels for c in word)

result = is_valid("aeiouL")
print(result)

# Maybe a little too easy and straightforward?
# You could also check for alphanumeric with ascii values
# but it's not really much harder. You could also use a for loop
# and it's still easy.
# No trivial solution, but it's not really that hard either.


# Destiny recently realised he should set a password for his shared google drive folders. He needs help figuring out a secure password.
# A word is considered valid if:
# It contains a minimum of 3 characters.
# It contains only digits (0-9), and English letters (uppercase and lowercase).
# It includes at least one vowel.
# It includes at least one consonant.
# You are given a string word.
# Return true if word is valid, otherwise, return false.
# Notes:
# 'a', 'e', 'i', 'o', 'u', and their uppercases are vowels.
# A consonant is an English letter that is not a vowel.
 
# Example 1:
# Input: word = "234Adas"
# Output: true
# Explanation:
# This word satisfies the conditions.
# Example 2:
# Input: word = "b3"
# Output: false
# Explanation:
# The length of this word is fewer than 3, and does not have a vowel.
# Example 3:
# Input: word = "a3$e"
# Output: false
# Explanation:
# This word contains a '$' character and does not have a consonant.
# Constraints:
# 1 <= word.length <= 20
# word consists of English uppercase and lowercase letters, digits, '@', '#', and '$'.