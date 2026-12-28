class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        """
        :type x: int
        :rtype: int
        """
        a=[int(i) for i in str(x)]
        return sum(a) if x%sum(a)==0 else -1

