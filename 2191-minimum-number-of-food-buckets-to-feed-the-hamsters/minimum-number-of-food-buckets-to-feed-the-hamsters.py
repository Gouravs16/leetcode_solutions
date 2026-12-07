class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2  # Tracks the most recent index where a bucket was placed

        for i in range(n):
            if hamsters[i] == "H":
                # Already fed by a bucket on the left (i - 1)
                if last_bucket == i - 1:
                    continue

                # Prefer placing a bucket on the right (i + 1) to potentially feed i + 2 too
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    last_bucket = i + 1
                # Otherwise fall back to placing a bucket on the left (i - 1)
                elif i > 0 and hamsters[i - 1] == ".":
                    buckets += 1
                    last_bucket = i - 1
                # Neither adjacent slot is empty
                else:
                    return -1

        return buckets