class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        results = [1]*(len(nums))

        prefix = 1
        for num in range(len(nums)):
            results[num] = prefix
            prefix *= nums[num]
        
        postfix = 1
        for num in range(len(nums) -1, -1, -1):
            results[num] *= postfix
            postfix *= nums[num]

        return results