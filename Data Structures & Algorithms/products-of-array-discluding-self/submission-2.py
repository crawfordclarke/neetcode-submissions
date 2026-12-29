class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # store n so we can use it repeatedly
        n = len(nums)
        # initialise res array 
        res = [0] * n


        # left pass with everything before a number then include number
        left = 1
        for l in range(n):
            res[l] = left
            left *= nums[l]


        # same as left pass but this time we dont assign, since we've calculated left values
        right = 1

        # using reversed to count backwars through the array
        for r in reversed(range(n)):
            res[r] *= right
            right *= nums[r]

        return res        
        