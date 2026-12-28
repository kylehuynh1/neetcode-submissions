class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for string in strs:
            v1 = [0]*26
            for char in string:
                index = ord(char) - ord('a')
                v1[index] += 1
            key = tuple(v1)

            if key not in groups:
                groups[key] = []
            groups[key].append(string)
        return list(groups.values())
