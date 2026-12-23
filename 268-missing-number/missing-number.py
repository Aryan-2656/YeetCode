class Solution:
    def missingNumber(self, nums: list[int]) -> int:
            mylist = [x for x in range(len(nums)+1)]
            a, b = 0, 0

            for item in mylist:
                a += item
            for item in nums:
                b += item

            return a - b
        