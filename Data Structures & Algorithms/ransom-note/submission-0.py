class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        charFreq = {}
        #store all magazine characters in here
        for char in magazine:
            charFreq[char] = charFreq.get(char, 0) + 1

        for char in ransomNote:
            if char not in charFreq:
                return False
            charFreq[char] = charFreq.get(char, 0) - 1
            if charFreq[char] < 0:
                return False
        return True