class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        return True if (len(s) == len(t)) & (sorted(s) == sorted(t)) else False
        