class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        """
        :type x: int
        :rtype: int
        """
        a = str(x)
        sum = 0
        for i in a:
            sum += int(i)
        return sum if x%sum == 0 else -1