class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n = len(strs)
        prefix = strs[0]
        for i in range(1, n):
            q=[]
            for j in range(min(len(prefix), len(strs[i]))):
                if strs[i][j] == prefix[j]:
                    q.append(prefix[j])
                else:
                    prefix = ''.join(q)
                    break 
            prefix = ''.join(q)
        return prefix