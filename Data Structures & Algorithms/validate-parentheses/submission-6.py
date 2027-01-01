class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in pairs:
                opening = pairs[char]

                if not stack:
                    return False
                if opening != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack