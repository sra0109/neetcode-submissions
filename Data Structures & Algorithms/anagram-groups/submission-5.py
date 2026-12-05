from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)
        d = defaultdict(list)
        for string in strs:
            char = [0]*26
            m = len(string)
            for i in range(m):
                char[ord(string[i])-97]+=1
            d[tuple(char)].append(string)
            ans = []
        return list(d.values()) 