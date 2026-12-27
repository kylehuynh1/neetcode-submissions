class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        numFreq = {}
        for num in nums:
            numFreq[num] = numFreq.get(num, 0) + 1

        for numApp in numFreq:
            if numFreq[numApp] > (len(nums)/2):
                return numApp