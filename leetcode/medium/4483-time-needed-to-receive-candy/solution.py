class Solution(object):
    def candyDistribution(self, numAdults, numChildren):
        """
        :type numAdults: int
        :type numChildren: int
        :rtype: int
        """
        child = numChildren +1
        time = 0
        while True:
            adults =min(numAdults,4)
            child -= 12-adults

            if child <=0:
                return time
            numAdults -= adults
            time += 5