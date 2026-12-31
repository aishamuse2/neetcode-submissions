class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in set(nums):
            frequency = 0

            for current in nums:
                if current == num:
                    frequency += 1

            counts[num] = frequency

        ranked = sorted(counts, key=counts.get, reverse=True)
        return ranked[:k]
        