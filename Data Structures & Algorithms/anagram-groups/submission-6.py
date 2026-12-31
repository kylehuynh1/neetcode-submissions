class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for string in strs:
            bombaclat = [0]*26
            for char in string:
                index = ord(char) - ord('a')
                bombaclat[index] += 1
            key = tuple(bombaclat)

            if key not in groups:
                groups[key] = []
            groups[key].append(string)
        return list(groups.values())