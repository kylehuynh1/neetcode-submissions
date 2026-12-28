import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        elements = {}
        for num in nums:
            elements[num] = elements.get(num, 0) + 1
        
        maxHeap = []
        for num, freq in elements.items():
            heapq.heappush(maxHeap, (-freq, num))
        
        results = []
        for _ in range(k):
            freq, num = heapq.heappop(maxHeap)
            results.append(num)
        return results