def insert_commas(num):
    num_str = str(num)
    chunks = [num_str[max(i-3, 0):i] for i in range(len(num_str), 0, -3)]
    return ','.join(reversed(chunks))
    
def insert_commas(num):
    num_str = str(num)
    result = ""
    count = 0
    for i in range(len(num_str) - 1, -1, -1):
        result += num_str[i]
        count += 1
        if count == 3 and i != 0:
            result += ','
            count = 0
    return result[::-1]

result = insert_commas(12345678)
print(result)


# Destiny is having trouble keeping track of the amount of money spent on lawsuits. In order to help him, given an integer n, add a comma (",") as the thousands separator and return it in string format.
# Example 1:
# Input: n = 987
# Output: "987"
# Example 2:
# Input: n = 1234
# Output: "1,234"
# Constraints:
# 0 <= n <= 231 - 1