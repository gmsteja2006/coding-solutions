class Solution:
    def getSecondLargest(self, arr):
        a = sorted(set(arr))
        return a[-2] if len(a) > 1 else -1