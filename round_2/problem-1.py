def gets_award(record):
    a_count = record.count('A')
    l_consecutive = 0
    for char in record:
        if char == 'L':
            l_consecutive += 1
            if l_consecutive >= 3:
                return False
        else:
            l_consecutive = 0
    return a_count < 2

result = gets_award("PPALLP")
print(result)

# Seems very straightforward, but not completely trivial


# Mouton is trying to encourage Dan to turn up to Anything Else on time by setting up an award system.
# You are given a string s representing an attendance record for Dan, where each character signifies whether Dan was absent, late, or present on that day. The record only contains the following three characters:
# 'A': Absent.
# 'L': Late.
# 'P': Present.
# Dan is eligible for an attendance award if he meets both of the following criteria:
# Dan was absent ('A') for strictly fewer than 2 days total.
# Dan was never late ('L') for 3 or more consecutive days.
# Return true if Dan is eligible for an attendance award, or false otherwise.
# Example 1:
# Input: s = "PPALLP"
# Output: true
# Explanation: Dan has fewer than 2 absences and was never late 3 or more consecutive days.
# Example 2:
# Input: s = "PPALLL"
# Output: false
# Explanation: Dan was late 3 consecutive days in the last 3 days, so is not eligible for the award.
# Constraints:
# 1 <= s.length <= 1000
# s[i] is either 'A', 'L', or 'P'.