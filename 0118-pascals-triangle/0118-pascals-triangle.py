class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        a=[[1],[1,1]]
        if numRows <= 1:
            return a[:numRows]
        for i in range(numRows-2):
            b=[1,1]
            for j in range(len(a[-1])-1):
                b.insert(1,a[-1][j] + a[-1][j+1])
            a.append(b)
        return a

        