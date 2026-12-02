class Solution(object):
    def findMaxLength(self, nums):
        d = {0: -1}
        count = ans = 0
        for i, n in enumerate(nums):
            count += 1 if n == 1 else -1
            if count in d:
                ans = max(ans, i - d[count])
            else:
                d[count] = i
        return ans