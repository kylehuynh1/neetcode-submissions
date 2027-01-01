class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #dict

        for string in strs:
            something = [0]*26
            for char in string:
                index = ord(char) - ord('a')
                something[index] += 1
            key = tuple(something)

            if key not in groups: 
                groups[key] = []
            groups[key].append(string)
        return list(groups.values())