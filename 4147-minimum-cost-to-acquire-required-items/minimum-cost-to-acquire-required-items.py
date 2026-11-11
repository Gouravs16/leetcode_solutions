class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        # Step 1: Handle the overlapping minimum requirements
        common_need = min(need1, need2)
        total_cost = common_need * min(costBoth, cost1 + cost2)
        
        # Step 2: Handle any remaining need for type 1
        rem1 = need1 - common_need
        if rem1 > 0:
            total_cost += rem1 * min(cost1, costBoth)
            
        # Step 3: Handle any remaining need for type 2
        rem2 = need2 - common_need
        if rem2 > 0:
            total_cost += rem2 * min(cost2, costBoth)
            
        return total_cost