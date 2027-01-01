class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        results = [0]*len(temperatures)
        stack = []

        for index, value in enumerate(temperatures):
            while stack and value > stack[-1][0]:
                stackTemp, stackIndex = stack.pop()
                results[stackIndex] = index - stackIndex
            stack.append([value, index])
        return results
