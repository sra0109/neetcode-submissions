class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        n = len(strs)
        m = len(strs[0])
        res=[]
        for i in range(m):
            for j in range(1,n):
                if strs[j][i] == strs[0][i]:
                    continue
                else:
                    return ''.join(res)
            res.append(strs[0][i])
        return ''.join(res)

        