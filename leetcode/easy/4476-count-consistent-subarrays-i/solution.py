class Solution(object):
    def countConsistent(self, nums):
        n=len(nums)
        count=0

        for i in range(n):
            and_val = nums[i]
            min_val = nums[i]

            for j in range(i, n):
                and_val = and_val & nums[j]
                min_val = min(min_val, nums[j])

                if and_val == min_val:
                    count += 1

        return count