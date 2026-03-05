class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        maxrea = 0
        for i in range(n):
            if i > maxrea:
                return False
            maxrea = max(maxrea,i+nums[i])
        return True