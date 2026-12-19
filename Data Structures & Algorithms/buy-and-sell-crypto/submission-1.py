class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        res = []
        
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                res.append(prices[j] - prices[i])

        for i in sorted(res, reverse = True):
            if i > 0:
                return i
            else:
                return 0
        return 0