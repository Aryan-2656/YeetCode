class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        current = 0
        
        while current < len(nums):
            for i in range(len(nums)):
                if i == current:
                    pass
                else:
                    if nums[i] + nums[current] == target:
                        return [i, current]
            current += 1
        return None


        