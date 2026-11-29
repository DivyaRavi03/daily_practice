def three_sum(nums):
    nums.sort()
    result = []

    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue                      # same 'a' as before → skip (no duplicate triplets)

        left, right = i + 1, len(nums) - 1
        while left < right:               # Two Sum II on the part to the right of i
            total = nums[i] + nums[left] + nums[right]
            if total > 0:
                right -= 1                # too big → smaller number
            elif total < 0:
                left += 1                 # too small → bigger number
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1             # skip repeated values for 'b'

    return result

tests = [[-1,0,1,2,-1,-4], [0,1,1], [0,0,0], [0,0,0,0], [-2,0,1,1,2]]
for t in tests:
    print(t, sorted(three_sum(t)))