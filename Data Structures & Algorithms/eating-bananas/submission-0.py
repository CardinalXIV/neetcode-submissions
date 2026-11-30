from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # left and right pointers for binary search
        min_rate = 1
        max_rate = max(piles)
        
        # while the existing min_rate hasn't gone past the max min_rate
        while min_rate < max_rate:
            # reset total hours
            total_hours = 0

            current_rate = (max_rate + min_rate) // 2
            for pile in piles:
                total_hours += ceil(pile / current_rate)
            
            if total_hours > h:
                min_rate = current_rate + 1

            # even if lower or equal try to find a better one
            elif total_hours <= h:
                max_rate = current_rate

            else:
                return current_rate
        
        return max_rate