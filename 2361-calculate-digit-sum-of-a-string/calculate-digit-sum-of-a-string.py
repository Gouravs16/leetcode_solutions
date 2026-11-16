class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k:
            new_s = []
            # Process the string in chunks of size k
            for i in range(0, len(s), k):
                chunk = s[i:i + k]
                # Calculate the sum of digits in the current chunk
                digit_sum = sum(int(char) for char in chunk)
                # Append the string representation of the sum
                new_s.append(str(digit_sum))
            # Merge consecutive groups to form the new string
            s = "".join(new_s)
        return s