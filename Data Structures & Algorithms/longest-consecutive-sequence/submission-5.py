class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        result = 0

        for n in numbers:
            if (n-1) not in numbers:
                count = 1
                while (n+count) in numbers:
                    count += 1
                result = max(result, count)
        return result
