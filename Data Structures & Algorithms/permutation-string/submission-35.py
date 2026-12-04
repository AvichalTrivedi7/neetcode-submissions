class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        
        dic = defaultdict(int)
        for i in s1:
            dic[i] = dic.get(i, 0) + 1
        dic2 = dic.copy()
        l, r = 0, 0 
        while r<len(s2):
            if not dic2:
                return True
            if s2[r] in dic2:
                if dic2[s2[r]]>1:
                    dic2[s2[r]] -= 1
                else:
                    dic2.pop(s2[r])
                r +=1
            elif s2[r] not in dic2:
                l += 1
                r = l
                dic2 = dic.copy()
        if not dic2:
            return True
        return False
                
                