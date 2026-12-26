class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} #init dict, similar to contains dupe

        #important to remember that enumerate gets you both the index and the value of something
        #the complement is found by subtracting num(curent) form target and checking if already in seen 
        #im pretty sure we use a dict and not a set for this case because we care bout repeating elements, like 5 5. sets dont track repeats
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index

        #for every element that isnt the complement, we throw it into the dict and assign it an index value we can pull later using seen[value]. it assigns seen[value] the previous index, so that when we find the location of the compllement it will show the corresponding CURRENT element that works in tandem with the complement we found earlier in seen.
