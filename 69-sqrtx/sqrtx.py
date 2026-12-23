class Solution:
    def mySqrt(self, x: int) -> int:
        result = 0
        low, high = 0, x     #low is 0 and high is x

        while low <= high:
            mid = low + ((high-low) // 2)

            if mid*mid > x:
                high = mid - 1

            elif mid*mid < x:
                low = mid + 1
                result = mid

            else:
                return mid
        return result

        