class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n



        left = 1
        for l in range(n):
            res[l] = left
            left *= nums[l]

        right = 1
        for r in reversed(range(n)):
            res[r] *= right
            right *= nums[r]

        return res        
        