class Solution:
    def climbStairs(self, n: int) -> int:
        x = 1
        y = 2
        if n == 1:
            return 1
        if n == 2:
            return 2
        for i in range(n-2):
            temp = x+y
            x=y
            y=temp
        return y