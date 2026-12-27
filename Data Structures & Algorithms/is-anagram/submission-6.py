class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #count char freq of each string and compare
        freqS = {}
        freqT = {}

        for c in s:
            freqS[c] = freqS.get(c, 0)+1
        for c in t:
            freqT[c] = freqT.get(c, 0)+1
        
        if freqS == freqT:
            return True
        return False