class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()

        for i in nums:
            count[i] = count.get(i, 0) + 1

        
        final = sorted(count.items(), key=lambda x: x[1], reverse=True)

        return [kk for kk, v in final[:k]]


        

        
            
        