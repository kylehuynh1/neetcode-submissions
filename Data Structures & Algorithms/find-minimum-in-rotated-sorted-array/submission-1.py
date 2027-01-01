class Solution:
    def findMin(self, nums: List[int]) -> int:
        #using .getmin methods on a list requires searching all elements, so thats o(n) time
        #elements are sorted in a rotated* ascending order, so the numbers arent really sorted 
        #what if we add the contents of each half using bsearch, and disregard the heavier side ? 
        #^ this approach wont work on certain testcases
        #maybe, we can divide both in half and find the smallest element of both ? and then compare the smallest element of both?
        

        #lets set points at left middle and right for bsearch
        #assume that the value at middle is > value at right. the min must be in the right half.
        #similarly, if the value at middle is < value at right, the min value should be in the left half
        # and should be searched accordingly.

        left = 0
        right = (len(nums))-1

        while left != right:
            middle = (left+right)//2
            
            if nums[middle] > nums[right]:
                left = middle + 1
            elif nums[middle] < nums[right]:
                right = middle
        return nums[right]
            
