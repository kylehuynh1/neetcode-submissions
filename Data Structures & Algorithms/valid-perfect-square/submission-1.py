class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left = 0
        right = num

        while left <= right:
            middle = (right+left)//2
            if middle*middle == num:
                return True

            if middle*middle > num:
                right = middle - 1
            if middle*middle < num:
                left = middle + 1
        return False        