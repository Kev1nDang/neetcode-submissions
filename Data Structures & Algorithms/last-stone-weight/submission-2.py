class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones) > 1:
            stones.sort()
            large_1 = stones.pop()
            large_2 = stones.pop()

            if large_1 == large_2:
                continue
            elif large_1 > large_2:
                remaining = large_1 - large_2
                stones.append(remaining)
            
            else:
                remaining = large_2 - large_1
                stones.append(remaining)
        if len(stones) == 1:
            return stones[0]
        else:
            return 0

