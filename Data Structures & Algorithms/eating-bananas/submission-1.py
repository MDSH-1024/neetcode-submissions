class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_k = 1
        max_k = max(piles)
        answer = max_k

        while min_k <= max_k:
            mid_k = min_k + (max_k - min_k)//2
            time = 0
            for pile in piles:
                time += math.ceil(pile/mid_k)
            
            if time > h:
                min_k = mid_k + 1
            else:
                max_k = mid_k - 1
                answer = min(answer,mid_k)
            

        return answer