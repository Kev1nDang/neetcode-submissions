class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #let h be the number of hours to eat all bananas
        #piles[i] represents some bananas in i-th pile
        #return k, your rate of bananas-per-hour (optimized)

        #lowest bound for k = 1
        #greatest bound for k = # banans in largest piles[i]
        num_piles = len(piles)
        l = 1
        r = max(piles)
        m = (r-l+1)/2
        max_k = 0
        while (l < r):
            m = (l+r)// 2
            sum_hours = 0
            for bananas in piles:
                sum_hours += math.ceil(bananas/m)
            if sum_hours > h:
                l = m + 1
            if sum_hours <= h:
                r = m
        
        
        return l