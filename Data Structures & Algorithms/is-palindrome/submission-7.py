class Solution:
    def isPalindrome(self, s: str) -> bool:
        stringnew = []

        for char in s:
            if char.isalnum():
                stringnew.append(char.lower())
            
        left = 0
        right = len(stringnew) - 1

        while left < right:
            if stringnew[left] != stringnew[right]:
                return False
    
            left+=1
            right-=1
        return True