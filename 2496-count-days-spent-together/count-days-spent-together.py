class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        days_per_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        
        # Helper function to convert "MM-DD" to the nth day of the year
        def date_to_days(date_str: str) -> int:
            month, day = int(date_str[:2]), int(date_str[3:])
            # Sum the days of all preceding months, then add the current day
            return sum(days_per_month[:month - 1]) + day
        
        # Convert all string dates to integer days
        arriveA = date_to_days(arriveAlice)
        leaveA = date_to_days(leaveAlice)
        arriveB = date_to_days(arriveBob)
        leaveB = date_to_days(leaveBob)
        
        # Calculate the intersection of the two date ranges
        overlap_start = max(arriveA, arriveB)
        overlap_end = min(leaveA, leaveB)
        
        # If there is a valid overlap, return the number of days; otherwise, return 0
        if overlap_start <= overlap_end:
            return overlap_end - overlap_start + 1
        
        return 0