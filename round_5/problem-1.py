def all_colinear(points):
    if len(points) < 3:
        return True
    
    x0, y0 = points[0]
    x1, y1 = points[1]
    
    for i in range(2, len(points)):
        x2, y2 = points[i]
        if (y1 - y0) * (x2 - x0) != (y2 - y0) * (x1 - x0):
            return False
            
    return True

result = all_colinear([[1,1],[2,2],[3,3],[4,4],[5,5],[6,6]])
print(result)

# Good problem


# Mouton is trying to figure out if his newly installed shelf is bending or properly straight. He’s measured at various points along the shelf, and needs some help figuring out if they lie on a straight line.
# You are given an integer array coordinates, coordinates[i] = [x, y], where [x, y] represents the coordinate of a point. Check if these points make a straight line in the XY plane.
# Example 1:

# Input: coordinates = [[1,2],[2,3],[3,4],[4,5],[5,6],[6,7]]
# Output: true

# Example 2:

# Input: coordinates = [[1,1],[2,2],[3,4],[4,5],[5,6],[7,7]]
# Output: false
# Constraints:
# 2 <= coordinates.length <= 1000
# coordinates[i].length == 2
# -10^4 <= coordinates[i][0], coordinates[i][1] <= 10^4
# coordinates contains no duplicate point.