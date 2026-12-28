class Solution:
    def minLights(self, lights: list[int]) -> int:
        n  = len(lights)
        diff =[0]*n
        for i,v in enumerate(lights):
            if v:
                left  = i - v 
                diff[left if left >0 else 0] += 1
                right = i + v + 1
                if right < n :
                    diff[right] -= 1

        ans = 0
        cov = 0
        covered_until =-1

        for i ,d in enumerate(diff):
            cov += d
            if cov == 0 and i > covered_until :
                ans += 1
                covered_until = i + 2

        return ans