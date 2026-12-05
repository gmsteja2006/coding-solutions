class Solution(object):
    def decryptMessage(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = []
        tal =s
        for token in tal.split():
            word,key = token.split('#')
            key = int(key)
            res.append(''.join(chr((ord(c)-97-key)% 26 +97)for c in word))
        return ' '.join(res)

        