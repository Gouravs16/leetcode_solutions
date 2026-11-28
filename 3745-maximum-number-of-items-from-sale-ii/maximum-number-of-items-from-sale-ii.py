from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        
        # Step 1: Count frequencies of each factor
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1
            
        # Step 2: Compute number of valid free items for each factor using multiples
        divisible_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                total = 0
                for multiple in range(f, n + 1, f):
                    total += freq[multiple]
                divisible_count[f] = total - 1  # Exclude the item itself (i != j)
                
        # Step 3: Sort items by price ascending
        items.sort(key=lambda x: x[1])
        min_price = items[0][1]
        
        # Baseline: spend entire budget on the cheapest item (1 copy per purchase)
        max_items = budget // min_price
        current_items = 0
        
        # Step 4: Greedily buy boosted copies (each gives 2 items)
        for factor, price in items:
            # Stop if boosted copies are no longer cheaper than 2 single copies
            if price >= 2 * min_price:
                break
                
            gain = divisible_count[factor]
            if gain == 0:
                continue
                
            can_buy = min(gain, budget // price)
            if can_buy == 0:
                break
                
            # If we can buy the full batch, take all of them
            if can_buy == gain:
                budget -= can_buy * price
                current_items += 2 * can_buy
                max_items = max(max_items, current_items + budget // min_price)
            else:
                # Partial batch: test buying `can_buy` vs `can_buy - 1` boosted copies
                # in case leaving more budget for `min_price` yields +1 extra item
                rem_all = budget - can_buy * price
                max_items = max(max_items, current_items + 2 * can_buy + rem_all // min_price)
                
                if can_buy > 1:
                    rem_prev = budget - (can_buy - 1) * price
                    max_items = max(max_items, current_items + 2 * (can_buy - 1) + rem_prev // min_price)
                break
                
        return max_items