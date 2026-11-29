def max_area(height):
    left = 0
    right = len(height) - 1
    best = 0

    while left < right:
        width = right - left
        area = width * min(height[left], height[right])
        best = max(best, area)

        if height[left] < height[right]:
            left += 1          # left is shorter → move it
        else:
            right -= 1         # right is shorter (or equal) → move it

    return best
