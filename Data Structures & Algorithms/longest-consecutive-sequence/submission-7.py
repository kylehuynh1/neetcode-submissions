class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        result = 0

        for num in numbers:
            if (num - 1) not in numbers:
                count = 1
                while num + count in numbers:
                    count += 1
                result = max(count, result)
        return result