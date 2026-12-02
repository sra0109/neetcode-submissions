class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        n = len(strs)
        m = len(strs[0])
        res=[]
        for i in range(m):
            if strs[n-1][i] == strs[0][i]:
                res.append(strs[0][i])
            else:
                return ''.join(res)
            
        return ''.join(res)

        