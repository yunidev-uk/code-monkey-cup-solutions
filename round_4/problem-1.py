def rle(s):
    encoded = ""
    prev = None
    count = 0
    for char in s:
        if char == prev and count < 9:
            count += 1
        else:
            if prev is not None:
                encoded += prev + str(count)
            prev = char
            count = 1
    if prev is not None:
        encoded += prev + str(count)
    return encoded

def is_shorter(s):
    return len(rle(s)) < len(s)

result = is_shorter("WWWWWWWWWWaiting mooooot")
print(result)


# Jaydr needs some help to allow chat to run on European potato PCs!
# He's heard that run-length encoding might help to cut down on the data being sent,
# but he's already hit the rate limits on Claude!

# Given an input string, check whether this run-length encoding scheme will reduce
# the length of the message.

# In run-length encoding, each group of consecutive repeating characters should be represented
# in the encoded string as a single character and the number of times it repeats consecutively.
# Note that we can only encode a maximum of 9 repeats, or it introduces ambiguity into the encoded
# data.

# For example, "MMMMREE" would be encoded as "M4R1E2",
# and "HELLO" would be encoded as "H1E1L2O1".

# Your task is as follows:
# For a given input string s, return true if run-length encoding strictly reduces its length, and false otherwise.

# Example 1:

# Input: s = "MMMM"
# Output: True
# Rationale: "M4" is shorter than "MMMM"

# Example 2:

# Input: s = "WWWWWWWWWWaiting mooooot"
# Output: False
# Rationale: "W9W1a1i1t1i1n1g1 1m1o5t1" is the same length as "WWWWWWWWWWaiting mooooot" - it is not shorter



# Example 3:


# Input: s = "Hello"
# Output: False
# Rationale: "H1e1l2o1" is longer than "Hello"



# Constraints:
# 1 <= s.length
# s consists of any alphanumeric characters and spaces