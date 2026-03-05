class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        maxrea = 0
        jumps = 0
        end = 0
        for i in range(n-1):
            maxrea = max(maxrea,i+nums[i])
            if i == end:
                jumps+=1
                end = maxrea
        return jumps