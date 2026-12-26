class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #need set to store seen
        seen = set()
        
        for num in nums: #loop thru elements
            if num not in seen:
                seen.add(num)
            else:
                return True
        return False
