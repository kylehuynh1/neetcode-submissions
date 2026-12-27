class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for string in strs:
            count = [0] * 26 #init array of 0s
            for char in string:
                index = ord(char) - ord('a') #calc numeric value
                count[index] += 1

            key = tuple(count)
            if key not in groups:
                groups[key] = []

            groups[key].append(string)
        return list(groups.values())