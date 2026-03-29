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