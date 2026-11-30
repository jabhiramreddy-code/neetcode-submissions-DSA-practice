class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
        temp =[]
        n=len(s)
        def dfs(i):
            if i>= n:
                ans.append(temp.copy())
                return
            for j in range(i,n):
                if self.isPalindrom(s[i:j+1]):
                    temp.append(s[i:j+1])
                    dfs(j+1)
                    temp.pop()
        dfs(0)
        return ans
    def isPalindrom(self, s):
        n = len(s)
        l=0
        r=n-1
        while l<r:
            if s[l]!=s[r]:
                return False
            l,r = l+1,r-1
        return True