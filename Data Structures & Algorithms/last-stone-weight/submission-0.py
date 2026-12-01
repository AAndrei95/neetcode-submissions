class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()

        while len(stones) > 1:
            stones.append(stones.pop()-stones.pop())
            stones.sort()

        return stones[0] if stones[0] > 0 else 0

        