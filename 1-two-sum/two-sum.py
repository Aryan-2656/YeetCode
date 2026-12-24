class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        hash_map = {}
        result = []

        for i, v in enumerate(nums):
            if target - v not in hash_map:
                hash_map[v] = i
            elif target - v in hash_map:
                return [i, hash_map[target-v]]




        