class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        
        freq1 = [0]*26
        freq2 = [0]*26

        for i in s1:
            freq1[ord(i)-ord('a')] += 1
        
        for j in range(len(s1)):
            freq2[ord(s2[j])-ord('a')] += 1
        
        if freq1 == freq2:
            return True
        
        l, r = 0, len(s1)-1
        while r<len(s2)-1:
            freq2[ord(s2[l])-ord('a')] -= 1
            l+=1
            r+=1
            freq2[ord(s2[r])-ord('a')] += 1
            if freq1==freq2:
                return True
            
        return False
            




