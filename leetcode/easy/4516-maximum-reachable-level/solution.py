class Solution(object):
    def maxLevel(self, x, fastRate, slowRate, t):
        """
        :type x: int
        :type fastRate: int
        :type slowRate: int
        :type t: int
        :rtype: int
        """
        while x<100:
            if x<70:
                if t <fastRate:
                    break
                t -= fastRate
            else:
                if t<slowRate:
                    break
                t -=slowRate
            x +=1
        return x
                