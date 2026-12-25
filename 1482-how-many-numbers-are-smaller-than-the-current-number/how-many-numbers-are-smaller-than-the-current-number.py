class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:

        mydict = {}
        temp = sorted(nums)

        for i, num in enumerate(temp):
            if num not in mydict:
                mydict[num] = i
            
        result = []
        for num in nums:
            result.append(mydict[num])

        return result

            