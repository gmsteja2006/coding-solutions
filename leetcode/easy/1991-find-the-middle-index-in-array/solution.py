class Solution(object):
    def findMiddleIndex(self, nums):
        total = sum(nums)
        left = 0
        for i, n in enumerate(nums):
            if left == total - left - n:
                return i
            left += n
        return -1